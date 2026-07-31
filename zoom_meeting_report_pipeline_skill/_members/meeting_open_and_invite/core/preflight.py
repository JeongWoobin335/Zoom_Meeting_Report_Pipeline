"""What this stage needs BEFORE it opens a run — measured, never assumed.

    python -m core.preflight
    python -m core.preflight --topic "설계 리뷰" --start-time 2026-07-28T10:00:00Z \
        --invite "이름:a@x.com,b@y.com"
    python -m core.preflight --meeting https://us06web.zoom.us/j/86882727305 --invite a@x.com

WHY THIS EXISTS. The operator who built this pipeline has every value already in place, so
they never walk the path a recipient walks. A fresh recipient invoking this stage got a bare
STOP naming flags — usable only by someone who already knew what the stage wanted. This runs
FIRST, prints the whole picture in one pass, and lets the invoking agent ask for exactly what
is absent instead of improvising.

EVERY REQUIRED ITEM GETS A LINE, PRESENT OR ABSENT, saying what it is and what depends on it.
A row that only speaks up when it is missing leaves a reader unable to see why the things they
already have matter, or which absent one to chase first. Only the ABSENT rows additionally say
where the value comes from — that line is dead weight once you have the value.

WHAT THIS DOES NOT DO — the boundary matters. It REPORTS. It creates no meeting, retrieves
none, sends nothing, joins nothing, writes no run record and stores no credential. It makes no
network call at all: presence is read locally. A green line here is a convenience, never a
permission — `core.run` still runs its own preflight-stop and its own scope gate, and those are
what actually refuse.

TWO THINGS IT DELIBERATELY DOES NOT ANSWER FOR YOU:
  * the invitee list is shown so it can be CONFIRMED WITH THE OPERATOR before dispatch. An
    invitation is this stage's one irreversible act and a wrong address cannot be unsent.
    Showing the list is not confirming it.
  * whether Zoom accepts the credentials, and whether the OAuth app carries the scopes the
    endpoint map names. Presence is not permission; `core.run` asks the map and the token.

NO SECRET VALUE IS EVER PRINTED. Presence only — the value is not read for reporting.
"""
from __future__ import annotations

import argparse
import os
import sys
import textwrap

from . import creds, run, runstate

_WIDTH = 96


def _wrap(prefix: str, text: str, hang: str | None = None) -> list[str]:
    """One labelled entry, wrapped to a readable width with a hanging indent.

    A row a reader cannot scan is a row that does not do its job, and these rows are long
    on purpose — every one of them says what the thing is AND what breaks without it.
    """
    body = " " * len(prefix) if hang is None else hang
    return textwrap.wrap(str(text), width=_WIDTH, initial_indent=prefix,
                         subsequent_indent=body, break_long_words=False,
                         break_on_hyphens=False) or [prefix.rstrip()]

# ---------------------------------------------------------------------------
# Orientation. Two or three lines each — this is where the reader is, not a data
# dictionary. A long flow map printed every run is noise.
# ---------------------------------------------------------------------------
RECEIVES = [
    "the credential-and-access foundation from credential_access_foundation (통합 스킬 1): the "
    "Zoom OAuth group, and the mail transport for the smtp reach. NONE of it is owned here — "
    "this stage draws values through that hub at call time.",
    "from the operator, in chat: the meeting to key this run to, and the named invitee set.",
]

PRODUCES = [
    "ONE opened run: a durable JSON record under MEETING_RUN_DIR holding the meeting reference "
    "as scheduling left it, the per-invitee idempotent keys, and each send's honest outcome.",
    "read next by bot_join_and_capture (통합 스킬 2b) at meeting time — that stage is ENTERED BY "
    "RESUME against this record, possibly days later, and takes the join URL and passcode "
    "from it.",
]


# ---------------------------------------------------------------------------
# The inputs. Presence is measured with the SAME parsing `core.run` uses, so a row
# that reads present here is one that will parse there.
# ---------------------------------------------------------------------------

