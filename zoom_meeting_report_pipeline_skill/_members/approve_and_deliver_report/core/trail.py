"""ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL's runtime — the seven answers, and the gaps.

The trail answers seven questions over resolvable paths:

    which meeting · which transcript · which AI run · which report version
    · who reviewed · what was released · what was delivered

Four are settled before this composite is entered; **three are created inside it** — who
reviewed and what was released by the gate, what was delivered by the dispatch and the
adapter. This is the only stage where all seven can be answered, and therefore the only stage
where the trail can CLOSE.

**It performs none of the acts it records.** That is not a limitation, it is what makes it a
witness: a witness that performed what it witnesses is worthless as one. So nothing in this
module sends, approves, or retries.

Every rupture gets **exactly one** named category. A rupture recorded as prose is a rupture
nobody can count.
"""
from __future__ import annotations

import json
import os
import time

# The eight categories. A rupture is named, not described.
GAP_CATEGORIES = {
    "missing": "a required link exists in the chain's shape but has no value here",
    "broken": "a link has a value that does not resolve",
    "ambiguous": "a link resolves to more than one thing and nothing selects between them",
    "duplicated": "two records claim the same position in the chain",
    "orphaned": "a record exists with nothing pointing at it",
    "boundary": ("the answer lies outside what this pipeline can observe — not an omission, "
                 "a limit"),
    "ownership": "no party is identified as answerable for this link",
    "terminal": "the chain ends here and cannot be continued",
}

QUESTIONS = ("which_meeting", "which_transcript", "which_ai_run", "which_report_version",
             "who_reviewed", "what_was_released", "what_was_delivered")

# WHERE QUESTIONS 2 AND 3 ACTUALLY LIVE.
#
# These two closed as `missing` on a real run while the values were sitting in the artifact
# under different names: the composing stage writes `source_transcript` and `source_run`,
# and this module was reading `transcript_artifact_id` and `judgment_id`. A key-name mismatch
# is not an absent value, and a trail that answers 5 of 7 because of one has no reason to
# exist. So SEVERAL SPELLINGS ARE ACCEPTED rather than one demanded.
#
# What this does NOT do: invent a value. If neither the artifact nor the operator supplies
# one, it stays a NAMED GAP exactly as before.
TRANSCRIPT_KEYS = ("source_transcript", "transcript_artifact_id", "transcript_id",
                   "transcriptArtifactId", "source_transcript_id")
AI_RUN_KEYS = ("source_run", "judgment_id", "judgment_set_id", "ai_run_id", "judgment_run_id",
               "judgmentSetId", "source_run_id")

# Sub-objects a provenance block is written into by one upstream stage or another.
PROVENANCE_KEYS = ("source_provenance", "provenance", "sources", "source", "origin")

# Inside a sub-object or a value that is itself an object, the field that carries the id.
_ID_FIELDS = ("artifact_id", "id", "transcript_artifact_id", "judgment_set_id", "run_id",
              "judgment_id", "value")


def _as_id(value) -> str | None:
    """An id, from a string or from the small object one is sometimes wrapped in."""
    if isinstance(value, str):
        return value.strip() or None
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, dict):
        for f in _ID_FIELDS:
            got = _as_id(value.get(f))
            if got:
                return got
    return None


def resolve_id(artifact: dict, keys: tuple[str, ...]) -> str | None:
    """Read one of the several names the pipeline actually produces. Never invents one."""
    if not isinstance(artifact, dict):
        return None
    for k in keys:
        got = _as_id(artifact.get(k))
        if got:
            return got
    for block in PROVENANCE_KEYS:
        sub = artifact.get(block)
        if isinstance(sub, dict):
            for k in keys:
                got = _as_id(sub.get(k))
                if got:
                    return got
    return None


def _root() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    return os.environ.get("DELIVERY_RUN_DIR") or os.path.normpath(
        os.path.join(here, "..", "_deliveries"))


def gap(category: str, question: str, why: str) -> dict:
    if category not in GAP_CATEGORIES:
        raise ValueError(f"{category!r} is not one of the eight categories: "
                         f"{list(GAP_CATEGORIES)}")
    return {"question": question, "category": category,
            "category_means": GAP_CATEGORIES[category], "why": why}


