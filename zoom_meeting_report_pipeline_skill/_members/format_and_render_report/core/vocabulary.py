"""Does the handed document talk about ITSELF? A mechanical scan, reported and never repaired.

WHY THIS EXISTS. A delivered 7-page PDF was a record of the machinery's own reasoning rather than a
document: it carried `schema EDUCATION_MATERIAL_SCHEMA · education_material.v1`, `evidence:
seg_00009, seg_00010 · support_type: direct`, and a five-line paragraph explaining that a field
could not be filled. The operator's verdict was *"어쩌라고요 이거 알아서 뭐하는데요 읽는 사람이"*.

The upstream stage's instructions were then rewritten to forbid all of it. But that stage is
REASONING — it has no code, so its rule is prose telling a model what to do, and the failure that
produced the PDF was a model reading prose the wrong way. **A prose rule cannot check itself.** This
module is the cheap half of the check: no judgement, no model, nothing to misread.

WHAT IT IS NOT. It does not decide whether the document is good, does not block the render, and does
NOT edit one character. `RENDER_AUTHORSHIP_BOUNDARY` denies this stage any authorship standing, and
a scan that quietly stripped a term would be exactly that act. It measures and reports; the operator
decides whether to re-run the composing stage or ship it.

A LOCAL CONVENTION WITH NO IDENTITY BEHIND IT, like the presentation form. Nothing in the vault
vouches for this word list.

THE FALSE-POSITIVE RULE, learned the hard way in this same package: the first version of the
stylesheet check matched its own explanatory comment and reported the explanation as the defect. A
check that fires on innocent text teaches its reader to ignore it, which is worse than no check. So
this module never matches a BARE common word. `schema`, `confidence`, `standing`, `state` and
`evidence` are ordinary words that a development draft or a teaching document may legitimately use —
a draft about a database has every right to the word schema. What is matched is the INTERNAL
NOTATION those words appear in and nothing else: a snake_case field label, an id with our own
prefix, a number bolted to a word. That is why the patterns look narrow. They are narrow on purpose.
"""
from __future__ import annotations

import re

# CERTAIN — notation that only this pipeline writes. A document containing one of these is quoting
# our machinery, not its own subject.
CERTAIN: list[tuple[str, re.Pattern, str]] = [
    ("unit id", re.compile(r"\bseg_\d{3,}\b"),
     "an internal transcript unit id. A reader cannot go to it; a timestamp they can"),
    ("artifact id", re.compile(r"\b(ta|rpt|jset|trn|art|pc|ev)_[0-9a-f]{6,}\b"),
     "an internal artifact id"),
    ("field label", re.compile(
        r"\b(support_type|schema_version|workflow_state|composed_at|redaction_state|"
        r"consent_linkage|source_transcript|source_run|redacted_units|retained_units|"
        r"unsupported_claims|open_questions|evidence_index|inference_level|review_status|"
        r"segment_ids|time_range_ms|artifact_id|judgment_id|declared_state)\b"),
     "a snake_case field label out of our own schema, printed where a reader is reading"),
    ("schema name", re.compile(
        r"\b[A-Z][A-Z_]{6,}_(SCHEMA|RECORD|DRAFT|POLICY|MODEL|MAP|STATE|CLAIM)\b"),
     "an internal skill or schema name"),
    ("version literal", re.compile(
        r"\b(meeting_report|education_material|development_draft)\.v\d+\b"),
     "a schema version literal"),
    ("scored confidence", re.compile(r"\bconfidence\s*[:=]?\s*0\.\d+"),
     "a numeric confidence. It is a warrant on OUR assertion, not a fact about the subject"),
    ("evidence pointer", re.compile(r"\bevidence\s*:\s*seg_"),
     "an evidence pointer in unit-id form"),
]

# LIKELY — sentence shapes that announce what our form wanted and did not get. Narrower than the
# words alone: each requires the phrasing that only appears when the document explains itself.
LIKELY: list[tuple[str, re.Pattern, str]] = [
    ("could-not-fill notice", re.compile(
        r"채워지지\s*않음|근거\s*불가|기입할\s*수\s*없|could not be filled|not established —"),
     "a notice that a field could not be filled. The reader did not ask what our form wanted"),
    ("exclusion notice", re.compile(
        r"sections에서\s*제외|unsupported_claims로\s*옮|경고가\s*아니라\s*제외|"
        r"excluded from the sections|moved to unsupported"),
     "an explanation of our own exclusion machinery"),
    ("standing declaration", re.compile(
        r"아무것도\s*공식화하지\s*않|standing\s*:\s*|무효화\s*근거는"),
     "a declaration about the document's standing, in our vocabulary"),
    ("process narration", re.compile(
        r"교육\s*구조로서\s*작성|이 문서는 .{0,20}기록이 아니다|링크는 조립|"
        r"조립 그 자체로 수행|이 스테이지|이 컴포지트|통합\s*스킬\s*\d"),
     "a sentence about how the document was made"),
]


def scan(text: str) -> dict:
    """Measure. Returns findings; asserts nothing about the document's worth."""
    findings = []
    for tier, table in (("certain", CERTAIN), ("likely", LIKELY)):
        for name, rx, why in table:
            hits = list(rx.finditer(text))
            if not hits:
                continue
            m = hits[0]
            start = max(0, m.start() - 45)
            findings.append({
                "tier": tier,
                "kind": name,
                "count": len(hits),
                "why": why,
                "first_sample": re.sub(r"\s+", " ", text[start:m.end() + 45]).strip(),
            })
    certain = sum(f["count"] for f in findings if f["tier"] == "certain")
    likely = sum(f["count"] for f in findings if f["tier"] == "likely")
    return {
        "findings": findings,
        "certain_hits": certain,
        "likely_hits": likely,
        "clean": not findings,
        "measured": (
            "the text the composing stage handed over, BEFORE the render — the only place this is "
            "answerable while it can still be changed"
        ),
        "standing": (
            "a LOCAL CONVENTION of this deployment; no identity vouches for the word list. It "
            "MEASURES and REPORTS. It does not block the render, does not grade the document, and "
            "edits nothing — this stage holds no authorship standing, and a scan that stripped a "
            "term would be exercising one it does not have."
        ),
        "what_a_clean_result_means": (
            "that none of these NOTATIONS is present. It is not evidence that the document reads "
            "well, and a document can be unreadable without containing one of them."
        ),
        "false_positive_note": (
            "bare words are never matched — a development draft may legitimately discuss a schema, "
            "and a teaching document may legitimately use the word confidence. Only the internal "
            "notation is matched. A finding that IS a false positive should be reported, because a "
            "check that cries wolf is worse than no check."
        ),
    }


def lines(result: dict) -> list[str]:
    """What the operator is told. A DECISION — re-run the composing stage, or ship it."""
    if result["clean"]:
        return []
    out = ["THE DOCUMENT TALKS ABOUT ITSELF — the reader did not ask for any of this."]
    for f in result["findings"]:
        mark = "  " if f["tier"] == "certain" else "  ~"
        out.append(f"{mark}{f['kind']} ×{f['count']} — {f['why']}")
        out.append(f"      {f['first_sample'][:110]}")
    out.append("  This was RENDERED AS GIVEN — nothing was removed; this stage may not edit the")
    out.append("  document. Re-run the composing stage, or accept it. `~` marks the softer tier,")
    out.append("  which can misfire on a document whose own subject is this vocabulary.")
    return out
