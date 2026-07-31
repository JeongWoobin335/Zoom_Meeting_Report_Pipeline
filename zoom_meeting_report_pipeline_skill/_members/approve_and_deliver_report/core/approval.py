"""HUMAN_REVIEW_APPROVAL_GATE's runtime — default-closed, and closed by construction.

The member's content is one act: **withhold delivery until an IDENTIFIED human, shown the
artifact's evidence links and its unsupported-claim list, has made an explicit
approve / reject / edit decision.** Four things follow, and each is realized here rather
than left to whoever calls this:

1. **DEFAULT-CLOSED.** The gate's named failure mode is *delivery was open by default so an
   unreviewed artifact slipped through*. So there is no "no rejection found, proceed" path in
   this module. `may_dispatch()` returns True on exactly one stored value and False on every
   other state INCLUDING every error — an unreadable record is a closed gate, not an open one.
2. **SHOWN BEFORE DECIDED.** `grounding()` assembles what the reviewer must see, and
   `record_decision()` refuses a decision whose grounding was never rendered. A review that
   did not show the unsupported claims is not the review this gate names.
3. **IDENTIFIED.** "Someone approved it" is not what the member says. A decision without a
   named reviewer is refused here.
4. **WRITTEN BEFORE ROUTED.** The approval record is written and READ BACK before anything
   is routed. A decision that exists only in a process that then dies has decided nothing.

The gate's fourth guarantee is ROUTING, and it names `MEETING_OUTPUT_DELIVERY_DISPATCH` as
the one forward edge — but the dispatch does not INHERIT this verdict, it re-checks it. That
is why `may_dispatch()` reads from disk rather than returning a value someone is holding.
"""
from __future__ import annotations

import json
import os
import time

DECISIONS = ("approve", "reject", "edit")

# The only two decisions that release anything. `reject` routes to feedback, which LEAVES
# this composite — it is not a delivery outcome and not a failure of this run.
RELEASING = ("approve", "edit")


class GateClosed(RuntimeError):
    """Raised wherever an open gate would have to be assumed. Every construction that could
    read as 'proceed unless refused' raises here instead."""


def _root() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    return os.environ.get("DELIVERY_RUN_DIR") or os.path.normpath(
        os.path.join(here, "..", "_deliveries"))


def record_path(run_id: str) -> str:
    return os.path.join(_root(), f"{run_id}_approval.json")


def _candour(artifact: dict, key: str) -> dict:
    """One candour part, with ABSENT kept distinct from EMPTY.

    THE DEFECT THIS REPLACES, because it reached a reviewer. This function used to be
    `artifact.get(key) or []`, and the count beside it `len(...)`. On a real run the composing
    stage emitted no `unsupported_claims` key at all — and the gate showed the reviewer

        unsupported_claims: []      unsupported_count: 0

    which they read, correctly, as *"the document was checked and makes no unsupported claims."*
    Nothing had been checked. A key that was never written is not a count of zero, and this is the
    one screen in the pipeline where the difference decides whether something goes outside the
    organisation. `count` is None when nothing was carried — never 0 — so that no reader and no
    later program can arrive at a reassuring number the artifact never made.
    """
    carried = key in artifact
    value = artifact.get(key)
    if isinstance(value, list):
        items = value
    elif value in (None, "", {}):
        items = []
    else:
        items = [value]
    return {
        "carried": carried,
        "items": items if carried else None,
        "count": len(items) if carried else None,
        "standing": (
            f"the draft carried `{key}` with {len(items)} entr{'y' if len(items) == 1 else 'ies'}"
            if carried else
            f"the draft carried NO `{key}` field. This is NOT zero: nothing was asserted about "
            f"this question, so nothing here supports a decision that rests on it"
        ),
    }


def _first_carried(artifact: dict, *keys: str):
    """The first of these keys the artifact actually CARRIED — or None if it carried none.

    `a or b or []` cannot say "none of these were written". This can.
    """
    for k in keys:
        if k in artifact:
            return artifact[k]
    return None


