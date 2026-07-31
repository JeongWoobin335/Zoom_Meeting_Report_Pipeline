"""ONE pass that says everything the WHOLE pipeline needs before it can run.

    python -m core.setup                          # the whole checklist, nothing changed
    python -m core.setup --from-file creds.env    # what that file would supply
    python -m core.setup --from-file creds.env --apply    # actually store them

WHY THIS EXISTS. The operator who built this pipeline has every value already stored, so they
never walk the path a recipient walks. A fresh recipient ran the documented command and got:

    missing required credentials: ZOOM_ACCOUNT_ID, ZOOM_CLIENT_ID, ZOOM_CLIENT_SECRET

— a list of variable NAMES. Not what they are, not where to obtain them, not how to store them on
this machine, not which stage breaks without each one, not which are optional. That output is usable
only by someone who already knows the answer.

ONE PASS, NOT ONE PER STAGE. The obvious shape is a round per stage — run, fill, run again. It is
the wrong shape: a person filling in credentials should see the WHOLE list once and work it down,
not discover a new requirement each time they get further. Everything below is knowable now.

WHAT THIS MODULE DOES NOT DO — the boundary matters.

This composite governs CREDENTIALS. It does not own `bot_join_and_capture`'s audio library,
`transcribe_captured_audio`'s recognizer or `format_and_render_report`'s browser, and reporting on them is not owning them: **every stage still checks its own
prerequisites at run time, and none of them delegates that check here.** A green line here is a
convenience, never a permission — it says *this machine looked ready a moment ago*, and the stage
that actually needs the thing is the one entitled to refuse.

NO SECRET VALUE IS EVER PRINTED, logged, or written to a record. Presence is reported; the value is
not read for reporting and is not echoed back when it is stored.
"""
from __future__ import annotations

import argparse
import importlib.util
import os
import subprocess
import sys
import textwrap

from . import secrets

_WIDTH = 96


def _wrap(prefix: str, text: str, hang: str | None = None) -> list[str]:
    """One labelled entry, wrapped to a readable width with a hanging indent."""
    body = " " * len(prefix) if hang is None else hang
    return textwrap.wrap(str(text), width=_WIDTH, initial_indent=prefix,
                         subsequent_indent=body, break_long_words=False,
                         break_on_hyphens=False) or [prefix.rstrip()]


# ---------------------------------------------------------------------------
# Orientation. Two or three lines each — where the reader is in the pipeline, not a
# data dictionary. Printed EVERY run, before the checklist: an operator who cannot see
# which stage this is cannot judge what any line below it means.
# ---------------------------------------------------------------------------
RECEIVES = [
    "from the operator, in chat or as a KEY=VALUE file: the credential VALUES themselves — the "
    "Zoom OAuth group, the Meeting SDK key/secret, the mail transport, the optional bot tokens.",
    "from the Zoom developer account: the apps those values come from, and the plan/entitlement "
    "facts the operability envelope is confirmed against. Nothing upstream of this stage exists — "
    "this is the pipeline's first stage.",
]

PRODUCES = [
    "ONE governed credential custody boundary — every value drawn and released at call time, none "
    "embedded, none printed — plus the stood-up Zoom app / MCP access surface built against it.",
    "read next by meeting_open_and_invite (which draws the Zoom OAuth group and the mail "
    "transport) and by bot_join_and_capture (which draws the Meeting SDK key/secret); every later "
    "stage draws from the same hub. No stage is handed a secret; each reads one at call time.",
]

