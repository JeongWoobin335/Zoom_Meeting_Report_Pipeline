"""Capture handoff for the in-meeting bot.

Honest scope: the bot join page (bot_join.py) puts a participant into the meeting so
the meeting audio plays on this machine. Capturing that audio takes TWO sources, not
one — the Windows output-device loopback (what the machine PLAYS: everyone else) and
the input device (what the operator SAYS, which is never played back locally and so
never appears in the loopback). Both are mixed into the ONE .wav the transcription
stage (통합 스킬 3) consumes. This module does NOT itself record audio (core.session
does); it declares the capture plan and the output location so the next stage has a
defined input.

Standard library only.
"""
from __future__ import annotations

import os


def capture_plan(session_dir: str, output_device: str | None = None,
                 input_device: str | None = None) -> dict:
    """Declare where captured audio should land and how it is captured.

    output_device: the Windows audio OUTPUT device the meeting plays through, which a
    loopback recorder listens to (e.g. 'Realtek HD Audio 2nd output').
    input_device:  the Windows audio INPUT device (microphone) carrying the operator's
    own voice — WITHOUT it the local speaker is missing from every transcript.
    Both are injected at runtime; never hardcoded to one machine.
    """
    os.makedirs(session_dir, exist_ok=True)
    audio_path = os.path.join(session_dir, "meeting_audio.wav")
    return {
        "method": "two WASAPI sources mixed into one mono wav: output-device loopback "
                  "(remote participants) + input device (local operator); no container",
        "sources": {
            "loopback_output_device": output_device
            or os.environ.get("MEETING_OUTPUT_DEVICE", "<default WASAPI output device>"),
            "microphone_input_device": input_device
            or os.environ.get("MEETING_INPUT_DEVICE", "<default WASAPI input device>"),
        },
        "audio_output_path": os.path.abspath(audio_path),
        "consumed_by": "transcription stage (통합 스킬 3) — local whisper, no diarization",
        "gap_policy": "Either source may be absent; the capture continues with the other "
                      "and the absence is written to result.json as a NAMED GAP "
                      "(loopback_absent / microphone_absent), because a run whose mic "
                      "failed and a run where nobody spoke locally sound identical.",
        "note": "core.session opens both once the bot has joined, mixes them sample-wise "
                "(wide sum, clamped), stops at meeting end, and lands the .wav at "
                "audio_output_path beside result.json.",
    }
