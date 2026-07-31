"""RUN PREFLIGHT — everything this stage needs, said BEFORE it needs it.

    python -m core.run --preflight
    python -m core.run --preflight --audio "...\\meeting_audio.wav" --source-run <capture run id>

WHY THIS EXISTS. The operator who built this pipeline has the audio in hand, the checkpoint
cached and the recognizer installed, so they never walk the path a recipient walks. A fresh
recipient who ran the documented command got:

    STOP — give --audio <path to the .wav handed over by ...>

— a flag name. Not what that file is, not who produced it, not which of the other inputs are
also required, not which are optional, and not what the stage will demand once the file is
found. That output is usable only by someone who already knows the answer.

ONE PASS, NOT ONE STOP PER MISSING THING. The obvious shape is to let the run fail, fix the
thing it named, and run again — discovering the next requirement each time you get further.
Everything below is knowable now, so all of it is said now.

EVERY REQUIRED ITEM GETS A LINE WHETHER IT IS PRESENT OR NOT, with what it is and what breaks
without it. A row that only speaks up when it is missing leaves a reader unable to see why the
things they already have matter, or which absent one to chase first. WHERE THE VALUE COMES FROM
is added only for the absent ones — it is the one line that is dead weight once you have it.

WHAT THIS MODULE DOES NOT DO — the boundary matters.

It MEASURES AND REPORTS. Nothing is transcribed, no model is loaded, no file is written and no
directory is created. A green line here is a convenience, never a permission: `core/run.py`'s
own preflight-stop still runs at the top of a real transcription and is the thing entitled to
refuse.

AND IT DOES NOT ANSWER THE TWO QUESTIONS. This composite ASKS which checkpoint and which
language, every run, and never assumes either. They appear below as inputs that WILL BE ASKED —
named, with the flag that carries the answer — and this module supplies neither. Reporting which
checkpoints happen to be cached is a measurement of this machine; it is not a recommendation and
it is not the answer.
"""
from __future__ import annotations

import importlib.util
import os

from . import engine

STAGE = "transcribe_captured_audio (통합 스킬 3)"

# Two or three lines of ORIENTATION. Not a data dictionary and not a flow map — a long map
# printed every run is exactly the noise this pipeline just finished removing.
RECEIVES = [
    "one finished capture's audio — the .wav that bot_join_and_capture (통합 스킬 2b) wrote when "
    "the meeting ended, together with the run id that capture belongs to",
    "two answers from the operator, asked fresh every run and never assumed: WHICH CHECKPOINT "
    "and WHICH LANGUAGE",
    "no credential. The recognizer runs in this process on a public checkpoint and no audio "
    "leaves this machine",
]

PRODUCES = [
    "one closed transcript artifact — `<artifact_id>.json` in the out-dir, carrying the text and "
    "the profile, gate, timing and speaker basis that produced it, plus a lossy `.md` caption view",
    "read next by judge_transcript_purpose (통합 스킬 4), which reads the JSON from outside and "
    "settles what kind of output the material should become. Hand the JSON forward, never the .md",
]

# What a run needs. `blocking` is stated on every row, present or absent.
# `ask` marks an input this composite DEMANDS AN ANSWER FOR and this module refuses to supply.
INPUTS: list[dict] = [
    {
        "key": "--audio",
        "name": "captured audio (.wav)",
        "what": "the finished capture's audio, handed over by bot_join_and_capture (통합 스킬 2b)",
        "blocking": True,
        "needed_for": ("everything here. There is nothing to recognize without it, so no artifact "
                       "is written and judge_transcript_purpose (통합 스킬 4) receives nothing"),
        "where": ("the file bot_join_and_capture wrote at the end of the meeting. The operator can "
                  "give the path in chat, or name the file that holds it; it is carried by "
                  "`--audio <path>`"),
    },
    {
        "key": "--source-run",
        "name": "capture run id",
        "what": "the bot_join_and_capture (통합 스킬 2b) run this audio came from",
        "blocking": False,
        "needed_for": ("the artifact's origin block. Without it the transcript is still written and "
                       "still closed — and it cannot name the capture it came from, so nothing "
                       "downstream can walk back from the transcript to the meeting"),
        "where": ("the run id bot_join_and_capture reported for that capture. The operator can give "
                  "it in chat, or name the capture result file that holds it; it is carried by "
                  "`--source-run <id>`"),
    },
    {
        "key": "checkpoint",
        "name": "which checkpoint",
        "what": ("which Whisper checkpoint the recognizer runs. This composite ASKS; it is never "
                 "assumed, and it is NOT answered here"),
        "blocking": True,
        "ask": True,
        "needed_for": ("the engine profile — checkpoint, runtime and settings are ONE unit of "
                       "attribution bound to the text emitted, and a profile missing an axis names "
                       "something that could be any of several recognizers"),
        "where": ("the operator's answer, in chat. It is carried by `--checkpoint <name>`; "
                  "`python -m core.run --list-checkpoints` prints what this runtime accepts and "
                  "what a switch costs. The cache table below measures this machine — it is not "
                  "the answer"),
    },
    {
        "key": "language",
        "name": "which language",
        "what": ("the language of the meeting. This composite ASKS; omitting it means AUTO-DETECT, "
                 "which is a choice and not the absence of one, and it is NOT answered here"),
        "blocking": True,
        "ask": True,
        "needed_for": ("what the recognizer decodes as. A wrong or drifting auto-detection on "
                       "code-switched speech is the failure this question exists to prevent"),
        "where": ("the operator's answer, in chat. It is carried by `--language <ISO code>` — "
                  "e.g. `--language ko`. Omitting the flag is the auto-detect answer, and it is an "
                  "answer the operator gives rather than one taken by default"),
    },
    {
        "key": "faster-whisper",
        "name": "faster-whisper importable",
        "what": "the recognizer runtime this build is fixed to (CTranslate2 backend)",
        "blocking": True,
        "needed_for": "the recognition itself. Nothing in this stage runs without it",
        "where": "`pip install faster-whisper` — one install; the checkpoint is a runtime argument",
    },
    {
        "key": "--out-dir",
        "name": "where the artifact lands",
        "what": "the directory the transcript artifact and its caption view are written to",
        "blocking": False,
        "needed_for": ("nothing at run time — it has a default. Transcripts land in "
                       "`<skill>/_transcripts`, beside the skill that wrote them"),
        "where": ("nothing to supply — the default is in force. `--out-dir <path>` puts them "
                  "somewhere else if you want them somewhere else"),
    },
]

