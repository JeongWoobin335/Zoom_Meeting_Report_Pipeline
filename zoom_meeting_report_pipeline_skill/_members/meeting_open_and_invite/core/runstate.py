"""Durable per-run state for meeting_open_and_invite (통합 스킬 2a).

Realizes what MEETING_REPORT_PIPELINE_ORCHESTRATION and MEETING_REPORT_JOB_STATE govern:
mint the run id, bind it to the meeting reference, and write the record BEFORE the first
external act, so a process sharing no continuity with this one can resume or audit it —
including the sibling composite bot_join_and_capture (통합 스킬 2b), which is entered by
exactly that kind of resume, possibly days later.

Three disciplines this module exists to make real rather than aspirational:

1. RECORD BEFORE ACT. `open_run()` and `mint_invite_keys()` both write and read back
   before anything external happens. An invitation send is irreversible — a crash between
   the send and the record of the send would, on retry, reach a real person twice.
2. REFERENCES AND STATUS ONLY. Never raw content, never credential VALUES. Addresses are
   the one personal datum here and they are stored because they are the run's recipient
   set; nothing else about a person is kept, and no secret is ever written.
3. THE RECORD'S GRAMMAR IS THE HONESTY. A per-invitee outcome used to be a bare terminal
   string. Two sealed members say that is wrong in two different ways, and both are fixed
   in the SHAPE below rather than in a caveat somebody has to remember:

   MAIL_ACCEPTANCE_COMMITMENT — a transport's positive reply commits the RECEIVING server
   to *either* delivering the message *or* sending the sender a failure notification. That
   is a two-branch obligation whose second branch is OPEN at the instant it is made, and
   whose grammatical subject is the SERVER THAT ANSWERED, not the recipient. So an
   acceptance is stored as `accepted` + the obligated party bound AS A VALUE + the open
   branch + the time — never as `sent`, meaning done. A store with no way to hold `open`
   does not fail loudly; it stores `done`, and that row reads like a success forever.

   RECIPIENT_REACHABILITY_CLAIM — the strongest honest claim available is *accepted, and
   no failure reported as of T*, and its SUBJECT IS AN ADDRESS, not a person. Three of the
   four address states (correct-and-monitored / correct-but-abandoned / wrong-but-valid)
   produce the SAME observation; only `invalid` announces itself, and only on the return
   path. So every terminal entry carries an explicit `subject` (the address), an explicit
   `as_of`, and an explicit `limit`. `delivered` and *the person was reached* are
   UNREPRESENTABLE here: no field for either, no default meaning either, no blank that
   reads as either. See `TERMINAL_OUTCOMES` — none of its values means arrival.

   The `limit` is qualified by the return path's COVERAGE when the caller supplies it.
   DELIVERY_FAILURE_RETURN_PATH is this composite's ENTRY PRECONDITION, not a member: it
   holds the mailbox and states the interval its reader was demonstrably up. Without that
   interval, "no failure reported" is a sentence with no subject — silence from a running
   reader and silence from a stopped one are byte-identical — so an unstated coverage is
   written as unstated, never as clean.

Standard library only. The record is one JSON file per run under the run root.
"""
from __future__ import annotations

import hashlib
import json
import os
import time

STEP_ORDER = ["scheduled", "run_opened", "invites_keyed", "invites_sent", "complete"]

PENDING = "pending"

# The per-invitee terminal vocabulary. Read every value: NOT ONE OF THEM MEANS ARRIVAL.
# There is no `delivered`, no `received`, no `read`, and deliberately no `sent` — `sent`
# names the sender's act and gets read as the receiver's, which is the exact substitution
# both sealed members exist to block.
TERMINAL_OUTCOMES: dict[str, str] = {
    "accepted": ("a transport answered positively for this address: it took on the "
                 "obligation to deliver OR to report failure. Both branches are in the "
                 "future; the second one is OPEN as of the recorded time."),
    "refused": ("a transport answered, and declined this address. Nothing was taken on "
                "for it."),
    "no_acknowledgement": ("the act completed but NO transport acknowledged anything for "
                           "this address — not even acceptance is established. This is "
                           "what the weak zoom_invitees mechanism can honestly claim."),
    "failed": "the hand-off itself did not complete. Nothing was taken on for this address.",
    "bounced": ("a failure notification was correlated back to this address on the return "
                "path. This resolves an open second branch — and only the holder of that "
                "channel (DELIVERY_FAILURE_RETURN_PATH, downstream) may write it."),
}

