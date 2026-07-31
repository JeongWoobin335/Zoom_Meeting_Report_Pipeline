"""The recipient set — READ, never re-elicited.

`meeting_open_and_invite` (통합 스킬 2a) settled who this run is for, as a run-level fact,
and wrote it to a durable record BEFORE its first external act. That record is the
continuity: this composite may run days later, in a process sharing nothing with the one
that opened the run.

**This module does not ask who to send to.** Asking again would make the invitee set two
facts, and a run whose recipient set can drift between the invitation and the delivery is a
run where the people who were told about the meeting and the people who get its report are
not the same people — with nothing recording the difference.

WHAT IS CARRIED FORWARD, AND WHAT IS NOT

2a's record holds each address with an outcome in ITS vocabulary:
`accepted` / `refused` / `no_acknowledgement` / `failed` / `bounced` — and deliberately no
`delivered`. That vocabulary describes the INVITATION, not this report, and is NOT inherited
as a delivery state here. What is inherited is the address list and one fact per address:
whether the invitation was ever accepted for it.

An address whose invitation BOUNCED is still in the set. Dropping it silently would be this
module deciding who is out; the honest move is to carry it with its prior outcome attached so
the reviewer and the trail can see it.
"""
from __future__ import annotations

import json
import os

# 2a's terminal vocabulary, carried for reading only. Note what is NOT here.
INVITATION_OUTCOMES = ("accepted", "refused", "no_acknowledgement", "failed", "bounced",
                       "pending")


def _default_run_root() -> str:
    """2a keeps its runs under its own `_runs` folder unless MEETING_RUN_DIR is injected.

    The default points at exactly where meeting_open_and_invite writes them. `MEETING_RUN_DIR`
    moves that lookup elsewhere; if it is set, it must name the same place 2a writes to.
    """
    env = os.environ.get("MEETING_RUN_DIR")
    if env:
        return env
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.normpath(os.path.join(here, "..", "..", "meeting_open_and_invite", "_runs"))


def list_runs(run_root: str | None = None) -> list[dict]:
    root = run_root or _default_run_root()
    if not os.path.isdir(root):
        return []
    out = []
    for name in sorted(os.listdir(root)):
        if not name.endswith(".json"):
            continue
        path = os.path.join(root, name)
        try:
            with open(path, encoding="utf-8") as f:
                rec = json.load(f)
        except Exception:
            continue
        out.append({
            "run_id": rec.get("run_id"),
            "meeting_number": str(rec.get("meeting", {}).get("meeting_number", "")),
            "topic": rec.get("meeting", {}).get("topic"),
            "invitee_count": len(rec.get("invitees", {})),
            "path": path,
        })
    return out


def load_run(run_id: str | None = None, meeting_number: str | None = None,
             run_root: str | None = None) -> dict | None:
    root = run_root or _default_run_root()
    if not os.path.isdir(root):
        return None
    for name in sorted(os.listdir(root), reverse=True):
        if not name.endswith(".json"):
            continue
        path = os.path.join(root, name)
        try:
            with open(path, encoding="utf-8") as f:
                rec = json.load(f)
        except Exception:
            continue
        if run_id and rec.get("run_id") == run_id:
            return rec
        if meeting_number and str(rec.get("meeting", {}).get("meeting_number")) == str(meeting_number):
            return rec
    return None


def recipient_set(record: dict) -> dict:
    """The addresses this run is for, each carrying its INVITATION outcome.

    The invitation outcome is context for the reviewer, NOT a delivery state and NOT a filter
    this module applies. Nobody is removed here.
    """
    invitees = record.get("invitees", {}) or {}
    rows = []
    for addr, v in invitees.items():
        outcome = v.get("status") or v.get("outcome") or "pending"
        rows.append({
            "address": addr,
            "invitation_outcome": outcome,
            "invitation_note": (
                "the invitation to this address was reported BOUNCED — it is carried here "
                "rather than dropped, because deciding who is out is not this module's act"
                if outcome == "bounced" else None
            ),
        })
    rows.sort(key=lambda r: r["address"])
    return {
        "source_run_id": record.get("run_id"),
        "meeting_number": str(record.get("meeting", {}).get("meeting_number", "")),
        "topic": record.get("meeting", {}).get("topic"),
        # Carried so the covering message can say WHICH meeting and WHEN, in words. Read from
        # 2a's recovered creation-time settings; absent is absent, and simply not written.
        "meeting_start": record.get("meeting", {}).get("start_time"),
        "count": len(rows),
        "recipients": rows,
        "settled_by": "meeting_open_and_invite (통합 스킬 2a), as a run-level fact",
        "not_re_elicited": (
            "this composite READS the recipient set and never asks again — a set that could "
            "drift between the invitation and the delivery would make the invited and the "
            "informed two different groups with nothing recording the difference"
        ),
        "vocabulary_note": (
            "invitation outcomes are 2a's and describe the INVITATION. They are not delivery "
            "states for this report, and `delivered` is absent from that vocabulary by design."
        ),
    }
