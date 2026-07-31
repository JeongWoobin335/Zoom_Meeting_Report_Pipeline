"""The durable write. ONE OWNING CONTEXT IS NOT ONE DURABLE STORE.

The composite CLOSES when member 4's settled position has been recorded — recorded, not merely
reached. A position held only in an inference context is not a record: a second process, a retry, a
new session, or the operator tomorrow finds nothing, and the composite's own closing condition would
then be unverifiable from outside the run that satisfied it.

WHERE IT LANDS. `REPORT_RENDER_DIR` is injected; its default is `<cwd>/_renders`. That default
follows the CURRENT WORKING DIRECTORY, so the same command run from two places writes to two
places — and the record the composite closes on is the one that moves. Setting the variable pins
it to one directory.

WHAT THE RECORD IS AND IS NOT. It is a record of what this run DID, including what it declined to
do. It is not a certificate: nothing in it says the document is complete, correct, or fit to send,
and a run that reported no finding is not thereby a clean run.
"""
from __future__ import annotations

import json
import os
import time


def root() -> str:
    return os.environ.get("REPORT_RENDER_DIR") or os.path.join(os.getcwd(), "_renders")


def write(*, artifact_id: str, stem: str, outcome: str, doc_state: str | None, siting: dict,
          pressures: dict, font: dict | None, embedding: dict | None,
          form_desc: dict, paths: dict, engine_reason: str | None,
          naming: dict | None = None, missing_parts: list[str] | None = None,
          vocabulary: dict | None = None) -> dict:
    """Write the run record and read it back. Returns what landed, not what was intended.

    The record takes the SAME STEM as the `.html` and the `.pdf`. Three files under three
    different names are three files nobody can associate — and the record is the only evidence
    that this stage's discipline ran at all, so it must be findable from the file a human has.
    """
    rec = {
        "composite": "format_and_render_report",
        "stage": "통합 스킬 6 — 양식 적용 · PDF 변환",
        "artifact_id": artifact_id,
        "output_stem": stem,
        "output_naming": naming,
        "rendered_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "outcome": outcome,
        "paths": paths,

        # Which expected parts the draft did NOT carry. An absent part is not an empty one, and
        # this line is the only place the difference survives once the PDF exists.
        "parts_absent_from_draft": missing_parts or [],
        "parts_absent_note": (
            "nothing was supplied for these. They were not rendered — no heading, no placeholder, "
            "no line explaining their absence — because a default is an assertion and this stage "
            "may not assert anything about a document it did not write."
        ),

        "document_state": {
            "declared": doc_state,
            "declared_absent": doc_state is None,
            "standing": (
                "a RECEIVED fact, rendered onto the page and NOT adjudicated. This stage knows "
                "what state it was handed and cannot determine whether that state is correct — "
                "that is settled by whoever holds the approval record, and this composite ends "
                "before approval. When the draft declared NO state, none was invented: `declared` "
                "is null, no status mark went on the page, and the operator was told."
            ),
            "on_transition": (
                "a rendered file does not follow the state it describes. A DRAFT → APPROVED "
                "transition implies a RE-RENDER — a second whole entry at this composite's "
                "boundary on the approval stage's clock — not an edit to this file."
            ),
        },

        "loss_question": siting,
        "layout_pressures": pressures,
        "font_selection": font,
        "self_sufficiency": embedding,
        "presentation_form": form_desc,
        "self_reference_scan": vocabulary,
        "engine_reason": engine_reason,

        "what_this_run_did_not_produce": [
            "an approval", "a delivery", "a re-composition", "a re-selected kind",
            "an enforced safety envelope",
            "a consumer for the self-sufficiency value",
            "a witness that the loss question changed anything",
        ],
        "honesty_limit": (
            "a run in which the loss question found nothing and a run in which it was never asked "
            "produce the same artifact. The evidence that this discipline ran is THIS RECORD — "
            "what was refused, what was routed through a door, and what was settled and left "
            "unconsumed — and not the PDF."
        ),
        "local_conventions_with_no_identity": [
            "PRESENTATION_FORM", "DOCUMENT_STATUS_MARK", "INTERMEDIATE_RENDER_ARTIFACT",
            "PAGE_FURNITURE", "RENDER_OUTPUT_IDENTITY", "CONTENT_STRUCTURE_PRECONDITION",
            "RENDERED_ARTIFACT_PROFILE", "RENDER_ENGINE_SELECTION_BASIS",
        ],
        "local_conventions_note": (
            "eight render-domain concepts were never minted as identities; the recorded cause is a "
            "scoring layer that does not exist, not a corpus shortage. Finding any of them named "
            "in this core is NOT evidence that an identity defines it."
        ),
    }

    out_dir = os.path.dirname(paths.get("html") or "") or root()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f"{stem}_render_record.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(rec, f, ensure_ascii=False, indent=2)
    with open(path, encoding="utf-8") as f:
        rec = json.load(f)          # read back — what landed, not what was intended
    rec["record_path"] = path
    return rec
