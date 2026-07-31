"""RUN PREFLIGHT — everything this stage needs, said BEFORE it needs it.

    python -m core.run --preflight
    python -m core.run --preflight --run-id <run> --artifact report.json --pdf report.pdf

WHY THIS EXISTS. The operator who built this pipeline has the run record on disk, the SMTP
credentials injected and the report in hand, so they never walk the path a recipient walks. A
fresh recipient who ran the documented command got:

    STOP — no run record from 통합 스킬 2a matched.

— one line, naming a stage rather than a thing they can produce. Nothing said what a run record
IS, that the recipient set is deliberately not asked for here, which credential group blocks and
which merely costs a destination, or that a human decision is going to be demanded before
anything moves. All of it is knowable now, so all of it is said now.

EVERY REQUIRED ITEM GETS A LINE WHETHER IT IS PRESENT OR NOT, with what it is and what breaks
without it. A row that only speaks up when it is missing leaves a reader unable to see why the
things they already have matter, or which absent one to chase first. WHERE THE VALUE COMES FROM
is added only for the absent ones — it is dead weight once you have it.

WHAT THIS MODULE DOES NOT DO, and here the boundary is the point.

It MEASURES AND REPORTS. **It opens no transport** — no SMTP connection, no HTTP request, no
socket of any kind — so nothing can be sent from this surface even by accident. It writes
nothing and creates no directory. **It touches the persisted send-key store only to read whether
that store exists and can be read**: the store is what stops a message reaching a real person
twice, and a preflight that wrote to it would be the one thing a preflight must never be.

**NO SECRET VALUE IS EVER READ FOR REPORTING, PRINTED, OR WRITTEN.** Credential rows say PRESENT
or ABSENT and nothing else.

**AND IT DOES NOT PRE-ANSWER THE DECISION.** The gate demands an IDENTIFIED human's explicit
approve / reject / edit. That appears below as a decision that WILL BE DEMANDED, with the flags
that carry it — and this module neither takes it, stands in for it, nor treats its own green
lines as any part of it. Where an approval record already exists this module reports that the
record is READABLE, which is a fact about a file; the gate still performs its own check from
disk at dispatch entry, and that check is unchanged.
"""
from __future__ import annotations

import json
import os

from . import approval, creds, recipients, sendkey

STAGE = "approve_and_deliver_report (통합 스킬 7+8)"

RECEIVES = [
    "the report artifact from compose_report_content (통합 스킬 5) and the PDF "
    "format_and_render_report (통합 스킬 6) rendered from it — the PDF is ATTACHED, never retyped",
    "the run meeting_open_and_invite (통합 스킬 2a) opened, whose RECIPIENT SET is read from that "
    "skill's durable record and is NOT re-elicited here",
    "one explicit decision from an identified human, taken at this stage and nowhere earlier",
]

PRODUCES = [
    "the approval record, the persisted send store and the closed audit trail under "
    "DELIVERY_RUN_DIR — and one message per destination, reached exactly once",
    "nothing is read next: this skill is the pipeline's terminus. NO BOUNCE MONITORING EXISTS "
    "— nothing in this vault reads a return mailbox — so silence after a send guarantees "
    "nothing",
]

