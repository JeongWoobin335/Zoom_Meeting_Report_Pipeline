"""What this stage needs BEFORE it joins a meeting — measured, never assumed.

    python -m core.preflight
    python -m core.preflight --join "https://us06web.zoom.us/j/86882727305?pwd=…" \
        --passcode 1dYHfw --name "회의기록봇"
    python -m core.preflight --resume run_86882727305_20260728_090000 --name "회의기록봇"

WHY THIS EXISTS. This stage is entered BY RESUME, at meeting time, by a process sharing no
continuity with the one that opened the run — quite possibly days later, and quite possibly by
someone who did not open it. That person gets one chance: the meeting cannot be re-asked. This
runs FIRST and prints the whole picture in one pass, so what is missing is asked for BEFORE the
meeting rather than discovered in the transcript afterwards.

EVERY REQUIRED ITEM GETS A LINE, PRESENT OR ABSENT, saying what it is and what depends on it.
A row that only speaks up when it is missing leaves a reader unable to see why the things they
already have matter, or which absent one to chase first. Only the ABSENT rows additionally say
where the value comes from — that line is dead weight once you have the value.

THE MICROPHONE IS WHY THIS IS WORTH RUNNING. The recorder mixes the output loopback (everyone
else) with the microphone (the operator's own voice, which is never played back locally and so
never reaches the loopback). A run whose mic silently failed and a run where the local speaker
said nothing produce the SAME audio. Both sides are probed and reported here — before the
meeting — because afterwards the only evidence is a transcript with one voice in it.

WHAT THIS DOES NOT DO — the boundary matters. It REPORTS. It joins nothing, records nothing,
writes no join page, writes no credential, and creates no session. The audio probe opens each
device for a fraction of a second to read its level and closes it again; nothing is written.

ONE THING IT DELIBERATELY DOES NOT ANSWER FOR YOU: the bot's display name. This package
requires that the operator be ASKED what the bot appears as in the participant list, and never
silently defaulted. This preflight therefore shows the name as an input that WILL BE ASKED — it
does not resolve one on your behalf, and an environment default does not count as an answer.

NO SECRET VALUE IS EVER PRINTED. Presence only — the value is not read for reporting.
"""
from __future__ import annotations

import argparse
import glob
import importlib.util
import json
import os
import sys
import textwrap

from . import bot_join, creds, session

_WIDTH = 96


def _wrap(prefix: str, text: str, hang: str | None = None) -> list[str]:
    """One labelled entry, wrapped to a readable width with a hanging indent.

    A row a reader cannot scan is a row that does not do its job, and these rows are long on
    purpose — every one says what the thing is AND what breaks without it.
    """
    body = " " * len(prefix) if hang is None else hang
    return textwrap.wrap(str(text), width=_WIDTH, initial_indent=prefix,
                         subsequent_indent=body, break_long_words=False,
                         break_on_hyphens=False) or [prefix.rstrip()]


# ---------------------------------------------------------------------------
# Orientation. Two or three lines each — where the reader is, not a data dictionary.
# ---------------------------------------------------------------------------
RECEIVES = [
    "the opened run from meeting_open_and_invite (통합 스킬 2a): its durable record holds the "
    "meeting reference — the join URL and the passcode this stage joins with. Entry is BY "
    "RESUME against that record, possibly days later.",
    "the Meeting SDK credential group from credential_access_foundation (통합 스킬 1), signed "
    "into a join signature at call time. NOT the Server-to-Server OAuth token that "
    "meeting_open_and_invite uses — substituting it fails in a way that mimics a bug.",
    "from the operator, in chat: the display name the bot appears as in the participant list.",
]

PRODUCES = [
    "one meeting_audio.wav under MEETING_CAPTURE_DIR — the output loopback and the microphone "
    "mixed into a single file — beside a result.json naming every capture gap "
    "(microphone_absent, loopback_silent, mix_clipped, …).",
    "read next by transcribe_captured_audio (통합 스킬 3), which consumes that wav and the "
    "named gaps; a gap in the record is a fact that stage uses, not a caveat to recite.",
]


# ---------------------------------------------------------------------------
# Measuring
# ---------------------------------------------------------------------------

