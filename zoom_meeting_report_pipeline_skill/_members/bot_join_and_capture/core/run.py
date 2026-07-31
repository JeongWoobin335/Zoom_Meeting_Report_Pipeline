"""Orchestrate bot_join_and_capture (통합 스킬 2b) with a RUNTIME PREFLIGHT-STOP.

This composite JOINS an existing meeting and captures it. It creates nothing and schedules
nothing — the meeting was opened, and its people invited, earlier (possibly days earlier)
by the sibling composite meeting_open_and_invite (통합 스킬 2a). This is entered by RESUME
against that run.

  python -m core.run --join "<url-or-number>" --passcode <pc> --name "<bot name>"

Flow: preflight on the Meeting SDK credential -> if missing, STOP and join nothing ->
write the browser join page -> declare the capture plan.

`core.run` only WRITES the join page; keeping the bot in and recording is then manual.
For the real deliverable — join, record BOTH audio sides (output loopback + microphone)
into one meeting_audio.wav, detect meeting end — use the background session runner:

  python -m core.session --join "<url>" --passcode <pc> --name "<bot name>"
  python -m core.session --check     # which loopback and which mic will be mixed

Standard library only; secrets are read from the environment at run time.
"""
from __future__ import annotations

import argparse
import json
import os

from . import bot_join, capture, creds


def _preflight_or_stop() -> bool:
    missing = creds.missing_for(["zoom_meeting_sdk"])
    if missing:
        print("STOP — missing required credentials:")
        for name in missing:
            print(f"  - {name}")
        print(
            "\nInject them at runtime (environment / secret manager), then re-run.\n"
            "  ZOOM_MEETING_SDK_KEY / ZOOM_MEETING_SDK_SECRET -> bot join (Meeting SDK app)\n"
            "\nNote: a Server-to-Server OAuth / REST token does NOT authenticate a join.\n"
            "Nothing was joined."
        )
        return False
    return True


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="core.run")
    ap.add_argument("--join", metavar="URL_OR_NUMBER", required=True,
                    help="the EXISTING meeting to join (nothing is created)")
    ap.add_argument("--passcode", default="", help="meeting passcode")
    ap.add_argument("--name", default=None,
                    help="bot display name shown in the participant list "
                         "(else $BOT_DISPLAY_NAME, else 'report_bot'). Ask the user what they want.")
    args = ap.parse_args(argv)

    if not _preflight_or_stop():
        return 2

    number = bot_join.meeting_number_from(args.join)
    if not number:
        print("STOP — could not parse a meeting number from:", args.join)
        return 2
    if not args.passcode:
        print("note: no --passcode given; if the meeting requires a passcode, the join will fail.")

    # Bot display name = the user's choice: --name wins, then $BOT_DISPLAY_NAME, then default.
    bot_name = args.name or os.environ.get("BOT_DISPLAY_NAME") or "report_bot"
    print(f"joining existing meeting {number} as '{bot_name}' (nothing created)")

    cfg = bot_join.build_join_config(number, args.passcode, display_name=bot_name)
    here = os.path.dirname(os.path.abspath(__file__))
    skill_dir = os.path.normpath(os.path.join(here, ".."))
    page = bot_join.write_join_page(cfg, os.path.join(skill_dir, f"bot_join_page_{number}.html"))

    print("\nbot join page written:", page)
    print("To put the bot in the meeting, serve the page over http and open it in a browser:")
    print('  cd "<this skill folder>"  &&  python -m http.server 8080')
    print(f"  then open  http://localhost:8080/bot_join_page_{number}.html")
    print("(the Meeting SDK app must allow the serving domain, e.g. localhost)")

    capture_root = os.environ.get("MEETING_CAPTURE_DIR") or os.path.join(skill_dir, "_sessions")
    plan = capture.capture_plan(os.path.join(capture_root, number))
    print("\ncapture plan:")
    print(json.dumps(plan, ensure_ascii=False, indent=2))

    print("\nFor the real capture deliverable (join + record BOTH audio sides + meeting-end "
          "detection), run:")
    print(f'  python -m core.session --join "{args.join}" --passcode {args.passcode} --name "{bot_name}"')
    print("  (check which loopback + which microphone will be mixed:  python -m core.session --check)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
