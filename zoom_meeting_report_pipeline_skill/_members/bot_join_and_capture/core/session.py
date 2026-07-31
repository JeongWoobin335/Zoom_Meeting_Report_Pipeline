"""Background meeting-session runner — 통합 스킬 2's real deliverable.

Runs ONE self-contained bot session as a background task:
  join the meeting (Chromium via Playwright, auto-consent) -> record the meeting
  audio (WASAPI output loopback MIXED with the local microphone) -> detect meeting
  end -> stop -> write meeting_audio.wav + result.json -> exit. Meeting-end = task
  completion; the orchestrator then hands the .wav to the transcription stage (통합 스킬 3).

Extra deps (this skill's requirements.txt), needed ONLY for this background runner:
  pip install playwright pyaudiowpatch   &&   playwright install chromium

Usage (launch in the background):
  python -m core.session --join "<url>" --passcode <pc> --name "<bot name>" \
      [--headless] [--max-minutes 240] [--port 8080]
  python -m core.session --check          # verify deps + creds + BOTH audio sources, no meeting

Audio note: run HEADED (default) so the browser plays meeting audio to the default
output device, which WASAPI loopback records. Headless Chromium audio often does not
reach the system loopback, so --headless may capture silence — prefer the default.

TWO sources, ONE file: loopback captures only what the PC PLAYS, so the operator's own
voice — which goes out through the microphone and is never played back locally — would
be missing from every transcript. The recorder therefore opens the default OUTPUT
device's loopback AND the default INPUT device (microphone) and mixes them sample-wise
into the single meeting_audio.wav that 통합 스킬 3 consumes. Either side may be absent:
the capture continues with whatever opened, and the absence is written to result.json
as a NAMED GAP so the transcript stage and the operator can tell "nobody spoke locally"
apart from "the mic was never in the file".
"""
from __future__ import annotations

import argparse
import array
import collections
import json
import math
import operator
import os
import sys
import threading
import time
import wave

from . import bot_join, creds


def _missing_deps() -> list[str]:
    missing = []
    try:
        import playwright  # noqa: F401
    except Exception:
        missing.append("playwright  (pip install playwright && playwright install chromium)")
    try:
        import pyaudiowpatch  # noqa: F401
    except Exception:
        missing.append("pyaudiowpatch  (pip install pyaudiowpatch)")
    return missing