def _run_record_roots() -> list[str]:
    """Where meeting_open_and_invite (통합 스킬 2a) leaves its run records.

    Its own default is a folder inside ITS installed skill, so the sibling path is checked
    after the injected one. Read-only, both of them.
    """
    roots = []
    injected = os.environ.get("MEETING_RUN_DIR")
    if injected:
        roots.append(injected)
    here = os.path.dirname(os.path.abspath(__file__))
    roots.append(os.path.normpath(
        os.path.join(here, "..", "..", "meeting_open_and_invite", "_runs")))
    return roots


def resume_record(run_id: str) -> tuple[dict | None, str]:
    """READ the run record meeting_open_and_invite opened. Nothing is written.

    Returns (record or None, a sentence saying where it was found or why it was not).
    """
    tried = []
    for root in _run_record_roots():
        path = os.path.join(root, f"{run_id}.json")
        tried.append(path)
        if os.path.isfile(path):
            try:
                with open(path, encoding="utf-8") as f:
                    return json.load(f), f"read from {path}"
            except Exception as e:  # noqa: BLE001 — the reason matters, not the traceback
                return None, f"found at {path} but could not be read: {type(e).__name__}"
    return None, ("no run record with that id under " + " or ".join(tried)
                  + " — check MEETING_RUN_DIR, or take the join URL and passcode from the "
                    "operator directly")


def _chromium_present() -> tuple[bool | None, str]:
    """Is the browser itself downloaded? The pip install does NOT bring it, and that is the
    single easiest thing in this stage to have half-done."""
    root = os.environ.get("PLAYWRIGHT_BROWSERS_PATH") or os.path.join(
        os.path.expanduser("~"), "AppData", "Local", "ms-playwright")
    if not os.path.isdir(root):
        return False, f"no browser directory at {root}"
    found = sorted(os.path.basename(p) for p in glob.glob(os.path.join(root, "chromium-*")))
    if found:
        return True, f"{', '.join(found)} under {root}"
    return False, f"{root} exists but holds no chromium-* build"


def _dep_present(module: str) -> bool:
    try:
        return importlib.util.find_spec(module) is not None
    except (ImportError, ValueError):
        return False