# ---------------------------------------------------------------------------
# WHAT EACH CREDENTIAL IS. The name alone is not usable by someone who does not
# already know the answer, which is the whole reason this module exists.
# ---------------------------------------------------------------------------
CREDENTIALS: list[dict] = [
    {
        "group": "zoom_oauth",
        "names": ["ZOOM_ACCOUNT_ID", "ZOOM_CLIENT_ID", "ZOOM_CLIENT_SECRET"],
        "what": "the Server-to-Server OAuth app this system authenticates as",
        "where": ("marketplace.zoom.us → Develop → Build App → Server-to-Server OAuth → "
                  "the Credentials tab carries all three"),
        "blocking": True,
        "needed_by": "everything — no meeting can be created or read without it",
    },
    {
        "group": "smtp",
        "names": ["SMTP_HOST", "SMTP_USER", "SMTP_PASSWORD", "SMTP_FROM"],
        "what": "the mail transport this system composes and sends through",
        "where": ("your mail provider. For Gmail: an APP PASSWORD, not the account password — "
                  "myaccount.google.com → Security → 2-Step Verification → App passwords. "
                  "Host smtp.gmail.com, port 587."),
        "blocking": False,
        "needed_by": ("the invitation `meeting_open_and_invite` (통합 스킬 2a) and the report "
                      "delivery `approve_and_deliver_report` (통합 스킬 7+8). "
                      "Without it a meeting can still be created, but nobody is invited and "
                      "nothing is sent"),
    },
    {
        "group": "zoom_meeting_sdk",
        "names": ["ZOOM_MEETING_SDK_KEY", "ZOOM_MEETING_SDK_SECRET"],
        "what": "the Meeting SDK app the recording bot signs its join with",
        "where": ("marketplace.zoom.us → Develop → Build App → **Meeting SDK** — a DIFFERENT app "
                  "from the OAuth one above. Its own Credentials tab."),
        "blocking": False,
        "needed_by": ("the bot join and capture `bot_join_and_capture` (통합 스킬 2b). Without it "
                      "there is no recording, "
                      "so there is no transcript and no report"),
    },
    {
        "group": "telegram",
        "names": ["TELEGRAM_BOT_TOKEN"],
        "what": "an optional extra delivery channel",
        "where": "Telegram → @BotFather → /newbot",
        "blocking": False,
        "needed_by": "nothing. Its absence is recorded as a named gap and blocks no run",
    },
    {
        "group": "discord",
        "names": ["DISCORD_BOT_TOKEN"],
        "what": "an optional extra delivery channel",
        "where": "discord.com/developers → New Application → Bot → Reset Token",
        "blocking": False,
        "needed_by": "nothing. Its absence is recorded as a named gap and blocks no run",
    },
]

# ---------------------------------------------------------------------------
# RUNTIME DEPENDENCIES. Reported, NOT owned — see the module docstring.
# ---------------------------------------------------------------------------
DEPENDENCIES: list[dict] = [
    {"import": "playwright", "install": "pip install playwright && playwright install chromium",
     "needed_by": "`bot_join_and_capture` (통합 스킬 2b) and `format_and_render_report` (통합 스킬 6)",
     "note": "the browser download is separate from the pip install and is easy to forget"},
    {"import": "pyaudiowpatch", "install": "pip install pyaudiowpatch",
     "needed_by": "`bot_join_and_capture` (통합 스킬 2b) — Windows loopback AND microphone",
     "note": "Windows only. Without it the meeting cannot be recorded"},
    {"import": "faster_whisper", "install": "pip install faster-whisper",
     "needed_by": "`transcribe_captured_audio` (통합 스킬 3)",
     "note": ("the default checkpoint downloads on first use and is cached; that first run is "
              "slow and needs network")},
]

# ---------------------------------------------------------------------------
# WHERE OUTPUT LANDS. Not a decision anyone has to make — the defaults are correct.
# This is here so a reader knows where to LOOK for a record, nothing more.
# ---------------------------------------------------------------------------
OUTPUT_DIRS: list[dict] = [
    {"name": "MEETING_RUN_DIR",
     "holds": "the invitee addresses — `meeting_open_and_invite` (통합 스킬 2a)"},
    {"name": "MEETING_CAPTURE_DIR",
     "holds": "the recorded audio and its result — `bot_join_and_capture` (통합 스킬 2b)"},
    {"name": "REPORT_RENDER_DIR",
     "holds": "the PDF, the HTML and the render record — `format_and_render_report` (통합 스킬 6)"},
    {"name": "DELIVERY_RUN_DIR",
     "holds": "approval records, the send-key store, the trail — `approve_and_deliver_report`"},
]