INPUTS: list[dict] = [
    {"key": "--artifact", "name": "the report artifact", "blocking": True,
     "what": "the report from compose_report_content (통합 스킬 5), as formatted",
     "needed_for": ("everything. It is what the reviewer is shown, what the trail identifies, "
                    "and what the message names. Without it there is nothing to approve"),
     "where": ("the JSON compose_report_content wrote. The operator can give the path in chat or "
               "name the file; it is carried by `--artifact <path>`")},
    {"key": "--pdf", "name": "the rendered PDF", "blocking": False,
     "what": "the file format_and_render_report (통합 스킬 6) produced, to be ATTACHED",
     "needed_for": ("the attachment. Without it the run still delivers — the document's own PROSE "
                    "travels in the message body and the adapter SPLITS it across messages. "
                    "Nothing is truncated either way; what is lost is the formatted page"),
     "where": ("the `.pdf` format_and_render_report wrote, under its REPORT_RENDER_DIR. The "
               "operator can give the path in chat; it is carried by `--pdf <path>`")},
    {"key": "run", "name": "the run (recipient set)", "blocking": True,
     "what": ("the run meeting_open_and_invite (통합 스킬 2a) opened. Its address list IS the "
              "recipient set and this stage NEVER asks who to send to"),
     "needed_for": ("every destination. Asking again would make the invitee set two facts — the "
                    "people told about the meeting and the people sent its report would stop "
                    "being the same people, with nothing recording the difference"),
     "where": ("a run meeting_open_and_invite already settled — `python -m core.run --list-runs` "
               "prints them. The operator gives the run id in chat, carried by `--run-id <id>`, "
               "or the meeting number instead, carried by `--meeting <number>`. If the list is "
               "empty, MEETING_RUN_DIR is pointing somewhere with no records in it")},
    {"key": "decision", "name": "reviewer + decision", "blocking": True, "ask": True,
     "what": ("an IDENTIFIED human and their one explicit approve / reject / edit. Delivery is "
              "held CLOSED by default and opens on nothing else"),
     "needed_for": ("dispatch entry itself. The gate re-reads the approval record from disk and "
                    "REFUSES entry when none is readable — an unreadable record is not a missing "
                    "refusal, and the absence of a refusal is never an approval"),
     "where": ("the reviewer, in chat, after they have been shown the grounding: "
               "`python -m core.run --show --run-id <id> --artifact <path>` renders it and stops. "
               "The decision is then recorded by `--decide approve|reject|edit --reviewer "
               "\"<name>\"`. 'Someone approved it' is refused; the reviewer is NAMED. This "
               "preflight does not take that decision and does not stand in for it")},
    {"key": "smtp", "name": "SMTP credentials", "blocking": True,
     "what": "the mail transport this system sends the report through (presence only, no values)",
     "needed_for": ("every email destination — which is every destination the recipient set "
                    "holds. Without it there is no destination this run can reach and the "
                    "delivery stops before it starts"),
     "where": ("governed by credential_access_foundation (통합 스킬 1), never by this skill. Run "
               "its `python -m core.setup` there: it names each value, says where to obtain it, "
               "and can store a whole `KEY=VALUE` file at once. The names are SMTP_HOST, "
               "SMTP_USER, SMTP_PASSWORD, SMTP_FROM (SMTP_PORT is not a secret and defaults to "
               "587)")},
    {"key": "telegram", "name": "Telegram token", "blocking": False, "gap": True,
     "what": "an optional extra delivery channel (presence only, no values)",
     "needed_for": ("nothing. Absent, a Telegram destination is written as a NAMED GAP in the "
                    "audit trail and blocks no run — a destination never attempted has no "
                    "queued/sent/failed value, because nothing was ever queued for it"),
     "where": ("governed by credential_access_foundation (통합 스킬 1) as TELEGRAM_BOT_TOKEN. "
               "Leaving it absent is a supported outcome, not a defect")},
    {"key": "discord", "name": "Discord token", "blocking": False, "gap": True,
     "what": "an optional extra delivery channel (presence only, no values)",
     "needed_for": ("nothing. Absent, a Discord destination is written as a NAMED GAP in the "
                    "audit trail and blocks no run"),
     "where": ("governed by credential_access_foundation (통합 스킬 1) as DISCORD_BOT_TOKEN. "
               "Leaving it absent is a supported outcome, not a defect")},
    {"key": "DELIVERY_RUN_DIR", "name": "DELIVERY_RUN_DIR", "blocking": False,
     "what": "where the approval record, the SEND-KEY STORE and the closed trail live",
     "needed_for": ("nothing at run time — it has a default. They land in `<skill>/_deliveries`, "
                    "beside the skill that wrote them"),
     "where": ("nothing to supply — the default is in force. To keep them somewhere else, set "
               "`setx DELIVERY_RUN_DIR \"<path>\"`, then a NEW terminal — setx does not reach a "
               "process already running")},
    {"key": "MEETING_RUN_DIR", "name": "MEETING_RUN_DIR", "blocking": False,
     "what": "where meeting_open_and_invite (통합 스킬 2a) keeps the run records read above",
     "needed_for": ("finding the recipient set. Its default is meeting_open_and_invite's own "
                    "`_runs` folder, which is where that skill writes them"),
     "where": ("nothing to supply — the default already points at meeting_open_and_invite's "
               "`_runs`. If that skill was told to keep its records elsewhere, point both at the "
               "same place: `setx MEETING_RUN_DIR \"<path>\"`")},
]