def close(*, run_id: str, recipient_set: dict, approval_record: dict | None,
          dispatch_result: dict, artifact: dict,
          transcript_artifact_id: str | None = None,
          judgment_id: str | None = None) -> dict:
    """Assemble the seven answers and close the trail. Records; performs nothing.

    `transcript_artifact_id` / `judgment_id` are what an OPERATOR supplied explicitly. When
    neither is given, they are resolved from the artifact under the names the pipeline
    actually writes. Only when both routes come up empty is the question a named gap.
    """
    answers, gaps = {}, []

    answers["which_meeting"] = recipient_set.get("meeting_number") or None
    if not answers["which_meeting"]:
        gaps.append(gap("missing", "which_meeting",
                        "the recipient set carries no meeting number"))

    transcript_artifact_id = transcript_artifact_id or resolve_id(artifact, TRANSCRIPT_KEYS)
    answers["which_transcript"] = transcript_artifact_id
    if not transcript_artifact_id:
        gaps.append(gap("missing", "which_transcript",
                        "the artifact carries no transcript id under any of "
                        f"{list(TRANSCRIPT_KEYS)} and none was supplied with --transcript-id"))

    judgment_id = judgment_id or resolve_id(artifact, AI_RUN_KEYS)
    answers["which_ai_run"] = judgment_id
    if not judgment_id:
        gaps.append(gap("missing", "which_ai_run",
                        "the artifact carries no AI/judgment run id under any of "
                        f"{list(AI_RUN_KEYS)} and none was supplied with --ai-run-id"))

    answers["which_report_version"] = artifact.get("artifact_id")
    if not answers["which_report_version"]:
        gaps.append(gap("missing", "which_report_version", "the artifact carries no id"))

    if approval_record:
        answers["who_reviewed"] = approval_record.get("reviewer")
        answers["what_was_released"] = {
            "decision": approval_record.get("decision"),
            "released": approval_record.get("releases"),
            "edits_recorded": len(approval_record.get("edits") or []),
            "decided_at": approval_record.get("decided_at"),
        }
        if not approval_record.get("reviewer"):
            gaps.append(gap("ownership", "who_reviewed",
                            "the approval record names no answerable reviewer"))
    else:
        answers["who_reviewed"] = None
        answers["what_was_released"] = None
        gaps.append(gap("missing", "who_reviewed", "no approval record could be read"))
        gaps.append(gap("missing", "what_was_released", "no approval record could be read"))

    delivered = []
    for r in dispatch_result.get("attempted", []):
        delivered.append({"channel": r["channel"], "address": r["target"],
                          "outcome": r.get("outcome"),
                          "provider_message_id": r.get("provider_message_id"),
                          "split_strategy": r.get("plan_strategy"),
                          "parts": r.get("parts")})
    answers["what_was_delivered"] = {
        "rows": delivered,
        "subject_of_each_claim": "an ADDRESS, not a person",
        "ceiling": ("`accepted` is the strongest value present — a transport answered and "
                    "took on an OPEN two-branch obligation. `delivered` is unrepresentable."),
    }

    for r in dispatch_result.get("not_attempted", []):
        gaps.append(gap(r.get("gap", "missing"), "what_was_delivered",
                        f"{r.get('channel')} -> {r.get('target')}: {r.get('why')}"))
    for r in dispatch_result.get("skipped_exactly_once", []):
        if r.get("state") == "reserved":
            gaps.append(gap("ambiguous", "what_was_delivered",
                            f"{r.get('channel')} -> {r.get('target')}: reserved with no "
                            f"settled outcome — the send may have happened"))

    gaps.append(gap("boundary", "what_was_delivered",
                    "whether any recipient READ the report is outside what this pipeline can "
                    "observe. No sending-side observation has a person as its subject."))
    gaps.append(gap("terminal", "what_was_delivered",
                    "the return path (bounces, days later) belongs to "
                    "DELIVERY_FAILURE_RETURN_PATH on a different clock; this trail closes "
                    "without it"))

    unanswered = [q for q in QUESTIONS if answers.get(q) in (None, {}, [])]
    record = {
        "run_id": run_id,
        "closed_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "questions": {q: answers.get(q) for q in QUESTIONS},
        "answered": len(QUESTIONS) - len(unanswered),
        "unanswered": unanswered,
        "gaps": gaps,
        "gap_count": len(gaps),
        "closed": True,
        "performs_nothing_it_records": True,
        "witness_note": ("this record was assembled by a member that sent nothing, approved "
                         "nothing and retried nothing — a witness that performed what it "
                         "witnesses is worthless as a witness"),
        "sequence_next": None,
        "sequence_next_note": "none is a VALUE — this composite is the pipeline's terminus",
        "honest_limit": ("the irreversible act leaves the same external trace whether the "
                         "discipline ran or not. The evidence it ran is what was NOT sent: "
                         "the artifact held for a human, the destination not tried twice, the "
                         "message split rather than truncated, the channel named rather than "
                         "silently skipped, the gap category recorded."),
    }

    os.makedirs(_root(), exist_ok=True)
    path = os.path.join(_root(), f"{run_id}_trail.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(record, f, ensure_ascii=False, indent=2)
    with open(path, encoding="utf-8") as f:
        record = json.load(f)
    record["path"] = path
    return record