def grounding(artifact: dict) -> dict:
    """What the reviewer MUST be shown, assembled from the artifact 통합 5 emitted.

    `unsupported_claims` and `open_questions` are the two the pipeline spent five composites
    keeping honest. They are surfaced at the top here, not left at the back of a document.

    NOTHING IS DEFAULTED HERE. Every value is either what the artifact carried or an explicit
    statement that it carried none — including the state, which used to default to `draft` and so
    told the reviewer something the document had not said.
    """
    unsupported = _candour(artifact, "unsupported_claims")
    open_q = _candour(artifact, "open_questions")
    state_declared = artifact.get("state") or artifact.get("declared_state")
    return {
        "artifact_id": artifact.get("artifact_id"),
        "kind": artifact.get("kind"),
        "draft_state": state_declared,
        "draft_state_declared": state_declared is not None,
        "draft_state_note": (
            None if state_declared is not None else
            "the draft declared NO state. The gate stays closed either way — but the reviewer is "
            "not told 'draft', because the document did not say it"
        ),
        "standing": ("official of nothing until approved — approval is a constitutive act "
                     "performed by the body, not by any writer"),
        "unsupported_claims": unsupported["items"],
        "unsupported_carried": unsupported["carried"],
        "unsupported_count": unsupported["count"],
        "unsupported_standing": unsupported["standing"],
        "open_questions": open_q["items"],
        "open_questions_carried": open_q["carried"],
        "open_question_count": open_q["count"],
        "open_questions_standing": open_q["standing"],
        # SAME RULE, and it matters here too: `[]` reads as "this document cites nothing". The
        # composing stage binds each section to its source as a TIMESTAMP ON THE PAGE and leaves the
        # machine-checkable map in its own record — so a gate that prints an empty list is telling
        # the reviewer the opposite of what the document does.
        "evidence_links": _first_carried(artifact, "evidence_map", "source_evidence_map"),
        "evidence_links_carried": ("evidence_map" in artifact
                                   or "source_evidence_map" in artifact),
        "evidence_links_standing": (
            "carried with the draft" if ("evidence_map" in artifact
                                         or "source_evidence_map" in artifact) else
            "the draft carried no machine-readable evidence map. That is NOT 'cites nothing': this "
            "pipeline shows the reader a TIMESTAMP at the end of each section and keeps the map in "
            "the composition record. Read the page, and that record — not this null"
        ),
        "ungroundable_fields": _first_carried(artifact, "ungroundable_fields"),
        "ungroundable_fields_carried": "ungroundable_fields" in artifact,
        "must_be_shown": ("the evidence links and the unsupported-claim list, BEFORE the "
                          "decision. A review that did not show them is not this review."),
        "must_not_be_read_as": (
            "an absent part is NOT a clean one. Where `carried` is false the count is null and the "
            "draft said nothing about that question — read it as an unanswered question, not as a "
            "passed check. And what this gate can see is the DRAFT only: what the composing and "
            "judging stages excluded from the document lives in their own records, which no edge "
            "carries here. A reviewer who needs to know what was left out reads those."
        ),
    }


def record_decision(*, run_id: str, artifact: dict, reviewer: str, decision: str,
                    edits: list | None = None, grounding_shown: bool,
                    note: str | None = None) -> dict:
    """Write the approval record, then READ IT BACK. Refuses before writing on any of the
    three conditions the member states."""
    if decision not in DECISIONS:
        raise GateClosed(f"decision must be one of {DECISIONS}, not {decision!r}")
    if not reviewer or not str(reviewer).strip():
        raise GateClosed(
            "the reviewer must be IDENTIFIED — 'someone approved it' is not what the gate says")
    if not grounding_shown:
        raise GateClosed(
            "the grounding was not rendered to the reviewer. The gate requires the evidence "
            "links and the unsupported-claim list be SHOWN BEFORE the decision; a decision "
            "taken without them is not the decision this gate names.")

    rec = {
        "run_id": run_id,
        "artifact_id": artifact.get("artifact_id"),
        "kind": artifact.get("kind"),
        "reviewer": str(reviewer).strip(),
        "decision": decision,
        "decided_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "grounding_shown": True,
        "grounding": grounding(artifact),
        "edits": edits or [],
        "edits_note": ("edits are the reviewer's, RECORDED here — this composite does not "
                       "author content"),
        "note": note,
        "releases": decision in RELEASING,
        "routing": ("MEETING_OUTPUT_DELIVERY_DISPATCH" if decision in RELEASING
                    else "feedback — LEAVES this composite; not a delivery outcome"),
    }
    os.makedirs(_root(), exist_ok=True)
    path = record_path(run_id)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(rec, f, ensure_ascii=False, indent=2)
    with open(path, encoding="utf-8") as f:      # an unread write has decided nothing
        return json.load(f)


def load(run_id: str) -> dict | None:
    path = record_path(run_id)
    if not os.path.isfile(path):
        return None
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def may_dispatch(run_id: str) -> tuple[bool, str]:
    """The dispatch's own gate check — it does NOT inherit the gate's verdict, it performs it.

    Returns (allowed, reason). Every path that is not an explicitly stored releasing decision
    returns False, including an unreadable or absent record. **Absence of a refusal is never
    an approval here.**
    """
    rec = load(run_id)
    if rec is None:
        return False, ("no approval record could be read for this run — the gate is CLOSED. "
                       "An unreadable record is not a missing refusal; it is a review that "
                       "cannot be shown to have happened.")
    if not rec.get("grounding_shown"):
        return False, "the record does not attest that the grounding was shown before deciding"
    if not rec.get("reviewer"):
        return False, "the record names no reviewer"
    d = rec.get("decision")
    if d not in RELEASING:
        return False, (f"decision is {d!r} — nothing is released. "
                       + ("reject routes to feedback and leaves this composite."
                          if d == "reject" else ""))
    return True, f"approved by {rec['reviewer']} at {rec.get('decided_at')} (decision: {d})"


def preflight_or_stop(run_id: str) -> dict:
    """Refuse dispatch ENTRY when the approval record cannot be read.

    This is the executable form of default-closed. Implemented as 'no refusal found means
    proceed', the member would be inverted; so this raises rather than returning a falsy
    value a caller might treat as advisory.
    """
    ok, why = may_dispatch(run_id)
    if not ok:
        raise GateClosed(f"dispatch entry REFUSED — {why}")
    return {"allowed": True, "why": why, "record": load(run_id)}
