"""Orchestrate meeting_open_and_invite (통합 스킬 2a) with a RUNTIME PREFLIGHT-STOP.

Two ways in:
  * CREATE a meeting:        python -m core.run --topic "설계 리뷰" --invite a@x.com,b@y.com
  * USE an existing meeting: python -m core.run --meeting <url-or-number> --invite ...

Flow (both): preflight -> if a required credential is missing, STOP and create nothing ->
obtain the meeting reference AS SCHEDULING LEFT IT -> open the run and write its durable
record BEFORE the first external act -> settle and reach the invitee set, exactly once,
in-window -> print the hand-forward the sibling composite bot_join_and_capture (통합 스킬 2b)
resumes from.

Nothing is deferred to a rebuild: the same deployed skill reports what is not yet ready.
Secrets are read from the environment at run time and never embedded.

This composite ENDS before any collection. It does not join the meeting and does not
record anything — that is 통합 스킬 2b, invoked at meeting time against the run opened here.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys

from . import creds, endpoints, invite, runstate, scheduling


def meeting_number_from(url_or_number: str) -> str:
    """Accept a full join URL or a bare meeting number."""
    s = (url_or_number or "").strip()
    if s.isdigit():
        return s
    m = re.search(r"/j/(\d+)", s) or re.search(r"(\d{9,12})", s)
    return m.group(1) if m else ""


def _parse_invitees(spec: str | None, path: str | None) -> list[dict]:
    """`a@x.com,이름:b@y.com` or a file with one `email` / `name:email` per line."""
    raw: list[str] = []
    if spec:
        raw += [p for p in spec.split(",")]
    if path:
        with open(path, encoding="utf-8") as f:
            raw += [line for line in f if line.strip() and not line.lstrip().startswith("#")]
    out: list[dict] = []
    for item in raw:
        item = item.strip()
        if not item:
            continue
        if ":" in item and "@" in item.split(":", 1)[1]:
            name, email = item.split(":", 1)
            out.append({"name": name.strip(), "email": email.strip()})
        else:
            out.append({"name": "", "email": item})
    return out


def _preflight_or_stop(groups: list[str]) -> bool:
    missing = creds.missing_for(groups)
    if missing:
        print("STOP — missing required credentials:")
        for name in missing:
            print(f"  - {name}")
        print(
            "\nInject them at runtime (environment / secret manager), then re-run.\n"
            "  ZOOM_ACCOUNT_ID / ZOOM_CLIENT_ID / ZOOM_CLIENT_SECRET\n"
            "    -> scheduling (needs meeting:write) AND the invitation send\n"
            "       (needs meeting:write:registrant + meeting:read:list_registrants)\n"
            "\nNothing was created and nothing was sent."
        )
        return False
    return True


def _report_smtp_readiness() -> None:
    """The mail transport is OPTIONAL and mechanism-dependent, so its absence is reported,
    never blocking. The group is governed by the custody hub at 통합 스킬 1 — it has a second
    consumer at 통합 스킬 8, which is why neither consumer owns it."""
    lacking = creds.missing_for(["smtp"])
    if lacking:
        print("note: the `smtp` reach mechanism is unavailable — not injected: "
              + ", ".join(lacking)
              + f"\n      (SMTP_PORT is optional, default {creds.DEFAULT_SMTP_PORT}.)")
    else:
        print("the `smtp` reach mechanism is available — this system composes and sends\n"
              "the invitation itself; it works on any Zoom plan and needs no Zoom scope.")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="core.run")
    ap.add_argument("--topic", default=None, help="CREATE a new meeting with this topic")
    ap.add_argument("--meeting", metavar="URL_OR_NUMBER", default=None,
                    help="use an EXISTING meeting (nothing is created)")
    ap.add_argument("--invite", default=None,
                    help="comma-separated invitees: a@x.com,이름:b@y.com")
    ap.add_argument("--invite-file", default=None, help="file with one invitee per line")
    ap.add_argument("--mechanism", default=None, choices=list(invite.MECHANISMS),
                    help="preferred reach mechanism (else the first viable one is used)")
    ap.add_argument("--start-time", default=None, help="ISO 8601, e.g. 2026-07-28T10:00:00Z")
    ap.add_argument("--duration", type=int, default=60)
    ap.add_argument("--no-registration", action="store_true",
                    help="create the meeting WITHOUT registration (attendees join straight in). "
                         "IRREVERSIBLE: it removes the registrant reach mechanism for this "
                         "meeting, leaving smtp (this system sends the invitation itself) and, "
                         "below that, the weak meeting_invitees path.")
    ap.add_argument("--resume", metavar="RUN_ID", default=None,
                    help="resume an existing run: re-send only invitees still pending")
    ap.add_argument("--return-path-coverage", default=None, metavar="INTERVAL",
                    help="the interval DELIVERY_FAILURE_RETURN_PATH's reader was demonstrably "
                         "up for, e.g. 'continuous since 2026-07-26T09:00:00Z'. That skill is "
                         "an ENTRY PRECONDITION of this composite, not a member — supply this "
                         "from outside. Omitted, every claim records its silence as UNQUALIFIED.")
    args = ap.parse_args(argv)

    invitees = _parse_invitees(args.invite, args.invite_file)

    # ---- RESUME: the record is the continuity, not this process ----
    if args.resume:
        rec = runstate.load(args.resume)
        if rec is None:
            print(f"STOP — no durable record for run {args.resume}")
            return 2
        if not _preflight_or_stop(["zoom_oauth"]):
            return 2
        print(f"resuming run {args.resume} (pending: {len(runstate.pending_invitees(args.resume))})")
        result = invite.dispatch(args.resume, invitees or [
            {"name": "", "email": a} for a in runstate.pending_invitees(args.resume)
        ], preferred_mechanism=args.mechanism,
            return_path_coverage=args.return_path_coverage)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result.get("ok") else 1

    if not args.topic and not args.meeting:
        print("STOP — give --topic (create) or --meeting <url-or-number> (existing), or --resume RUN_ID")
        return 2
    if not invitees:
        print("STOP — no invitees given. A run with no named people is a meeting nobody was told about.")
        print("       Use --invite a@x.com,이름:b@y.com or --invite-file <path>.")
        return 2

    # ---- preflight 1: the credential is present (governed by 통합 스킬 1) ----
    if not _preflight_or_stop(["zoom_oauth"]):
        return 2

    # ---- preflight 2: the credential is ALLOWED to do it ----
    # Presence is not permission. The scope NAMES come from the endpoint map and the GRANTS
    # from the custody hub's token response — neither is typed here, so a map correction or
    # a newly granted scope is picked up without touching this file. STOP now rather than
    # failing mid-call.
    action = "create_meeting" if args.topic else "get_meeting"
    try:
        lacking = endpoints.missing_scopes_for(action)
    except Exception as e:
        print(f"STOP — could not resolve scopes for '{action}': {str(e)[:200]}")
        return 2
    if lacking:
        print(f"STOP — the OAuth app lacks the scope(s) the endpoint map states for '{action}':")
        for s in lacking:
            print(f"  - {s}   (or its :admin variant)")
        print("\nGrant them on the Zoom app, then re-run. Nothing was created and nothing was sent.")
        return 2
    src = "통합 스킬 1's endpoint map" if endpoints.from_hub() else "the standalone fallback map"
    print(f"scopes ok for '{action}' (endpoint + scopes resolved from {src})")

    # ---- the meeting reference, AS SCHEDULING LEFT IT ----
    if args.meeting:
        number = meeting_number_from(args.meeting)
        if not number:
            print("STOP — could not parse a meeting number from:", args.meeting)
            return 2
        meeting = invite.retrieve_meeting(number)
        print(f"using existing meeting {number} (nothing created)")
    else:
        created = scheduling.create_meeting(topic=args.topic, start_time=args.start_time,
                                            duration=args.duration,
                                            registration=not args.no_registration)
        print("meeting created:")
        print(json.dumps(created, ensure_ascii=False, indent=2))
        print("\n⚠️  do not share start_url — it carries a host (zak) token.")
        # Read it back as scheduling actually left it — requested ≠ recoverable.
        meeting = invite.retrieve_meeting(created["meeting_number"])

    if meeting.get("registration_enabled"):
        print("\nregistration is ON for this meeting — Zoom will email each invitee their own\n"
              "join URL, and the registrant list can be read back to VERIFY who was reached.")
    else:
        print("\nnote: registration is NOT enabled on this meeting, so the Zoom 'registrant' reach\n"
              "      mechanism is unavailable and CANNOT be enabled from here (and enabling it at\n"
              "      all is a Licensed-plan feature). The next mechanism is 'smtp' — this system\n"
              "      composes and sends the invitation itself, on any plan. Last resort is\n"
              "      meeting_invitees, where nothing acknowledges anything.")
    _report_smtp_readiness()

    # ---- open the run: durable record written BEFORE the first external act ----
    rec = runstate.open_run(meeting)
    run_id = rec["run_id"]
    print(f"\nrun opened: {run_id}")
    print(f"  durable record: {runstate.record_path(run_id)}")

    # ---- settle + reach the invitee set ----
    result = invite.dispatch(run_id, invitees, preferred_mechanism=args.mechanism,
                             return_path_coverage=args.return_path_coverage)
    print("\ninvitation dispatch:")
    print(json.dumps(result, ensure_ascii=False, indent=2))

    # ---- hand forward ----
    print("\nhand-forward to bot_join_and_capture (통합 스킬 2b), at meeting time:")
    print(json.dumps(runstate.summary(run_id), ensure_ascii=False, indent=2))
    print(f"\n  python -m core.run --join \"{meeting.get('join_url','')}\" "
          f"--passcode {meeting.get('passcode','')}   # from the 2b skill folder")
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