OUTPUT_DIR_NOTE = (
    "Each defaults to a folder inside the installed skill that writes it — that is where those "
    "records live and where to look for them. Set the matching environment variable if you want "
    "them somewhere else."
)

# Things a person might hunt for here and should not: they are asked at run time, per run.
RUN_TIME_INPUTS = [
    "the meeting topic, its start time, and the invitee list — asked by `meeting_open_and_invite`",
    "the bot's display name in the participant list — asked by `bot_join_and_capture`, "
    "never defaulted silently",
    "the transcription checkpoint and language — asked by `transcribe_captured_audio`",
    "the consent and redaction decisions — asked by `compose_report_content` when needed",
    "the approve / reject decision — taken from an identified human by `approve_and_deliver_report`",
]


def _dep_present(module: str) -> bool:
    try:
        return importlib.util.find_spec(module) is not None
    except (ImportError, ValueError):
        return False


def checklist() -> dict:
    """Measure everything, change nothing. Presence only — no value is read."""
    creds = []
    for row in CREDENTIALS:
        absent = [n for n in row["names"] if not secrets.present(n)]
        creds.append({**row, "absent": absent, "ready": not absent})
    deps = [{**d, "ready": _dep_present(d["import"])} for d in DEPENDENCIES]
    dirs = [{**d, "set_to": os.environ.get(d["name"])} for d in OUTPUT_DIRS]

    blocking_absent = [n for c in creds if c["blocking"] for n in c["absent"]]
    return {
        "credentials": creds,
        "dependencies": deps,
        "output_dirs": dirs,
        "blocking_absent": blocking_absent,
        "can_start": not blocking_absent,
        "fully_ready": (not blocking_absent
                        and all(c["ready"] for c in creds if c["group"] != "telegram"
                                and c["group"] != "discord")
                        and all(d["ready"] for d in deps)),
    }


def _setx_hint(name: str) -> str:
    return f'setx {name} "…"'


def report(chk: dict) -> list[str]:
    """The whole checklist, blocking first. One pass — nothing is held back for a later round."""
    out: list[str] = []
    ok, no = "  OK  ", "  --  "

    out.append("SETUP — credential_access_foundation. Reports only: nothing is changed unless")
    out.append("--from-file … --apply is given, and no secret value is ever read for reporting.")
    out.append("")
    out.append("WHAT THIS STAGE RECEIVES, AND FROM WHERE")
    for line in RECEIVES:
        out += _wrap("  · ", line, "    ")
    out.append("")
    out.append("WHAT THIS STAGE PRODUCES, AND WHO READS IT NEXT")
    for line in PRODUCES:
        out += _wrap("  · ", line, "    ")
    out.append("")

    out.append("CREDENTIALS")
    for c in chk["credentials"]:
        mark = ok if c["ready"] else ("  !!  " if c["blocking"] else no)
        tag = "BLOCKING" if c["blocking"] else "optional"
        out.append(f"{mark}{c['group']:<18} {tag:<9} {c['what']}")
        # EVERY row says what it is, whether it blocks, and what depends on it — present or
        # not. Someone reading this is deciding what to obtain and in what order, and a row
        # that only speaks up when it is missing leaves them unable to see why the ones they
        # already have matter, or which of the absent ones to chase first.
        out.append(f"        needed for: {c['needed_by']}")
        if not c["ready"]:
            # WHERE to obtain it is the one thing that is dead weight once you have it.
            out.append(f"        missing:    {', '.join(c['absent'])}")
            out.append(f"        obtain at:  {c['where']}")

    out.append("")
    out.append("RUNTIME DEPENDENCIES  (each stage still checks its own at run time)")
    for d in chk["dependencies"]:
        out.append(f"{ok if d['ready'] else no}{d['import']:<18} {d['needed_by']}")
        out.append(f"        {d['note']}")
        if not d["ready"]:
            out.append(f"        install: {d['install']}")

    out.append("")
    out.append("WHERE OUTPUT LANDS")
    for d in chk["output_dirs"]:
        out.append(f"{ok if d['set_to'] else no}{d['name']:<22} {d['holds']}")
    out += _wrap("        ", OUTPUT_DIR_NOTE)

    out.append("")
    out.append("NOT SET UP HERE — asked when you run, every time:")
    for r in RUN_TIME_INPUTS:
        out.append(f"        · {r}")

    out.append("")
    if chk["blocking_absent"]:
        out.append("NOT READY — the blocking group above is what stops everything. Two ways to fill it:")
        out.append("  1. store each value on this machine:")
        for n in chk["blocking_absent"]:
            out.append(f"       {_setx_hint(n)}")
        out.append("     then open a NEW terminal — setx does not reach a process already running.")
        out.append("  2. put them in one file, KEY=VALUE per line, and point this command at it:")
        out.append("       python -m core.setup --from-file creds.env --apply")
    elif not chk["fully_ready"]:
        out.append("READY TO START — the blocking group is present. What is still absent above")
        out.append("limits which stages can run; it does not stop the foundation.")
    else:
        out.append("READY — every credential this pipeline uses is present and every dependency")
        out.append("imports. Whether Zoom accepts the credentials is a different question: run the")
        out.append("documented command `python -m core.zoom_mcp_connect` to actually verify access.")
    return out