# The three address states this evidence CANNOT separate. Named as a property of the
# evidence, not as a caveat on the result — this is what the result IS.
_INDISTINGUISHABLE = (
    "correct and monitored",
    "correct but abandoned (accepts mail forever, no human ever reads it)",
    "wrong but valid (accepts mail, reaches the wrong person)",
)
_ALL_FOUR = _INDISTINGUISHABLE + ("invalid",)

# Person-level: blocked in PRINCIPLE, not pending better instrumentation. `not yet known`
# silently authorizes work aimed at a distinction the evidence does not contain.
_PERSON_LEVEL = ("not knowable from here — no sending-side observation has a person as "
                 "its subject, so no accumulation of them produces one. In principle, "
                 "not pending.")


def _root() -> str:
    """Run-state root is INJECTED, never fixed to the installed skill folder."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.environ.get("MEETING_RUN_DIR") or os.path.normpath(os.path.join(here, "..", "_runs"))


def record_path(run_id: str) -> str:
    return os.path.join(_root(), f"{run_id}.json")


def mint_run_id(meeting_number: str) -> str:
    """Stable, immutable once minted, and derived from the meeting it is bound to."""
    return f"run_{meeting_number}_{time.strftime('%Y%m%d_%H%M%S')}"


def _write(record: dict) -> dict:
    os.makedirs(_root(), exist_ok=True)
    path = record_path(record["run_id"])
    with open(path, "w", encoding="utf-8") as f:
        json.dump(record, f, ensure_ascii=False, indent=2)
    # Read back: an unread write is not a durable record.
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def load(run_id: str) -> dict | None:
    path = record_path(run_id)
    if not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def find_by_meeting(meeting_number: str) -> dict | None:
    """Resume support: locate an existing run for this meeting without being told its id."""
    root = _root()
    if not os.path.isdir(root):
        return None
    newest, newest_mtime = None, -1.0
    for name in os.listdir(root):
        if not name.endswith(".json"):
            continue
        path = os.path.join(root, name)
        try:
            with open(path, encoding="utf-8") as f:
                rec = json.load(f)
        except Exception:
            continue
        if str(rec.get("meeting", {}).get("meeting_number")) == str(meeting_number):
            m = os.path.getmtime(path)
            if m > newest_mtime:
                newest, newest_mtime = rec, m
    return newest


def open_run(meeting: dict) -> dict:
    """Mint the run and write its record BEFORE the first external act.

    `meeting` is the reference as scheduling actually left it (number, passcode, join_url,
    topic, start_time) — the recoverable settings, not the requested ones.
    """
    run_id = mint_run_id(str(meeting["meeting_number"]))
    return _write({
        "run_id": run_id,
        "opened_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "meeting": meeting,
        "step_order": STEP_ORDER,
        "step": "run_opened",
        # address -> {key, status, at, detail, acceptance, claim} — see TERMINAL_OUTCOMES
        # and _claim(). No `delivered` field exists to be set.
        "invitees": {},
        "reach_mechanism": None,
        "handoff": {
            "next_composite": "bot_join_and_capture (통합 스킬 2b)",
            "entered_by": "resume — this record is the continuity a fresh process reads",
        },
    })


def invite_key(run_id: str, address: str) -> str:
    """Per-invitee idempotent send key. Deterministic, so a resumed process derives the
    SAME key and can tell 'already sent' from 'never sent'."""
    return hashlib.sha256(f"{run_id}|{address.strip().lower()}".encode()).hexdigest()[:24]


def mint_invite_keys(run_id: str, addresses: list[str]) -> dict:
    """Write one key per invitee BEFORE the first send. Idempotent: re-running never
    resets an already-terminal invitee."""
    rec = load(run_id)
    if rec is None:
        raise RuntimeError(f"no durable record for run {run_id}; open_run() must precede this")
    for raw in addresses:
        addr = raw.strip()
        if not addr:
            continue
        if addr in rec["invitees"]:
            continue  # already keyed — never re-key, never reset an outcome
        rec["invitees"][addr] = {"key": invite_key(run_id, addr), "status": PENDING,
                                 "at": None, "detail": None,
                                 "acceptance": None, "claim": None}
    rec["step"] = "invites_keyed"
    return _write(rec)


def pending_invitees(run_id: str) -> list[str]:
    """Addresses whose send has NOT reached a terminal outcome. This is what makes a
    retry safe: an invitee that already reached one is not in the list."""
    rec = load(run_id) or {"invitees": {}}
    return [a for a, v in rec["invitees"].items() if v.get("status") == PENDING]


def pending_invitees_from(rec: dict) -> list[str]:
    return [a for a, v in rec.get("invitees", {}).items() if v.get("status") == PENDING]


# ---- the two things the sealed members add: an OPEN obligation, and a BOUNDED claim ----

def _acceptance(obligated_party: str, at: str,
                notification_requested: bool = False) -> dict:
    """The receiver's two-branch obligation, stored as the undertaking it is.

    `obligated_party` is written as a VALUE because it is the field a reader would
    otherwise supply from assumption — and the assumption is *the recipient*. It is not.
    """
    return {
        "obligated_party": obligated_party,
        "accepted_at": at,
        "branches": ["deliver the message to the named recipient",
                     "send the sender a notification that delivery failed"],
        "second_branch": "OPEN",          # distinct from `fine`, and it stays distinct
        "resolved": None,                 # absence of a failure signal is an ABSENCE
        "owed_to": ("DELIVERY_FAILURE_RETURN_PATH — the mailbox on the envelope sender, "
                    "held on a different clock; this composite does not resolve it"),
        # A request is not an answer: it can add a hoped-for signal, never subtract openness.
        "notification_requested": bool(notification_requested),
    }


def _claim(address: str, status: str, at: str, coverage: str | None,
           obligated_party: str | None) -> dict:
    """The per-invitee claim, composed AT THE MOMENT IT IS RECORDED — subject in-band,
    time bound, limit stated. Afterwards there is nothing to fix: the record would be
    true and the substituted noun would be in the reader."""
    if status == "accepted":
        limit = f"no failure reported as of {at}"
        undiscriminated = list(_INDISTINGUISHABLE)
        discriminated = ("invalid — it is the only state that announces itself, and only "
                         "by way of the return path")
    elif status == "bounced":
        limit = f"a failure notification was correlated to this address as of {at}"
        undiscriminated = []
        discriminated = "invalid — it announced itself"
    elif status == "refused":
        limit = (f"the transport declined this address at hand-off as of {at}; nothing "
                 "was taken on for it")
        undiscriminated = []
        discriminated = "the transport's refusal is about the address it was handed"
    elif status == "no_acknowledgement":
        limit = (f"no transport acknowledged anything for this address as of {at} — not "
                 "even acceptance is established, which is WEAKER than acceptance and "
                 "must not be read as equal to it")
        undiscriminated = list(_ALL_FOUR)
        discriminated = "none — nothing was observed of the far side at all"
    else:  # failed
        limit = (f"the hand-off itself did not complete as of {at}; nothing was taken on "
                 "for this address")
        undiscriminated = list(_ALL_FOUR)
        discriminated = "none — nothing was observed of the far side at all"

    if status in ("accepted", "bounced"):
        if coverage:
            limit += f", on a return-path channel read as follows: {coverage}"
        else:
            limit += (", on a return-path channel whose COVERAGE IS NOT STATED — the "
                      "silence is unqualified, and an unqualified silence is not a "
                      "weaker report, it is not a report")
    return {
        "subject": address,
        "subject_kind": "address",     # never a person; this is the whole finding
        "as_of": at,
        "accepted_by": obligated_party,   # cited from the acceptance, not re-derived
        "limit": limit,
        "coverage": coverage,
        "states_not_discriminated": undiscriminated,
        "state_discriminated": discriminated,
        "person_level": _PERSON_LEVEL,
    }


def claim_sentence(entry: dict) -> str:
    """Render the strongest honest sentence this entry supports. Its subject is an
    address, it carries a time, and it carries its limit — by construction, because there
    is nothing stronger in the entry to render."""
    claim = entry.get("claim")
    if not claim:
        return ("the address has no terminal outcome yet — nothing has been observed of "
                "it, and nothing may be claimed about it")
    if entry.get("status") == "accepted":
        party = claim.get("accepted_by") or "the receiving transport"
        head = f"the address {claim['subject']} was accepted by {party}"
    else:
        head = (f"for the address {claim['subject']}, the outcome was "
                f"{entry['status'].replace('_', ' ')}")
    return (f"{head}; {claim['limit']}. Whether the PERSON was reached: "
            f"{claim['person_level']}")


def record_invite_outcome(run_id: str, address: str, status: str,
                          detail: str | None = None, *,
                          obligated_party: str | None = None,
                          coverage: str | None = None,
                          notification_requested: bool = False) -> dict:
    """Record ONE invitee's terminal outcome as it resolves. Per invitee, never per run —
    partial success is the normal case, and the protocol's per-recipient granularity is
    free here and unrecoverable later.

    `obligated_party` is REQUIRED for `accepted` and is the server that answered. It is
    not optional and not inferable: an acceptance with no bound subject is the exact row
    a later reader renders as "delivered".

    `coverage` is the return path's stated interval, from DELIVERY_FAILURE_RETURN_PATH —
    this composite's entry precondition. Absent, the claim says the silence is unqualified.
    """
    if status not in TERMINAL_OUTCOMES:
        raise ValueError(
            f"not a terminal per-invitee outcome: {status!r}. "
            f"Expected one of {sorted(TERMINAL_OUTCOMES)} — and note that `sent` and "
            f"`delivered` are deliberately not among them."
        )
    if status == "accepted" and not obligated_party:
        raise ValueError(
            "an acceptance must name the party that took the obligation on (the server "
            "that answered), bound as a value — MAIL_ACCEPTANCE_COMMITMENT step 4."
        )
    rec = load(run_id)
    if rec is None:
        raise RuntimeError(f"no durable record for run {run_id}")
    entry = rec["invitees"].get(address)
    if entry is None:
        raise RuntimeError(f"invitee {address} was never keyed for run {run_id}")
    at = time.strftime("%Y-%m-%dT%H:%M:%S")
    entry.update(
        status=status,
        at=at,
        detail=detail,
        acceptance=(_acceptance(obligated_party, at, notification_requested)
                    if status == "accepted" else None),
        claim=_claim(address, status, at, coverage, obligated_party),
    )
    if not pending_invitees_from(rec):
        rec["step"] = "invites_sent"
    return _write(rec)


def record_acceptance(run_id: str, address: str, obligated_party: str,
                      detail: str | None = None, coverage: str | None = None) -> dict:
    """Convenience for the common case, so the obligated party cannot be forgotten."""
    return record_invite_outcome(run_id, address, "accepted", detail,
                                 obligated_party=obligated_party, coverage=coverage)


def open_obligations(run_id: str) -> list[dict]:
    """Every acceptance whose second branch is still open — the hand-forward that the
    return path (a different clock, entered by resume) is owed."""
    rec = load(run_id) or {"invitees": {}}
    return [{"address": a, "acceptance": v["acceptance"]}
            for a, v in rec["invitees"].items()
            if v.get("acceptance") and v["acceptance"].get("resolved") is None]


def set_reach_mechanism(run_id: str, mechanism: str) -> dict:
    rec = load(run_id)
    if rec is None:
        raise RuntimeError(f"no durable record for run {run_id}")
    rec["reach_mechanism"] = mechanism
    return _write(rec)


def summary(run_id: str) -> dict:
    """What the run looks like to a stranger process — the hand-forward to 통합 스킬 2b."""
    rec = load(run_id)
    if rec is None:
        return {"run_id": run_id, "found": False}
    tally: dict[str, int] = {}
    for v in rec["invitees"].values():
        tally[v.get("status", PENDING)] = tally.get(v.get("status", PENDING), 0) + 1
    return {
        "run_id": run_id, "found": True, "step": rec["step"],
        "meeting_number": rec["meeting"]["meeting_number"],
        "reach_mechanism": rec.get("reach_mechanism"),
        "invitees": tally,
        # Handed forward AS OPEN. The count is not a defect count — it is the normal
        # state of every acceptance at send time, and it is owed to the return path.
        "open_obligations": len(open_obligations(run_id)),
        "claims": {a: claim_sentence(v) for a, v in rec["invitees"].items()},
        "record_path": record_path(run_id),
    }