# Two flags that exist and are DEFAULTS-OFF for a reason.
NOT_A_FIX = [
    ("--no-vad",
     "disables the pre-recognition gate. Without the gate, silence reaches a model that answers "
     "silence with fluent invented text — and BOTH default confidence filters pass it, because "
     "hallucinated output carries elevated average log-probability while no-speech probability "
     "stays low"),
    ("--condition-on-previous-text",
     "conditions each window on the previous window's transcript, so one confident-but-wrong "
     "segment poisons every window after it"),
]

NOT_A_FIX_NOTE = ("Neither is a way to make a run 'work'. A run that fails is a run that told you "
                  "something; a run made to finish by either of these produces text nothing "
                  "downstream can distinguish from speech.")


def _dep_present(module: str) -> bool:
    try:
        return importlib.util.find_spec(module) is not None
    except (ImportError, ValueError):
        return False


def _hub_dirs() -> list[str]:
    """Where a downloaded checkpoint would be cached. Read-only; nothing is created."""
    out = []
    explicit = os.environ.get("HUGGINGFACE_HUB_CACHE")
    if explicit:
        out.append(explicit)
    hf_home = os.environ.get("HF_HOME")
    if hf_home:
        out.append(os.path.join(hf_home, "hub"))
    xdg = os.environ.get("XDG_CACHE_HOME")
    if xdg:
        out.append(os.path.join(xdg, "huggingface", "hub"))
    out.append(os.path.join(os.path.expanduser("~"), ".cache", "huggingface", "hub"))
    return [d for d in out if os.path.isdir(d)]


def checkpoint_cache() -> dict:
    """Which known checkpoints are already on this machine.

    A MEASUREMENT OF THIS MACHINE, not an answer to the checkpoint question. Matched on the
    cache's own `models--<org>--<repo>` directory names, so no model library is imported and
    nothing is downloaded to find out.
    """
    dirs = _hub_dirs()
    cached: dict[str, str | None] = {}
    if not dirs:
        return {"known": False, "dirs": [], "cached": {},
                "why": "no HuggingFace cache directory exists yet on this machine"}
    repos: list[tuple[str, str]] = []
    for d in dirs:
        try:
            entries = os.listdir(d)
        except OSError:
            continue
        for name in entries:
            if not name.startswith("models--"):
                continue
            repo = name[len("models--"):].replace("--", "/")
            snaps = os.path.join(d, name, "snapshots")
            if os.path.isdir(snaps) and os.listdir(snaps):
                repos.append((repo, os.path.join(d, name)))
    for ck in engine.CHECKPOINTS:
        hit = next((r for r, _ in repos
                    if "whisper" in r.lower() and r.lower().endswith(ck.lower())), None)
        cached[ck] = hit
    return {"known": True, "dirs": dirs, "cached": cached, "why": None}