def checklist(args: argparse.Namespace, *, probe: bool = True) -> dict:
    # ---- the meeting to join: --join, or the run to resume ----
    record, record_note = (None, "")
    join_source = None
    number = bot_join.meeting_number_from(args.join) if args.join else ""
    passcode = args.passcode or ""
    if args.resume:
        record, record_note = resume_record(args.resume)
        if record:
            meeting = record.get("meeting", {}) or {}
            if not number:
                number = str(meeting.get("meeting_number") or "")
                join_source = (f"run {args.resume} — meeting {number}, opened "
                               f"{record.get('opened_at', '?')}")
            if not passcode:
                passcode = meeting.get("passcode") or ""
    if number and join_source is None:
        join_source = f"meeting {number}, from --join"

    rows: list[dict] = [
        {
            "name": "the meeting to join",
            "blocking": True,
            "what": ("the live meeting, as a join URL or a bare meeting number (--join), OR the "
                     "id of the run meeting_open_and_invite (통합 스킬 2a) already opened "
                     "(--resume), whose record carries both"),
            "needed_by": ("everything. This stage creates and schedules nothing — it joins a "
                          "meeting that already exists, and without the number there is "
                          "nothing to join"),
            "present": bool(number),
            "state": join_source,
            "supply": ("--resume <run id> against the record meeting_open_and_invite printed "
                       "when it opened the run (its hand-forward block), or the operator gives "
                       "the join URL in chat -> --join \"https://us06web.zoom.us/j/…\""),
        },
        {
            "name": "the passcode",
            "blocking": False,
            "what": "the meeting passcode the Meeting SDK join is signed against",
            "needed_by": ("the join itself, whenever the meeting has one — and most do. The "
                          "runtime does not stop without it; it warns and then the join fails "
                          "at the far end, which is a worse place to find out. It travels in "
                          "the same run record as the join URL"),
            "present": bool(passcode),
            # Presence only — the passcode is shown as supplied, never echoed back.
            "state": (("supplied, from --passcode" if args.passcode
                       else "supplied, read from the run record") if passcode else None),
            "supply": ("--passcode <pc>, or let --resume take it from the run record; the "
                       "operator can also read it off the invitation"),
        },
        {
            "name": "the bot display name",
            "blocking": True,
            "ask": True,
            "what": ("what the bot appears as in the participant list. Everyone in the meeting "
                     "sees it — the bot joins VISIBLY, which is the whole basis of the consent "
                     "posture"),
            "needed_by": ("the join. This package requires that the operator be ASKED and never "
                          "silently defaulted, so this row does not resolve one for you: "
                          "$BOT_DISPLAY_NAME is not an answer, and 'report_bot' is a fallback "
                          "ONLY if the operator explicitly declines to choose"),
            "present": bool(args.name),
            "state": (f"the operator's answer, passed as {args.name!r}" if args.name else None),
            "supply": ("ASK the operator, then --name \"회의기록봇\". "
                       + (f"($BOT_DISPLAY_NAME is set to {os.environ.get('BOT_DISPLAY_NAME')!r} "
                          "on this machine — usable only once the operator says that is the "
                          "name they want.)" if os.environ.get("BOT_DISPLAY_NAME") else
                          "($BOT_DISPLAY_NAME is not set on this machine.)")),
        },
    ]

    # ---- credentials ----
    cred_names = creds.REQUIRED["zoom_meeting_sdk"]
    absent = [n for n in cred_names if not creds.present(n)]
    creds_rows = [{
        "name": "zoom_meeting_sdk",
        "blocking": True,
        "names": cred_names,
        "what": ("the Meeting SDK app key/secret this stage signs the join with. Drawn from "
                 "credential_access_foundation (통합 스킬 1)'s custody hub — declared there, not "
                 "owned here"),
        "needed_by": ("the join, and nothing else here. Note the CLASS: a Server-to-Server "
                      "OAuth / REST token does NOT authenticate a join, and substituting one "
                      "fails in a way that mimics a bug. Those OAuth credentials belong to "
                      "meeting_open_and_invite (통합 스킬 2a); they are not read here and their "
                      "presence proves nothing about this stage"),
        "absent": absent,
        "present": not absent,
        "supply": ("the operator can give both values in chat, or name a KEY=VALUE file that "
                   "holds them. Either way they are STORED BY credential_access_foundation "
                   "(통합 스킬 1), never typed into this stage: in that skill's folder run  "
                   "python -m core.setup --from-file <file> --apply  (or set each name with  "
                   "setx NAME \"…\"  and open a new terminal). They come from a Meeting SDK "
                   "app on the Zoom marketplace — a DIFFERENT app from the OAuth one."),
    }]

    # ---- dependencies ----
    chromium_ok, chromium_note = _chromium_present()
    deps = [
        {"name": "playwright", "blocking": True, "present": _dep_present("playwright"),
         "what": "drives the browser that runs the Web Meeting SDK and holds the bot in",
         "needed_by": ("the background session runner (core.session), which is the only path "
                       "that actually joins and records. Writing the join page alone "
                       "(core.run) is standard library and does not need it"),
         "supply": "pip install -r requirements.txt", "state": None},
        {"name": "chromium (browser)", "blocking": True, "present": bool(chromium_ok),
         "what": "the browser binary itself — a SEPARATE download from the pip install",
         "needed_by": ("the same session runner. This is the easiest thing here to have "
                       "half-done: playwright imports fine and the join still cannot start"),
         "supply": "playwright install chromium", "state": chromium_note},
        {"name": "pyaudiowpatch", "blocking": True, "present": _dep_present("pyaudiowpatch"),
         "what": "WASAPI capture on Windows — both the output loopback and the microphone",
         "needed_by": ("the recording. Without it the bot can sit in the meeting and nothing "
                       "is captured at all, which is the whole deliverable"),
         "supply": "pip install -r requirements.txt", "state": None},
    ]

    # ---- the two audio sides ----
    audio_rows: list[dict] = []
    probe_result: dict = {}
    if probe:
        probe_result = session.probe_audio()
    sides = [
        ("loopback", "audio: output loopback",
         "the loopback of the default OUTPUT device — what this machine PLAYS, i.e. every "
         "OTHER participant's voice",
         "the remote half of the recording. Without it meeting_audio.wav holds only the local "
         "microphone, and the meeting itself is not in the file"),
        ("microphone", "audio: microphone",
         "the default INPUT device — the operator's OWN voice, which goes out through the mic "
         "and is never played back locally, so it never reaches the loopback",
         "the local half of the recording. Without it the operator is absent from the wav and "
         "from every transcript built on it — and the failure is INVISIBLE afterwards, because "
         "a dead mic and a silent operator produce identical audio"),
    ]
    for role, title, what, needed in sides:
        src = (probe_result.get("sources") or {}).get(role) or {}
        if probe_result.get("error"):
            present, state = False, f"could not probe: {probe_result['error']}"
        elif not src.get("present"):
            present, state = False, str(src.get("reason") or "not probed")
        else:
            present = True
            if not src.get("delivered_audio"):
                level = "no audio in the probe window (idle — nothing playing or being said)"
            elif src.get("silent"):
                level = (f"SILENT — {src['samples_captured']} samples at peak 0: the device is "
                         "dead or muted, not merely quiet")
            else:
                level = f"peak {src['peak']} ({src['peak_dbfs']} dBFS), rms {src['rms']}"
            state = (f"{src['device']} @ {src['opened_sample_rate']} Hz x"
                     f"{src['opened_channels']} -> mixed at {src['mixed_at_sample_rate']} Hz; "
                     f"{level}")
        audio_rows.append({
            "name": title, "blocking": True, "what": what, "needed_by": needed,
            "present": present, "state": state,
            "supply": ("this is a MACHINE fact, not a value anyone can hand over: make the "
                       "device the Windows default and unmute it, then re-run this preflight. "
                       "The capture will still run on whichever side opens, and result.json "
                       "will carry the named gap — but the missing side cannot be recovered "
                       "after the meeting"),
        })

    capture_dir = os.environ.get("MEETING_CAPTURE_DIR")
    here = os.path.dirname(os.path.abspath(__file__))
    effective = capture_dir or os.path.normpath(os.path.join(here, "..", "_sessions"))
    dirs = [{
        "name": "MEETING_CAPTURE_DIR",
        "blocking": False,
        "what": "where meeting_audio.wav and result.json land",
        "needed_by": ("transcribe_captured_audio (통합 스킬 3), which reads both. It defaults to "
                      "a folder inside this installed skill, which is where to look for a "
                      "capture; set the variable if you want them somewhere else"),
        "present": bool(capture_dir),
        "state": f"set to {capture_dir}" if capture_dir else None,
        "effective": os.path.join(effective, number or "<meeting number>"),
        "supply": "setx MEETING_CAPTURE_DIR \"D:\\meeting_captures\"  (then open a NEW terminal)",
    }]

    all_rows = rows + creds_rows + deps + audio_rows
    blocking_absent = [r["name"] for r in all_rows if r["blocking"] and not r["present"]]
    return {
        "inputs": rows,
        "credentials": creds_rows,
        "dependencies": deps,
        "audio": audio_rows,
        "dirs": dirs,
        "resume_note": record_note,
        "credential_source": ("credential_access_foundation (통합 스킬 1)'s custody hub"
                              if creds.REUSED_FROM_FOUNDATION else
                              "this skill's standalone fallback — credential_access_foundation "
                              "(통합 스킬 1) is NOT installed alongside it"),
        "blocking_absent": blocking_absent,
        "can_run": not blocking_absent,
    }