def checklist(args: argparse.Namespace) -> dict:
    invitees = run._parse_invitees(args.invite, args.invite_file)
    paths = [bool(args.topic), bool(args.meeting), bool(args.resume)]
    meeting_ready = sum(paths) == 1

    if args.resume:
        chosen = "resume — re-send only the invitees still pending on an already-open run"
    elif args.topic:
        chosen = f"CREATE a meeting titled {args.topic!r}"
        if args.start_time:
            chosen += f", starting {args.start_time} for {args.duration} min"
    elif args.meeting:
        number = run.meeting_number_from(args.meeting)
        chosen = (f"USE the existing meeting {number} (nothing is created)" if number
                  else f"USE an existing meeting — but no meeting number parses out of "
                       f"{args.meeting!r}, so this path is NOT usable as given")
        meeting_ready = bool(number)
    else:
        chosen = None

    rows: list[dict] = [
        {
            "name": "the meeting",
            "blocking": True,
            "what": ("the meeting this run is keyed to. THREE mutually exclusive ways in: "
                     "--topic (create one; --start-time is ISO 8601 like "
                     "2026-07-28T10:00:00Z, --duration is minutes, default 60) · "
                     "--meeting <join URL or meeting number> (use one somebody else "
                     "scheduled; nothing is created) · --resume <run id> (a run already open)"),
            "needed_by": ("everything. The run id is minted FROM the meeting number, and with "
                          "no meeting there is nothing to invite anyone to"),
            "present": meeting_ready,
            "state": chosen,
            "supply": ("the operator names it in chat, and it is carried on the command line: "
                       "--topic \"설계 리뷰\" --start-time 2026-07-28T10:00:00Z  OR  "
                       "--meeting \"https://us06web.zoom.us/j/86882727305?pwd=…\"  OR  "
                       "--resume run_86882727305_20260728_090000"),
            "conflict": (sum(paths) > 1),
        },
        {
            "name": "the invitee list",
            "blocking": True,
            "what": ("the named people this run is FOR — `이름:메일` or a bare address, comma "
                     "separated, or one per line in a file. THE ONE IRREVERSIBLE INPUT: a "
                     "wrong address cannot be unsent"),
            "needed_by": ("the send, which is this stage's only irreversible external act. "
                          "core.run REFUSES an empty list rather than opening a run nobody was "
                          "told about. CONFIRM THIS LIST WITH THE OPERATOR BEFORE DISPATCH — "
                          "printing it here is not confirming it"),
            "present": bool(invitees),
            "state": (f"{len(invitees)} address(es) parsed" if invitees else None),
            "supply": ("the operator gives the addresses in chat -> "
                       "--invite \"이름:a@x.com,b@y.com\"; or names a file that holds them, one "
                       "`email` or `name:email` per line, `#` comments allowed -> "
                       "--invite-file <path>"),
        },
        {
            "name": "start time + duration",
            "blocking": False,
            "what": "--start-time (ISO 8601, e.g. 2026-07-28T10:00:00Z) and --duration (minutes)",
            "needed_by": ("the invitation WINDOW, which closes at the meeting's END "
                          "(start + duration), not its start. Without a start time the meeting "
                          "has no scheduled start and the window is treated as open and never "
                          "asserted closed — the send is not blocked, but nothing can say when "
                          "it should have been. Only meaningful on the --topic create path"),
            "present": bool(args.start_time),
            "state": (f"{args.start_time} for {args.duration} min" if args.start_time else None),
            "supply": "--start-time 2026-07-28T10:00:00Z --duration 60",
        },
    ]

    creds_rows = [
        {
            "name": "zoom_oauth",
            "blocking": True,
            "names": creds.REQUIRED["zoom_oauth"],
            "what": ("the Server-to-Server OAuth app this stage authenticates as. Drawn from "
                     "credential_access_foundation (통합 스킬 1)'s custody hub — declared "
                     "there, not owned here"),
            "needed_by": ("creating or retrieving the meeting, and the two Zoom reach "
                          "mechanisms (registrant, zoom_invitees). Nothing in this stage runs "
                          "without it"),
        },
        {
            "name": "smtp",
            "blocking": False,
            "names": creds.OPTIONAL["smtp"],
            "what": ("the mail transport this stage composes and sends the invitation "
                     "through. Also drawn from credential_access_foundation (통합 스킬 1) — it "
                     "lives there because approve_and_deliver_report (통합 스킬 7+8)'s delivery "
                     "adapter is its second consumer"),
            "needed_by": ("the `smtp` reach mechanism — the one that works on ANY Zoom plan "
                          "and needs no Zoom scope. Absent, that mechanism is simply "
                          "unavailable and the run falls back to registrant (needs "
                          "registration enabled at creation) or the weak zoom_invitees path. "
                          "SMTP_PORT is not a credential and defaults to "
                          f"{creds.DEFAULT_SMTP_PORT}"),
        },
    ]
    for row in creds_rows:
        row["absent"] = [n for n in row["names"] if not creds.present(n)]
        row["present"] = not row["absent"]
        row["supply"] = (
            "the operator can give each value in chat, or name a KEY=VALUE file that holds "
            "them. Either way they are STORED BY credential_access_foundation (통합 스킬 1), "
            "never typed into this stage: in that skill's folder run  python -m core.setup "
            "--from-file <file> --apply  (or set each name with  setx NAME \"…\"  and open a "
            "new terminal). This stage reads them from the environment at call time and never "
            "writes one."
        )

    run_dir = os.environ.get("MEETING_RUN_DIR")
    dirs = [{
        "name": "MEETING_RUN_DIR",
        "blocking": False,
        "what": "where the durable run record lands",
        "needed_by": ("the resume path, and bot_join_and_capture (통합 스킬 2b) — which reads "
                      "this record to find the meeting it should join. It defaults to a "
                      "folder inside this installed skill, which is where to look for run "
                      "records; set the variable if you want them somewhere else"),
        "present": bool(run_dir),
        "state": f"set to {run_dir}" if run_dir else None,
        "effective": runstate._root(),
        "supply": "setx MEETING_RUN_DIR \"D:\\meeting_runs\"  (then open a NEW terminal)",
    }]

    blocking_absent = [r["name"] for r in rows + creds_rows if r["blocking"] and not r["present"]]
    return {
        "inputs": rows,
        "credentials": creds_rows,
        "dirs": dirs,
        "invitees": invitees,
        "credential_source": ("credential_access_foundation (통합 스킬 1)'s custody hub"
                              if creds.REUSED_FROM_FOUNDATION else
                              "this skill's standalone fallback — credential_access_foundation "
                              "(통합 스킬 1) is NOT installed alongside it"),
        "blocking_absent": blocking_absent,
        "can_run": not blocking_absent,
    }