def checklist(*, audio: str | None = None, source_run: str | None = None,
              out_dir: str | None = None, checkpoint: str | None = None,
              language: str | None = None) -> dict:
    """Measure everything a run needs. Changes nothing, creates nothing, loads no model."""
    supplied = {
        "--audio": bool(audio) and os.path.isfile(audio),
        "--source-run": bool(source_run),
        "checkpoint": False,        # an ASK is never satisfied by this module
        "language": False,          # an ASK is never satisfied by this module
        "faster-whisper": _dep_present("faster_whisper"),
        "--out-dir": bool(out_dir),
    }
    rows = []
    for row in INPUTS:
        r = {**row, "present": supplied.get(row["key"], False)}
        if row["key"] == "--audio" and audio and not os.path.isfile(audio):
            r["detail"] = f"named, but no file at {audio}"
        if row["key"] == "checkpoint" and checkpoint:
            r["detail"] = f"the operator named `{checkpoint}` on this command line"
        if row["key"] == "language" and language:
            r["detail"] = f"the operator named `{language}` on this command line"
        if row["key"] == "--out-dir":
            r["detail"] = (f"set to {out_dir}" if out_dir else
                           "unset — defaults to " + os.path.join(
                               os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                               "_transcripts"))
        if row["key"] == "--audio" and supplied["--audio"]:
            r["detail"] = f"{os.path.getsize(audio):,} bytes — {audio}"
        if row["key"] == "--source-run" and source_run:
            r["detail"] = source_run
        rows.append(r)

    blocking_absent = [r["key"] for r in rows
                       if r["blocking"] and not r["present"] and not r.get("ask")]
    return {
        "stage": STAGE,
        "inputs": rows,
        "checkpoints": checkpoint_cache(),
        "blocking_absent": blocking_absent,
        "can_run": not blocking_absent,
    }


def report(chk: dict) -> list[str]:
    """The whole thing in one pass. Blocking first; nothing held back for a later round."""
    ok, no, bad, ask = "  OK  ", "  --  ", "  !!  ", "  ??  "
    out: list[str] = [f"RUN PREFLIGHT — {chk['stage']}",
                      "measures and reports. Nothing is transcribed, no model is loaded, "
                      "no file is written.", ""]

    out.append("WHAT THIS STAGE RECEIVES, AND FROM WHERE")
    for line in RECEIVES:
        out.append(f"  · {line}")
    out.append("")
    out.append("WHAT THIS STAGE PRODUCES, AND WHO READS IT NEXT")
    for line in PRODUCES:
        out.append(f"  · {line}")
    out.append("")

    out.append("REQUIRED INPUTS  (every one of them, present or absent)")
    for r in chk["inputs"]:
        if r.get("ask"):
            mark, tag = ask, "ASKED"
        elif r["present"]:
            mark, tag = ok, ("BLOCKING" if r["blocking"] else "optional")
        else:
            mark, tag = (bad if r["blocking"] else no), ("BLOCKING" if r["blocking"] else "optional")
        out.append(f"{mark}{r['name']:<26} {tag:<9} {r['what']}")
        # EVERY row says what depends on it, present or not — otherwise a reader cannot see
        # why the things they already have matter, or which absent one to chase first.
        out.append(f"        needed for: {r['needed_for']}")
        if r.get("detail"):
            out.append(f"        {r['detail']}")
        if not r["present"]:
            # WHERE IT COMES FROM — dead weight once you have it, so only here.
            out.append(f"        supply it:  {r['where']}")

    ck = chk["checkpoints"]
    out.append("")
    out.append("CHECKPOINTS ON THIS MACHINE  (a measurement, NOT an answer to the question above)")
    if not ck["known"]:
        out.append(f"        {ck['why']} — the first use of ANY checkpoint will download it, "
                   f"which is slow and needs network.")
    else:
        for name, note in engine.CHECKPOINTS.items():
            hit = ck["cached"].get(name)
            out.append(f"{ok if hit else no}{name:<18} "
                       + ("already cached — the run downloads nothing" if hit else
                          "NOT cached — first use downloads it once. Slow, and needs network")
                       + f"\n        {note}")

    out.append("")
    out.append("TWO FLAGS THAT ARE DEFAULTS-OFF FOR A REASON")
    for flag, why in NOT_A_FIX:
        out.append(f"        {flag} — {why}")
    out.append(f"        {NOT_A_FIX_NOTE}")

    out.append("")
    out.append("HOW TO SUPPLY WHAT IS MISSING")
    out.append("  Every value above arrives one of two ways, and both are the operator's:")
    out.append("    · give the value in chat — a path, a run id, an ISO language code — and the")
    out.append("      invoking agent puts it on the flag named beside it;")
    out.append("    · or name a FILE that holds it (the capture's .wav, the capture result that")
    out.append("      carries the run id) and let the agent read the value out of it.")
    out.append("  Nothing here is read from an environment variable and no credential is needed:")
    out.append("  the recognizer runs in this process on a public checkpoint.")

    out.append("")
    if chk["blocking_absent"]:
        out.append("NOT READY — blocking and absent: " + ", ".join(chk["blocking_absent"]))
        out.append("The two ASKED rows above are still unanswered and this module will not answer")
        out.append("them; they are put to the operator when the run is made.")
    else:
        out.append("READY TO ASK — every blocking input this module can measure is in hand. What")
        out.append("remains are the two questions above, which are ASKED, and which are asked of the")
        out.append("operator at the moment the run is made rather than settled here.")
    return out