def _row(r: dict, ok: str, no: str, bad: str, ask: str) -> list[str]:
    if r["present"]:
        mark = ok
    elif r.get("ask"):
        mark = ask
    else:
        mark = bad if r["blocking"] else no
    tag = ("MUST ASK" if r.get("ask") else ("BLOCKING" if r["blocking"] else "optional"))
    out = _wrap(f"{mark}{r['name']:<22} {tag:<9} ", r["what"])
    out += _wrap("        needed for: ", r["needed_by"])
    if r.get("absent"):
        out += _wrap("        missing:    ", ", ".join(r["absent"]))
    if r["present"]:
        if r.get("state"):
            out += _wrap("        found:      ", r["state"])
    else:
        if r.get("state"):
            out += _wrap("        state:      ", r["state"])
        out += _wrap("        supply by:  ", r["supply"])
    return out


def report(chk: dict) -> list[str]:
    out: list[str] = []
    ok, no, bad, ask = "  OK  ", "  --  ", "  !!  ", "  ??  "

    out.append("PREFLIGHT — bot_join_and_capture (통합 스킬 2b). Reports only: nothing is joined,")
    out.append("nothing is recorded, no page and no credential is written.")
    out.append("")
    out.append("WHAT THIS STAGE RECEIVES, AND FROM WHERE")
    for line in RECEIVES:
        out += _wrap("  · ", line, "    ")
    out.append("")
    out.append("WHAT THIS STAGE PRODUCES, AND WHO READS IT NEXT")
    for line in PRODUCES:
        out += _wrap("  · ", line, "    ")

    out.append("")
    out.append("REQUIRED INPUTS  (every one, present or absent)")
    for r in chk["inputs"]:
        out += _row(r, ok, no, bad, ask)
        # The resume read belongs under the row it answers, not in a footnote.
        if chk["resume_note"] and r is chk["inputs"][0]:
            out += _wrap("        run record: ", chk["resume_note"])

    out.append("")
    out.append("CREDENTIALS  (governed by credential_access_foundation (통합 스킬 1), none "
               "owned here")
    out.append(f"              — read from {chk['credential_source']})")
    for c in chk["credentials"]:
        out += _row(c, ok, no, bad, ask)

    out.append("")
    out.append("DEPENDENCIES  (needed by the background session runner, core.session)")
    for d in chk["dependencies"]:
        out += _row(d, ok, no, bad, ask)

    out.append("")
    out.append("AUDIO — BOTH SIDES OF THE MIX  (probed now; the recorder mixes them into ONE wav)")
    for a in chk["audio"]:
        out += _row(a, ok, no, bad, ask)

    out.append("")
    out.append("WHERE THE CAPTURE LANDS")
    for d in chk["dirs"]:
        out += _row(d, ok, no, bad, ask)
        out += _wrap("        lands at:   ", d["effective"])

    out.append("")
    out.append("HOW TO SUPPLY WHAT IS MISSING")
    out.append("  The operator can give any value in chat, or name a file that holds it.")
    out.append("    · the meeting     -> --resume <run id> reads it out of the record")
    out.append("                         meeting_open_and_invite wrote; or in chat -> --join")
    out.append("                         \"<url>\" --passcode <pc>")
    out.append("    · the bot name    -> ASK the operator, then --name \"<name>\". Never")
    out.append("                         defaulted silently.")
    out.append("    · a credential    -> in chat, or a KEY=VALUE file, and either way it is")
    out.append("                         stored by credential_access_foundation (통합 스킬 1):")
    out.append("                         python -m core.setup --from-file <file> --apply, or")
    out.append("                         setx NAME \"…\". Never typed here, never printed back.")
    out.append("    · a dependency    -> pip install -r requirements.txt, then")
    out.append("                         playwright install chromium")
    out.append("    · an audio device -> a machine setting, not a value: make it the Windows")
    out.append("                         default and unmute it.")
    out.append("    · the output dir  -> the MEETING_CAPTURE_DIR environment variable")

    out.append("")
    if chk["blocking_absent"]:
        out.append("NOT READY — blocking items absent: " + ", ".join(chk["blocking_absent"]))
        out.append("Ask the operator for exactly those, then re-run this preflight. Nothing has")
        out.append("been joined and nothing has been recorded.")
        out.append("Note what 'blocking' means on the two audio rows: they block a COMPLETE")
        out.append("recording. core.session refuses only when NEITHER side opens — with one side")
        out.append("it records anyway and names the gap in result.json, and the side that was")
        out.append("missing cannot be recovered once the meeting is over.")
    else:
        out.append("READY TO RUN — every blocking item is present, both audio sides opened, and")
        out.append("the bot name is the operator's own answer. Launch the capture ONCE as a")
        out.append("background task and wait for its completion notification:")
        out.append("  python -m core.session --join \"<url>\" --passcode <pc> --name \"<name>\"")
        out.append("Presence is not permission: the join is still authenticated by Zoom, and the")
        out.append("session runner re-checks credentials and dependencies before it starts.")
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="core.preflight",
        description="Report what this stage needs before it joins a meeting. Changes nothing.")
    ap.add_argument("--join", metavar="URL_OR_NUMBER", default=None,
                    help="the existing meeting to join")
    ap.add_argument("--passcode", default="", help="meeting passcode")
    ap.add_argument("--resume", metavar="RUN_ID", default=None,
                    help="read the join URL and passcode out of the run record "
                         "meeting_open_and_invite opened")
    ap.add_argument("--name", default=None,
                    help="the bot display name the OPERATOR chose (ask first; never defaulted)")
    ap.add_argument("--no-audio-probe", action="store_true",
                    help="skip opening the audio devices (they are opened for a fraction of a "
                         "second to read their levels; nothing is recorded either way)")
    args = ap.parse_args(argv)

    chk = checklist(args, probe=not args.no_audio_probe)
    print("\n".join(report(chk)))
    return 0 if chk["can_run"] else 2


if __name__ == "__main__":
    sys.exit(main())