def _serve(directory: str, port: int):
    """Serve the skill folder over http (the Web SDK needs http, not file://)."""
    import functools
    import http.server
    import socketserver

    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=directory)
    httpd = socketserver.TCPServer(("127.0.0.1", port), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


# ---------------------------------------------------------------- audio mixing --

_CHUNK_FRAMES = 1024
_MAX_BACKLOG_CHUNKS = 400       # ~8.5 s at 48 kHz — bounds a lagging/stalled source
_SECONDARY_WAIT_SEC = 0.25      # how long the mixer waits for a source that is keeping up
_INT16_MIN, _INT16_MAX = -32768, 32767
_EMPTY = array.array("h")

# Roles are the vocabulary of the gap names written to result.json.
_ROLE_LOOPBACK = "loopback"     # what the PC PLAYS  = the remote participants
_ROLE_MIC = "microphone"        # what the PC HEARS  = the local operator


def _to_mono(raw: bytes, channels: int) -> array.array:
    """int16 interleaved frames -> mono int16 samples (average of the channels)."""
    a = array.array("h")
    a.frombytes(raw)
    if sys.byteorder == "big":
        a.byteswap()
    if channels <= 1:
        return a
    if channels == 2:
        return array.array("h", [(l + r) // 2 for l, r in zip(a[0::2], a[1::2])])
    n = len(a) // channels
    return array.array(
        "h", [sum(a[i * channels:(i + 1) * channels]) // channels for i in range(n)]
    )


def _mix(a, b) -> tuple[array.array, int]:
    """Sum two equal-length mono int16 blocks in a WIDE type, then clamp.

    int16 + int16 overflows; a wrapped sample is a loud click and a clamped one is
    distortion. Python ints are unbounded, so the sum is exact and only the store is
    clamped — and every clamp is COUNTED, because distortion nothing reports is
    distortion nobody can act on.
    """
    n = len(a)
    out = array.array("h", bytes(2 * n))
    clipped = 0
    for i in range(n):
        v = a[i] + b[i]
        if v > _INT16_MAX:
            v, clipped = _INT16_MAX, clipped + 1
        elif v < _INT16_MIN:
            v, clipped = _INT16_MIN, clipped + 1
        out[i] = v
    return out, clipped


class _LinearResampler:
    """Streaming linear-interpolation resampler — never assume the two devices agree."""

    def __init__(self, src_rate: int, dst_rate: int):
        self.ratio = float(src_rate) / float(dst_rate)
        self.passthrough = src_rate == dst_rate
        self._pos = 0.0     # read position, in src samples, relative to this block
        self._prev = 0      # last sample of the previous block (index -1)

    def process(self, s):
        if self.passthrough:
            return s
        n = len(s)
        if n == 0:
            return []
        out = []
        pos, prev = self._pos, self._prev
        while pos < n:
            i = int(pos) if pos >= 0 else -1
            if i + 1 >= n:          # the right-hand neighbour is in the next block
                break
            a = prev if i < 0 else s[i]
            b = s[i + 1]
            out.append(int(a + (b - a) * (pos - i)))
            pos += self.ratio
        self._pos = pos - n
        self._prev = s[n - 1]
        return out


class _Source(threading.Thread):
    """ONE capture source, read as mono int16 at the mix's target sample rate.

    Owns its own level statistics so a dead device (all zeros) is visible in the run
    record rather than inferred later from a transcript that has only one voice.
    """

    def __init__(self, role: str, stream, dev: dict, opened_rate: int,
                 opened_channels: int, target_rate: int, stop_event: threading.Event):
        super().__init__(daemon=True)
        self.role = role
        self.stream = stream
        self.device_name = str(dev.get("name", "?"))
        self.device_index = int(dev.get("index", -1))
        self.opened_rate = int(opened_rate)
        self.opened_channels = int(opened_channels)
        self.target_rate = int(target_rate)
        self._resampler = _LinearResampler(self.opened_rate, self.target_rate)
        self._stop_event = stop_event
        self.queue: collections.deque = collections.deque()
        self._pending: list[int] = []
        self.finished = False
        self.error: str | None = None
        self.peak = 0
        self._sumsq = 0
        self.samples = 0
        self.dropped_samples = 0    # backlog overflow — this source ran away
        self.padded_samples = 0     # mixer substituted silence — this source had nothing
        self._starved = 0

    # -- reading ---------------------------------------------------------------
    def read_once(self):
        """One NON-BLOCKING device read -> mono, target-rate samples, levels accounted.

        Non-blocking is not an optimisation: a WASAPI loopback stream whose render
        device is idle NEVER returns from a blocking read, which would freeze the whole
        mix (and with it the microphone) for as long as the remote side is quiet.
        """
        if self.stream.get_read_available() < _CHUNK_FRAMES:
            return _EMPTY
        raw = self.stream.read(_CHUNK_FRAMES, exception_on_overflow=False)
        block = self._resampler.process(_to_mono(raw, self.opened_channels))
        if len(block):
            p = max(max(block), -min(block))
            if p > self.peak:
                self.peak = p
            self._sumsq += sum(map(operator.mul, block, block))
            self.samples += len(block)
        return block

    def run(self) -> None:
        try:
            while not self._stop_event.is_set():
                block = self.read_once()
                if not len(block):
                    time.sleep(0.004)
                    continue
                if len(self.queue) >= _MAX_BACKLOG_CHUNKS:
                    self.dropped_samples += len(self.queue.popleft())
                self.queue.append(block)
        except Exception as e:      # a failing source must not take the capture down
            self.error = str(e)
        finally:
            self.finished = True
            self.close()

    def close(self) -> None:
        try:
            self.stream.stop_stream()
            self.stream.close()
        except Exception:
            pass

    # -- mixing ----------------------------------------------------------------
    def has_data(self) -> bool:
        return bool(self._pending) or bool(self.queue)

    def take(self, n: int, timeout: float) -> list[int]:
        """Exactly n samples: whatever arrived in time, zero-padded if it did not."""
        end = time.monotonic() + timeout
        while len(self._pending) < n:
            if self.queue:
                self._pending.extend(self.queue.popleft())
            elif self.finished or time.monotonic() >= end:
                break
            else:
                time.sleep(0.002)
        out = self._pending[:n]
        del self._pending[:n]
        if len(out) < n:
            self.padded_samples += n - len(out)
            self._starved += 1
            out = out + [0] * (n - len(out))
        else:
            self._starved = 0
        return out

    def take_chunk(self, n: int) -> list[int]:
        """Take n samples, waiting only while this source still looks like it is keeping up.

        A source that has starved several chunks in a row (a finished stream, or a
        loopback whose device is simply not playing anything) is no longer waited for —
        otherwise ONE quiet device would throttle the mix below real time and the other
        side's audio would pile up and be dropped.
        """
        wait = 0.0 if (self.finished or self._starved >= 3) else _SECONDARY_WAIT_SEC
        return self.take(n, wait)

    # -- record ----------------------------------------------------------------
    @property
    def rms(self) -> float:
        return math.sqrt(self._sumsq / self.samples) if self.samples else 0.0

    def record(self) -> dict:
        return {
            "role": self.role,
            "present": True,
            "device": self.device_name,
            "device_index": self.device_index,
            "opened_sample_rate": self.opened_rate,
            "opened_channels": self.opened_channels,
            "mixed_at_sample_rate": self.target_rate,
            "resampled": self.opened_rate != self.target_rate,
            "samples_captured": self.samples,
            "peak": self.peak,
            "peak_dbfs": _dbfs(self.peak),
            "rms": round(self.rms, 2),
            "rms_dbfs": _dbfs(self.rms),
            "silent": self.samples > 0 and self.peak == 0,
            "read_error": self.error,
            "dropped_samples_backlog": self.dropped_samples,
            "silence_padded_samples": self.padded_samples,
        }


def _dbfs(level: float) -> float | None:
    return round(20.0 * math.log10(level / 32768.0), 1) if level and level > 0 else None


def _default_loopback_device(pyaudio, p):
    """The loopback of the default OUTPUT device — what everyone else says."""
    try:
        wasapi = p.get_host_api_info_by_type(pyaudio.paWASAPI)
    except Exception as e:
        return None, f"no WASAPI host API: {e}"
    idx = wasapi.get("defaultOutputDevice", -1)
    if idx is None or int(idx) < 0:
        return None, "WASAPI reports no default output device"
    dev = p.get_device_info_by_index(int(idx))
    if dev.get("isLoopbackDevice"):
        return dev, None
    match = next(
        (lb for lb in p.get_loopback_device_info_generator() if dev["name"] in lb["name"]),
        None,
    )
    if match:
        return match, None
    return None, f'no WASAPI loopback device for the default output "{dev["name"]}"'


def _default_input_device(pyaudio, p):
    """The default INPUT device — the operator's own microphone."""
    try:
        wasapi = p.get_host_api_info_by_type(pyaudio.paWASAPI)
    except Exception as e:
        return None, f"no WASAPI host API: {e}"
    idx = wasapi.get("defaultInputDevice", -1)
    if idx is None or int(idx) < 0:
        return None, "WASAPI reports no default input device (no microphone on this machine)"
    dev = p.get_device_info_by_index(int(idx))
    if int(dev.get("maxInputChannels") or 0) < 1:
        return None, f'default input device "{dev["name"]}" exposes no input channels'
    return dev, None


def _open_source(role: str, pyaudio, p, dev: dict, target_rate: int | None,
                 stop_event: threading.Event) -> _Source:
    """Open one WASAPI capture stream. Raises if no candidate format works."""
    native_rate = int(dev.get("defaultSampleRate") or 48000)
    native_channels = int(dev.get("maxInputChannels") or 0) or (
        2 if role == _ROLE_LOOPBACK else 1)
    candidates = [(native_rate, native_channels)]
    if native_channels != 1:
        candidates.append((native_rate, 1))
    for rate in (48000, 16000):
        if (rate, 1) not in candidates:
            candidates.append((rate, 1))
    last: Exception | None = None
    for rate, channels in candidates:
        try:
            stream = p.open(format=pyaudio.paInt16, channels=channels, rate=rate,
                            frames_per_buffer=_CHUNK_FRAMES, input=True,
                            input_device_index=int(dev["index"]))
        except Exception as e:
            last = e
            continue
        return _Source(role, stream, dev, rate, channels, target_rate or rate, stop_event)
    raise RuntimeError(f'could not open {role} "{dev.get("name")}": {last}')


class _Recorder(threading.Thread):
    """Record the meeting into ONE wav by mixing TWO WASAPI sources.

      * loopback of the default OUTPUT device — what the machine PLAYS (everyone else)
      * the default INPUT device              — what the operator SAYS (never played back)

    Loopback alone silently loses the local speaker from every transcript, so both are
    captured and summed sample-wise into the single meeting_audio.wav deliverable.
    Either side may be absent or die mid-run: the capture continues with whatever is
    left and `mix_record()` names the gap.
    """

    def __init__(self, wav_path: str):
        super().__init__(daemon=True)
        self.wav_path = wav_path
        # NOTE: never name this `_stop` — that shadows threading.Thread._stop (an internal
        # method), which crashes at thread teardown with "'Event' object is not callable".
        self._stop_event = threading.Event()
        self.error: str | None = None
        self.frames = 0                 # mono frames WRITTEN to the wav
        self.target_rate = 0
        self.clipped_samples = 0
        self.notes: list[str] = []
        self.sources: dict[str, _Source | None] = {_ROLE_LOOPBACK: None, _ROLE_MIC: None}
        self.absent: dict[str, str] = {}   # role -> why it is not in the file

    def stop(self) -> None:
        self._stop_event.set()

    # -- record ----------------------------------------------------------------
    def gaps(self) -> list[dict]:
        """Named gaps: what is NOT in meeting_audio.wav, and what that costs."""
        out: list[dict] = []
        missing_side = {
            _ROLE_LOOPBACK: "the remote participants' audio is NOT in meeting_audio.wav",
            _ROLE_MIC: "the local operator's own voice is NOT in meeting_audio.wav",
        }
        for role in (_ROLE_LOOPBACK, _ROLE_MIC):
            src = self.sources[role]
            if src is None:
                out.append({"gap": f"{role}_absent",
                            "detail": self.absent.get(role, "not opened"),
                            "consequence": missing_side[role]})
                continue
            if src.error:
                out.append({"gap": f"{role}_failed_midrun", "detail": src.error,
                            "consequence": missing_side[role] + " after the failure point"})
            if src.samples == 0:
                out.append({"gap": f"{role}_no_data",
                            "detail": "the stream opened but the device delivered no audio "
                                      "at all for the whole capture",
                            "consequence": missing_side[role]})
            elif src.peak == 0:
                out.append({"gap": f"{role}_silent",
                            "detail": f"{src.samples} samples captured, peak 0 — the device is "
                                      f"dead or muted, not merely quiet",
                            "consequence": missing_side[role]})
            elif self.frames and src.samples < 0.9 * self.frames:
                out.append({"gap": f"{role}_partial_coverage",
                            "detail": f"this source supplied audio for {src.samples} of the "
                                      f"{self.frames} mixed frames "
                                      f"({100.0 * src.samples / self.frames:.0f}%); silence was "
                                      f"written for the rest",
                            "consequence": f"{role} contributes to only part of the recording"})
            if src.dropped_samples:
                out.append({"gap": f"{role}_backlog_dropped",
                            "detail": f"{src.dropped_samples} samples dropped (mixer could not "
                                      f"keep up with this source)",
                            "consequence": "short losses on this side of the mix"})
        if self.clipped_samples:
            out.append({"gap": "mix_clipped",
                        "detail": f"{self.clipped_samples} summed samples clamped to int16 range",
                        "consequence": "audible distortion on the loudest passages"})
        return out

    def mix_record(self) -> dict:
        """What was ACTUALLY mixed — devices, rates, levels, and either side's absence."""
        sources = []
        for role in (_ROLE_LOOPBACK, _ROLE_MIC):
            src = self.sources[role]
            if src is None:
                sources.append({"role": role, "present": False, "device": None,
                                "reason": self.absent.get(role, "not opened")})
            else:
                sources.append(src.record())
        return {
            "method": "WASAPI output loopback + default input device, summed sample-wise "
                      "into one mono wav (int32 sum, clamped to int16)",
            "output": {
                "path": os.path.abspath(self.wav_path),
                "sample_rate": self.target_rate,
                "channels": 1,
                "sample_width_bytes": 2,
                "frames": self.frames,
                "duration_sec": (round(self.frames / self.target_rate, 2)
                                 if self.target_rate else 0),
            },
            "sources": sources,
            "both_sides_present": all(self.sources[r] is not None
                                      for r in (_ROLE_LOOPBACK, _ROLE_MIC)),
            "clipped_samples": self.clipped_samples,
            "clipped_ratio": (round(self.clipped_samples / self.frames, 6)
                              if self.frames else 0.0),
            "notes": self.notes,
            "gaps": self.gaps(),
        }

    # -- capture ---------------------------------------------------------------
    def run(self) -> None:
        try:
            import pyaudiowpatch as pyaudio
        except Exception as e:
            self.error = f"pyaudiowpatch unavailable: {e}"
            self.absent[_ROLE_LOOPBACK] = self.absent[_ROLE_MIC] = self.error
            return
        p = pyaudio.PyAudio()
        try:
            self._capture(pyaudio, p)
        except Exception as e:
            self.error = str(e)
        finally:
            p.terminate()

    def _open_both(self, pyaudio, p) -> None:
        """Open loopback and mic independently — neither failure aborts the other."""
        target: int | None = None
        for role, finder in ((_ROLE_LOOPBACK, _default_loopback_device),
                             (_ROLE_MIC, _default_input_device)):
            dev, why = finder(pyaudio, p)
            if dev is None:
                self.absent[role] = why or "no device"
                continue
            try:
                src = _open_source(role, pyaudio, p, dev, target, self._stop_event)
            except Exception as e:
                self.absent[role] = str(e)
                continue
            self.sources[role] = src
            if target is None:
                target = src.target_rate
        self.target_rate = target or 0

    def _capture(self, pyaudio, p) -> None:
        self._open_both(pyaudio, p)
        loopback, mic = self.sources[_ROLE_LOOPBACK], self.sources[_ROLE_MIC]
        if loopback is None and mic is None:
            self.error = "no capture source opened — " + "; ".join(
                f"{r}: {w}" for r, w in self.absent.items())
            return
        if loopback is None:
            self.notes.append("output loopback unavailable; recording the local microphone only")
        elif mic is None:
            self.notes.append("microphone unavailable; recording the played (remote) audio only")

        active = [s for s in (loopback, mic) if s is not None]
        for src in active:
            src.start()

        wf = wave.open(self.wav_path, "wb")
        wf.setnchannels(1)
        wf.setsampwidth(p.get_sample_size(pyaudio.paInt16))
        wf.setframerate(self.target_rate)
        try:
            # Neither source paces the mix on its own: the timeline advances whenever
            # EITHER side has audio, and the other contributes silence for that span.
            # (A loopback with nothing playing delivers nothing, and a microphone must
            # not be lost during the stretches when the remote side is quiet.)
            ended: set = set()
            while True:
                for s in active:
                    if s.finished and s.role not in ended:
                        ended.add(s.role)
                        # "early" = before the session asked the recorder to stop
                        if not self._stop_event.is_set() and any(
                                o is not s and not o.finished for o in active):
                            self.notes.append(
                                f"{s.role} ended early ({s.error or 'stream closed'}); "
                                f"the capture continued with the other source alone")
                if not any(s.has_data() for s in active):
                    if all(s.finished for s in active):
                        break
                    time.sleep(0.004)
                    continue

                n = _CHUNK_FRAMES
                blocks = [s.take_chunk(n) for s in active]
                if len(blocks) == 1:
                    out = array.array("h", blocks[0])
                else:
                    out, clipped = _mix(blocks[0], blocks[1])
                    self.clipped_samples += clipped
                wf.writeframes(out.tobytes())
                self.frames += n
        finally:
            wf.close()
            self._stop_event.set()
            for src in (loopback, mic):
                if src is not None:
                    src.join(timeout=5)

        alive = [s for s in (loopback, mic) if s is not None and s.error is None]
        if not alive:
            self.error = "; ".join(
                f"{s.role}: {s.error}" for s in (loopback, mic) if s is not None)


def _record_mix(status: dict, recorder: "_Recorder | None") -> None:
    """State in result.json WHAT WAS ACTUALLY MIXED, and name every gap.

    A run whose mic silently failed and a run where the local speaker said nothing
    produce the same audio; only this record tells them apart.
    """
    if recorder is None:
        status["audio_mix"] = None
        status["capture_gaps"] = [{
            "gap": "capture_never_started",
            "detail": "the recorder was never constructed (the session ended first)",
            "consequence": "meeting_audio.wav holds no audio at all",
        }]
        return
    mix = recorder.mix_record()
    status["audio_mix"] = mix
    status["capture_gaps"] = mix["gaps"]


def _write_result(status: dict, result_path: str, code: int) -> int:
    try:
        with open(result_path, "w", encoding="utf-8") as f:
            json.dump(status, f, ensure_ascii=False, indent=2)
        print("session: result ->", result_path)
    except Exception as e:
        print("session: could not write result.json:", e)
    return code


def run_session(join: str, passcode: str, name: str, *, headless: bool = False,
                max_minutes: int = 240, port: int = 8080) -> int:
    missing_creds = creds.missing_for(["zoom_meeting_sdk"])
    if missing_creds:
        print("STOP — missing credentials:", ", ".join(missing_creds))
        return 2
    dep_missing = _missing_deps()
    if dep_missing:
        print("STOP — install the background-session deps first:")
        for m in dep_missing:
            print("  -", m)
        return 3
    number = bot_join.meeting_number_from(join)
    if not number:
        print("STOP — could not parse a meeting number from:", join)
        return 2

    here = os.path.dirname(os.path.abspath(__file__))
    skill_dir = os.path.normpath(os.path.join(here, ".."))
    page_name = f"bot_join_page_{number}.html"
    cfg = bot_join.build_join_config(number, passcode, display_name=name)
    bot_join.write_join_page(cfg, os.path.join(skill_dir, page_name))

    # Capture output root is INJECTED, not fixed to the installed skill folder — run
    # artifacts should not accumulate inside the skill package. Falls back to the skill
    # folder so an un-configured run still works.
    capture_root = os.environ.get("MEETING_CAPTURE_DIR") or os.path.join(skill_dir, "_sessions")
    session_dir = os.path.join(capture_root, number)
    os.makedirs(session_dir, exist_ok=True)
    wav_path = os.path.join(session_dir, "meeting_audio.wav")
    result_path = os.path.join(session_dir, "result.json")

    status: dict = {"meeting_number": number, "bot_name": name,
                    "consumed_by": "통합 스킬 3 (local whisper transcription)"}
    httpd = _serve(skill_dir, port)
    url = f"http://127.0.0.1:{port}/{page_name}"
    print(f"session: joining meeting {number} as '{name}' (headless={headless}) ...")

    from playwright.sync_api import sync_playwright

    recorder: _Recorder | None = None
    reason = "unknown"
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(
                headless=headless, args=["--autoplay-policy=no-user-gesture-required"]
            )
            context = browser.new_context(permissions=["microphone", "camera"])
            page = context.new_page()
            page.goto(url)
            try:
                page.wait_for_function(
                    "() => window.__joined === true || window.__error === true", timeout=90000
                )
            except Exception:
                pass

            if page.evaluate("() => window.__error === true"):
                status.update(ok=False, reason="join failed",
                              detail=page.evaluate("() => window.__status"))
                browser.close()
                return _write_result(status, result_path, 1)
            if not page.evaluate("() => window.__joined === true"):
                status.update(ok=False, reason="join timed out (90s)")
                browser.close()
                return _write_result(status, result_path, 1)

            print("session: joined. recording audio (output loopback + microphone, mixed) ...")
            recorder = _Recorder(wav_path)
            recorder.start()
            deadline = time.time() + max_minutes * 60
            while True:
                if page.evaluate("() => window.__ended === true"):
                    reason = "meeting ended / bot left"
                    break
                if time.time() > deadline:
                    reason = f"max duration reached ({max_minutes}m)"
                    break
                if recorder.error:
                    reason = f"recorder error: {recorder.error}"
                    break
                time.sleep(2)

            recorder.stop()
            recorder.join(timeout=10)
            browser.close()

        ok = recorder is not None and not recorder.error
        status.update(ok=ok, reason=reason, audio_path=wav_path,
                      audio_frames=(recorder.frames if recorder else 0),
                      recorder_error=(recorder.error if recorder else None))
        _record_mix(status, recorder)
        print(f"session: done — {reason}. audio -> {wav_path}")
        for gap in status.get("capture_gaps", []):
            print(f"session: GAP {gap['gap']} — {gap['consequence']}")
        return _write_result(status, result_path, 0 if ok else 1)
    except Exception as e:
        # Never leave the run without a result: record the crash and stop the recorder.
        status.update(ok=False, reason=f"session crashed: {e}", audio_path=wav_path,
                      audio_frames=(recorder.frames if recorder else 0))
        try:
            if recorder is not None:
                recorder.stop()
                recorder.join(timeout=10)
        except Exception:
            pass
        _record_mix(status, recorder)
        print("session: crashed —", e)
        return _write_result(status, result_path, 1)
    finally:
        try:
            httpd.shutdown()
        except Exception:
            pass


def probe_audio(seconds: float = 0.5) -> dict:
    """Open BOTH capture sources briefly and report each one — the diagnostic path.

    Reports the remote side (output loopback) AND the local side (microphone): device,
    rate, channels, and the level actually seen, so a dead or muted mic is visible
    BEFORE the meeting rather than after the transcript comes back with one voice.
    """
    out: dict = {"target_sample_rate": None, "sources": {}}
    try:
        import pyaudiowpatch as pyaudio
    except Exception as e:
        out["error"] = f"pyaudiowpatch unavailable: {e}"
        return out
    p = pyaudio.PyAudio()
    stop = threading.Event()
    target: int | None = None
    try:
        for role, finder in ((_ROLE_LOOPBACK, _default_loopback_device),
                             (_ROLE_MIC, _default_input_device)):
            dev, why = finder(pyaudio, p)
            if dev is None:
                out["sources"][role] = {"role": role, "present": False, "reason": why}
                continue
            try:
                src = _open_source(role, pyaudio, p, dev, target, stop)
            except Exception as e:
                out["sources"][role] = {"role": role, "present": False, "reason": str(e)}
                continue
            target = target or src.target_rate
            try:
                end = time.monotonic() + seconds
                while time.monotonic() < end:
                    if not len(src.read_once()):
                        time.sleep(0.004)
            except Exception as e:
                src.error = str(e)
            src.close()
            rec = src.record()
            # An idle loopback delivers nothing at all when the machine is playing
            # nothing — that is normal before a meeting, and is NOT a dead device.
            rec["delivered_audio"] = src.samples > 0
            rec["probe_seconds"] = seconds
            out["sources"][role] = rec
        out["target_sample_rate"] = target
    finally:
        p.terminate()
    return out


def _do_check() -> int:
    print("=== dependency check ===")
    dep_missing = _missing_deps()
    if dep_missing:
        for m in dep_missing:
            print("  MISSING:", m)
    else:
        print("  playwright + pyaudiowpatch: OK")
    print("=== credentials (zoom_meeting_sdk) ===")
    print("  missing:", creds.missing_for(["zoom_meeting_sdk"]) or "none")
    print("=== audio capture — BOTH sides of the mix ===")
    probe = probe_audio()
    if probe.get("error"):
        print("  could not query audio:", probe["error"])
        return 0
    label = {_ROLE_LOOPBACK: "remote (output loopback)", _ROLE_MIC: "local (microphone)"}
    for role in (_ROLE_LOOPBACK, _ROLE_MIC):
        s = probe["sources"].get(role) or {"present": False, "reason": "not probed"}
        if not s.get("present"):
            print(f'  {label[role]}: ABSENT — {s.get("reason")}')
            continue
        if not s.get("delivered_audio"):
            level = "no audio in the probe window (idle — nothing playing/spoken)"
        elif s.get("silent"):
            level = f'SILENT — {s["samples_captured"]} samples, peak 0 (dead or muted device)'
        else:
            level = f'peak {s["peak"]} ({s["peak_dbfs"]} dBFS), rms {s["rms"]}'
        print(f'  {label[role]}: OPEN — {s["device"]} @ {s["opened_sample_rate"]} Hz '
              f'x{s["opened_channels"]} -> mixed at {s["mixed_at_sample_rate"]} Hz')
        print(f'      level: {level}')
    if not (probe["sources"].get(_ROLE_MIC) or {}).get("present"):
        print("  NOTE: with no microphone the local speaker's voice will NOT be in the wav; "
              "the capture still runs and result.json records the gap.")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="core.session")
    ap.add_argument("--join", metavar="URL_OR_NUMBER", default=None)
    ap.add_argument("--passcode", default="")
    ap.add_argument("--name", default=None, help="bot display name (else $BOT_DISPLAY_NAME, else report_bot)")
    ap.add_argument("--headless", action="store_true",
                    help="run browser headless (audio may be silent headless — prefer default)")
    ap.add_argument("--max-minutes", type=int, default=240)
    ap.add_argument("--port", type=int, default=8080)
    ap.add_argument("--check", action="store_true",
                    help="verify deps + creds + BOTH audio sources (loopback and mic), then exit")
    args = ap.parse_args(argv)

    if args.check:
        return _do_check()
    if not args.join:
        print("STOP — provide --join <url-or-number>, or --check")
        return 2
    name = args.name or os.environ.get("BOT_DISPLAY_NAME") or "report_bot"
    return run_session(args.join, args.passcode, name, headless=args.headless,
                       max_minutes=args.max_minutes, port=args.port)


if __name__ == "__main__":
    raise SystemExit(main())