def report(chk: dict) -> list[str]:
    out: list[str] = []
    ok, no, bad = "  OK  ", "  --  ", "  !!  "

    out.append("PREFLIGHT — meeting_open_and_invite (통합 스킬 2a). Reports only: nothing is")
    out.append("created, nothing is sent, no credential is written.")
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
        mark = ok if r["present"] else (bad if r["blocking"] else no)
        tag = "BLOCKING" if r["blocking"] else "optional"
        out += _wrap(f"{mark}{r['name']:<22} {tag:<9} ", r["what"])
        out += _wrap("        needed for: ", r["needed_by"])
        if r.get("conflict"):
            out += _wrap("        CONFLICT:   ",
                         "--topic, --meeting and --resume are mutually exclusive; give "
                         "exactly one")
        if r["present"]:
            if r.get("state"):
                out += _wrap("        given:      ", r["state"])
        else:
            out += _wrap("        supply by:  ", r["supply"])

    if chk["invitees"]:
        out.append("")
        out.append("        the addresses that would be reached — CONFIRM THESE WITH THE "
                   "OPERATOR before")
        out.append("        dispatch; an invitation is irreversible and reaches real people:")
        for i in chk["invitees"]:
            label = f"{i['name']} <{i['email']}>" if i["name"] else i["email"]
            out.append(f"          · {label}")

    out.append("")
    out.append("WHAT A SEND WILL ESTABLISH")
    out += _wrap("  · ", "a send that succeeds means one thing: a transport accepted the message "
                         "for that ADDRESS. Whether it reached anyone is not observable here.",
                 "    ")
    out += _wrap("  · ", "no bounce monitoring exists in this pipeline — no mailbox reader is "
                         "implemented — so silence after a send guarantees nothing. The record "
                         "says exactly that, and there is nothing to supply that would change it.",
                 "    ")

    out.append("")
    out.append("CREDENTIALS  (governed by credential_access_foundation (통합 스킬 1), none "
               "owned here")
    out.append(f"              — read from {chk['credential_source']})")
    for c in chk["credentials"]:
        mark = ok if c["present"] else (bad if c["blocking"] else no)
        tag = "BLOCKING" if c["blocking"] else "optional"
        out += _wrap(f"{mark}{c['name']:<22} {tag:<9} ", c["what"])
        out += _wrap("        needed for: ", c["needed_by"])
        if not c["present"]:
            out += _wrap("        missing:    ", ", ".join(c["absent"]))
            out += _wrap("        supply by:  ", c["supply"])

    out.append("")
    out.append("WHERE THE RUN RECORD LANDS")
    for d in chk["dirs"]:
        out += _wrap(f"{ok if d['present'] else no}{d['name']:<22} optional  ", d["what"])
        out += _wrap("        needed for: ", d["needed_by"])
        out += _wrap("        lands at:   ", d["effective"])
        if not d["present"]:
            out += _wrap("        supply by:  ", d["supply"])

    out.append("")
    out.append("HOW TO SUPPLY WHAT IS MISSING")
    out.append("  The operator can give any value in chat, or name a file that holds it.")
    out.append("    · the meeting        -> in chat, then --topic / --meeting / --resume")
    out.append("    · the invitee list   -> in chat  -> --invite \"이름:a@x.com,b@y.com\"")
    out.append("                            in a file -> --invite-file <path>")
    out.append("    · a credential       -> in chat, or a KEY=VALUE file, and either way it is")
    out.append("                            stored by credential_access_foundation "
               "(통합 스킬 1):")
    out.append("                            python -m core.setup --from-file <file> --apply, "
               "or")
    out.append("                            setx NAME \"…\". Never typed here, never printed "
               "back.")
    out.append("    · the run directory  -> the MEETING_RUN_DIR environment variable")

    out.append("")
    if chk["blocking_absent"]:
        out.append("NOT READY — blocking items absent: " + ", ".join(chk["blocking_absent"]))
        out.append("Ask the operator for exactly those, then re-run this preflight. Nothing has")
        out.append("been created and nothing has been sent.")
    else:
        out.append("READY TO RUN — every blocking item is present. What is still absent above")
        out.append("limits which reach mechanism is available; it does not stop the run.")
        out.append("Next, after the invitee list has been CONFIRMED with the operator:")
        out.append("  python -m core.run  <the same flags you passed here>")
        out.append("Presence is not permission: core.run re-checks the credential and asks the")
        out.append("endpoint map whether the OAuth app carries the scopes the action needs.")
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="core.preflight",
        description="Report what this stage needs before it opens a run. Changes nothing.")
    ap.add_argument("--topic", default=None, help="the meeting to CREATE")
    ap.add_argument("--meeting", metavar="URL_OR_NUMBER", default=None,
                    help="an EXISTING meeting to use")
    ap.add_argument("--resume", metavar="RUN_ID", default=None, help="an already-open run")
    ap.add_argument("--invite", default=None, help="a@x.com,이름:b@y.com")
    ap.add_argument("--invite-file", default=None, help="one invitee per line")
    ap.add_argument("--start-time", default=None, help="ISO 8601, e.g. 2026-07-28T10:00:00Z")
    ap.add_argument("--duration", type=int, default=60)
    # KEPT so the same flags can be passed here and to core.run, where the value still
    # qualifies every claim's `limit`. It is NOT asked for: nothing in this vault reads a
    # bounce mailbox, so there is no reader whose uptime anyone could state.
    ap.add_argument("--return-path-coverage", default=None, metavar="INTERVAL",
                    help=argparse.SUPPRESS)
    args = ap.parse_args(argv)

    chk = checklist(args)
    print("\n".join(report(chk)))
    return 0 if chk["can_run"] else 2


if __name__ == "__main__":
    sys.exit(main())