def _store_state(run_id: str | None) -> dict:
    """The persisted send-key store — its location, and whether it can be READ.

    THIS FUNCTION ONLY READS. It does not reserve, settle, create the directory or write a byte.
    The store is what makes `exactly once` a claim about the world rather than about a process:
    it is written before each send and read before each decision, so a second run finds the row
    and does not send again. Whether it is present and readable therefore belongs in a preflight,
    and an unreadable store is reported as such rather than treated as an empty one — treating it
    as empty is exactly how every destination gets a second message.
    """
    root = os.environ.get("DELIVERY_RUN_DIR") or os.path.normpath(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_deliveries"))
    if not run_id:
        return {"run_id": None, "path": None, "root": root, "exists": None, "readable": None,
                "rows": None,
                "why": "no run named, so there is no per-run store to look for yet"}
    path = sendkey.store_path(run_id)
    if not os.path.isfile(path):
        return {"run_id": run_id, "path": path, "root": root, "exists": False, "readable": None,
                "rows": 0,
                "why": ("no store yet — this run has sent nothing. It is created at the first "
                        "reservation, before the first send")}
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        rows = len(data.get("sends", {}) or {})
        return {"run_id": run_id, "path": path, "root": root, "exists": True, "readable": True,
                "rows": rows, "why": None}
    except Exception as e:                      # noqa: BLE001 — the reason is the payload
        return {"run_id": run_id, "path": path, "root": root, "exists": True, "readable": False,
                "rows": None,
                "why": (f"the store exists and could NOT be read ({type(e).__name__}). A delivery "
                        f"will REFUSE rather than proceed, because treating an unreadable store "
                        f"as an empty one resends to every destination")}


def checklist(*, run_id: str | None = None, meeting: str | None = None,
              artifact_path: str | None = None, pdf_path: str | None = None) -> dict:
    """Measure everything a run needs. Opens no transport. Writes nothing. Sends nothing."""
    record = recipients.load_run(run_id=run_id, meeting_number=meeting) if (run_id or meeting) \
        else None
    rset = recipients.recipient_set(record) if record else None
    effective_run = (record or {}).get("run_id") or run_id

    # The gate's own state, READ. Not a decision, and not a substitute for one.
    gate_record = approval.load(effective_run) if effective_run else None
    store = _store_state(effective_run)

    known_runs = recipients.list_runs()
    posture = creds.posture()          # presence only — this never reads a value

    present = {
        "--artifact": bool(artifact_path) and os.path.isfile(artifact_path),
        "--pdf": bool(pdf_path) and os.path.isfile(pdf_path),
        "run": rset is not None,
        "decision": False,             # an ASK is never satisfied by this module
        "smtp": posture["channels"]["smtp"]["attemptable"],
        "telegram": posture["channels"]["telegram"]["attemptable"],
        "discord": posture["channels"]["discord"]["attemptable"],
        "DELIVERY_RUN_DIR": bool(os.environ.get("DELIVERY_RUN_DIR")),
        "MEETING_RUN_DIR": bool(os.environ.get("MEETING_RUN_DIR")),
    }
    detail = {
        "--artifact": (os.path.abspath(artifact_path) if present["--artifact"] else
                       (f"named, but no file at {artifact_path}" if artifact_path else
                        "not given")),
        "--pdf": (os.path.abspath(pdf_path) if present["--pdf"] else
                  (f"named, but no file at {pdf_path}" if pdf_path else
                   "not given — the document's prose would travel in the message body instead")),
        "run": (f"{rset['count']} address(es) settled by meeting_open_and_invite for run "
                f"{rset['source_run_id']}" if rset else
                (f"no run record matched {run_id or meeting!r}" if (run_id or meeting) else
                 f"no run named. {len(known_runs)} run record(s) are on this machine")),
        "decision": (("an approval record for this run is READABLE — decision recorded, reviewer "
                      "named. The gate still re-reads it from disk at dispatch entry")
                     if gate_record else
                     ("no approval record is readable for this run — the gate is CLOSED, which "
                      "is its default and not a fault" if effective_run else
                      "no run named, so no gate state to read")),
        "smtp": ", ".join(posture["channels"]["smtp"]["missing"]) or "all four names present",
        "telegram": ", ".join(posture["channels"]["telegram"]["missing"]) or "present",
        "discord": ", ".join(posture["channels"]["discord"]["missing"]) or "present",
        "DELIVERY_RUN_DIR": (f"set to {os.environ['DELIVERY_RUN_DIR']}"
                             if os.environ.get("DELIVERY_RUN_DIR") else
                             f"unset — defaults to {store['root']}"),
        "MEETING_RUN_DIR": (f"set to {os.environ['MEETING_RUN_DIR']}"
                            if os.environ.get("MEETING_RUN_DIR") else
                            "unset — defaults to meeting_open_and_invite's own `_runs` folder"),
    }
    rows = [{**r, "present": present[r["key"]], "detail": detail[r["key"]]} for r in INPUTS]
    blocking_absent = [r["key"] for r in rows
                       if r["blocking"] and not r["present"] and not r.get("ask")]
    named_gaps = [r["name"] for r in rows if r.get("gap") and not r["present"]]
    return {
        "stage": STAGE,
        "inputs": rows,
        "store": store,
        "known_runs": known_runs,
        "credential_source": posture["source"],
        "named_gaps": named_gaps,
        "blocking_absent": blocking_absent,
        "can_run": not blocking_absent,
    }


def report(chk: dict) -> list[str]:
    """The whole thing in one pass. Blocking first; nothing held back for a later round."""
    ok, no, bad, ask = "  OK  ", "  --  ", "  !!  ", "  ??  "
    out: list[str] = [
        f"RUN PREFLIGHT — {chk['stage']}",
        "measures and reports. No transport is opened, nothing is approved, nothing is sent,",
        "no file is written. No credential VALUE is read for reporting or printed.", ""]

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
            mark, tag = ask, "DEMANDED"
        elif r["present"]:
            mark, tag = ok, ("BLOCKING" if r["blocking"] else "optional")
        elif r.get("gap"):
            mark, tag = no, "NAMED GAP"
        else:
            mark, tag = (bad if r["blocking"] else no), ("BLOCKING" if r["blocking"] else "optional")
        out.append(f"{mark}{r['name']:<24} {tag:<10} {r['what']}")
        # EVERY row says what depends on it, present or not — otherwise a reader cannot see
        # why the things they already have matter, or which absent one to chase first.
        out.append(f"        needed for: {r['needed_for']}")
        if r.get("detail"):
            out.append(f"        {r['detail']}")
        if not r["present"]:
            # WHERE IT COMES FROM — dead weight once you have it, so only here.
            out.append(f"        supply it:  {r['where']}")

    st = chk["store"]
    out.append("")
    out.append("THE PERSISTED SEND-KEY STORE  (read only — this preflight writes nothing to it)")
    out.append("        It is what stops one message reaching a real person twice: a row is")
    out.append("        written BEFORE each send and read BEFORE each decision, so a retry from a")
    out.append("        new process finds the row instead of sending again. One owning context is")
    out.append("        NOT one persistent store.")
    if st["path"] is None:
        out.append(f"{no}location depends on the run — under {st['root']}")
        out.append(f"        {st['why']}")
    elif st["exists"] is False:
        out.append(f"{no}{st['path']}")
        out.append(f"        {st['why']}")
    elif st["readable"]:
        out.append(f"{ok}{st['path']}")
        out.append(f"        readable — {st['rows']} destination row(s) already recorded for this "
                   f"run")
    else:
        out.append(f"{bad}{st['path']}")
        out.append(f"        {st['why']}")

    run_row = next(r for r in chk["inputs"] if r["key"] == "run")
    if not run_row["present"] and chk["known_runs"]:
        out.append("")
        out.append("RUNS ON THIS MACHINE  (settled by meeting_open_and_invite; pick one)")
        for r in chk["known_runs"][:10]:
            out.append(f"        {r['run_id']}  meeting {r['meeting_number']}  "
                       f"invitees {r['invitee_count']}  — {r['topic']}")

    out.append("")
    out.append("HOW TO SUPPLY WHAT IS MISSING")
    out.append("  Three different kinds of thing, and they arrive three different ways:")
    out.append("    · FILES — the report and the PDF. The operator names the path in chat, or")
    out.append("      names the file, and it goes on `--artifact <path>` / `--pdf <path>`.")
    out.append("    · THE RUN — not a value to invent. It is a record meeting_open_and_invite")
    out.append("      already wrote; `--list-runs` shows them and `--run-id` / `--meeting` picks")
    out.append("      one. The recipient set inside it is never re-elicited here.")
    out.append("    · CREDENTIALS and DIRECTORIES — environment variables, and the credential")
    out.append("      ones are governed by credential_access_foundation (통합 스킬 1), not here:")
    out.append("      run `python -m core.setup` in that skill, which also accepts one")
    out.append("      `KEY=VALUE` file for all of them. SMTP_HOST · SMTP_USER · SMTP_PASSWORD ·")
    out.append("      SMTP_FROM carry the blocking group; TELEGRAM_BOT_TOKEN and")
    out.append("      DISCORD_BOT_TOKEN the optional ones; DELIVERY_RUN_DIR and MEETING_RUN_DIR")
    out.append("      the two locations. On Windows `setx` needs a NEW terminal to take effect.")
    out.append("  A value typed in chat is put on a flag by the invoking agent; a credential is")
    out.append("  never typed into this command and its value is never printed back.")

    if chk["named_gaps"]:
        out.append("")
        out.append("NAMED GAPS — " + ", ".join(chk["named_gaps"]) + " absent. Each is written into")
        out.append("the audit trail as a gap category and BLOCKS NOTHING. A destination never")
        out.append("attempted for want of a credential has no delivery state, because nothing was")
        out.append("ever queued for it.")

    out.append("")
    if chk["blocking_absent"]:
        out.append("NOT READY — blocking and absent: " + ", ".join(chk["blocking_absent"]))
        out.append("Nothing was approved and nothing was sent.")
    else:
        out.append("READY TO SHOW THE REVIEWER — every blocking input this module can measure is")
        out.append("in hand. What remains is the decision above, which is DEMANDED of an")
        out.append("identified human and is not taken here. Delivery stays CLOSED until it exists.")
    return out