def from_file(path: str, *, apply: bool = False) -> dict:
    """Read KEY=VALUE lines and, with `apply`, store them. VALUES ARE NEVER PRINTED.

    Default is a dry run: it says which governed names the file supplies and which it does not,
    and stores nothing. `--apply` is the separate, explicit act — storing a credential on someone's
    machine is a change to their machine, and it is not made as a side effect of being shown a list.
    """
    if not os.path.isfile(path):
        raise SystemExit(f"STOP — no file at {path}")

    governed = {n for row in CREDENTIALS for n in row["names"]} | {"SMTP_PORT"}
    supplied, unknown, blank = [], [], []
    values: dict[str, str] = {}

    with open(path, encoding="utf-8-sig") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                continue
            key, _, val = line.partition("=")
            key, val = key.strip(), val.strip().strip('"').strip("'")
            if key not in governed:
                unknown.append(key)
                continue
            if not val:
                blank.append(key)
                continue
            values[key] = val
            supplied.append(key)

    applied, failed = [], []
    if apply:
        for name, val in values.items():
            try:
                subprocess.run(["setx", name, val], check=True,
                               capture_output=True, text=True)
                os.environ[name] = val          # so THIS process sees it immediately
                applied.append(name)
            except Exception as e:              # noqa: BLE001 — the name matters, not the value
                failed.append(f"{name}: {type(e).__name__}")

    return {
        "file": os.path.abspath(path),
        "supplied": sorted(supplied),
        "blank": sorted(blank),
        "unknown_keys_ignored": sorted(set(unknown)),
        "applied": sorted(applied),
        "failed": failed,
        "applied_note": (
            "stored for your user account and set in this process too. A terminal that was already "
            "open will not see them until it is restarted." if applied else
            "NOTHING WAS STORED — this was a dry run. Add --apply to store them."
        ),
        "values_never_printed": True,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="core.setup")
    ap.add_argument("--from-file", dest="from_file", default=None,
                    help="a KEY=VALUE file supplying credentials")
    ap.add_argument("--apply", action="store_true",
                    help="with --from-file: actually store the values (default is a dry run)")
    args = ap.parse_args(argv)

    if args.from_file:
        res = from_file(args.from_file, apply=args.apply)
        print(f"file: {res['file']}")
        print(f"  supplies: {', '.join(res['supplied']) or '(nothing this pipeline governs)'}")
        if res["blank"]:
            print(f"  present but EMPTY: {', '.join(res['blank'])}")
        if res["unknown_keys_ignored"]:
            print(f"  ignored (not governed here): {', '.join(res['unknown_keys_ignored'])}")
        if res["applied"]:
            print(f"  stored: {', '.join(res['applied'])}")
        if res["failed"]:
            print(f"  FAILED: {', '.join(res['failed'])}")
        print(f"  {res['applied_note']}")
        print()

    chk = checklist()
    print("\n".join(report(chk)))
    return 0 if chk["can_start"] else 2


if __name__ == "__main__":
    sys.exit(main())
