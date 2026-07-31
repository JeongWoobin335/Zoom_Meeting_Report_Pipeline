"""The loss question — asked BEFORE and AGAINST the render, never of the output.

Member 1 (SILENT_RENDER_LOSS) refuses one inference: *finished, therefore complete.* A zero exit
code answers **did the engine finish**, not **is everything that went in still there**. The two
questions have different subjects and the first does not bear on the second.

WHY THE OUTPUT IS RULED OUT AS A LOCATION — a category error, not a weak check.

  A page that is missing content and a page that had none LOOK IDENTICAL.

The finished PDF does not encode the difference. Inspecting it harder does not help; a better output
checker is still an output checker. So the question is asked in the only two places where it is
answerable at all:

  BEFORE  — read the stylesheet and the page setup for the rules that cause silent loss, while they
            can still be changed
  AGAINST — hold the input inventory beside the rendered HTML and check that every unit of text
            that went in is present, before anything is committed to paper

THE THREE DOCUMENTED WAYS OUTPUT IS SILENTLY INCOMPLETE, each reporting success:

    overflow: hidden / auto   content clipped on screen is LOST in print — there are no scrollbars
                              on paper, so `auto` clips exactly as `hidden` does
    url() inside @page        headless Chromium silently refuses to fetch it; the margin box
                              renders empty, with no error
    a font that failed        garbled characters, or in reported cases nothing at all

WHERE THE RISK CONCENTRATES. `unsupported_claims` and `open_questions` sit at the BACK of the
document, closest to the page boundary where clipping happens. The content most at risk of silent
loss is the content that says what the document does not know — and unlike an ordinary omission,
its loss is invisible, because an absent caveat reads as a document with no caveats.

THIS MODULE STOPS AT THE SITING AND EMITS NO VERDICT ABOUT THE DOCUMENT. It reports what it found
and where; it does not grade, does not score, and does not certify a run as clean. A run in which
nothing was reported is not thereby a run in which nothing was lost.
"""
from __future__ import annotations

import re
import unicodedata

# Rules that clip. Matched on the stylesheet BEFORE the render, while the value can still change.
_CLIPPING = [
    (re.compile(r"overflow\s*:\s*hidden", re.I),
     "`overflow: hidden` clips content on screen and LOSES it in print"),
    (re.compile(r"overflow\s*:\s*auto", re.I),
     "`overflow: auto` has the same effect on paper as `hidden` — there are no scrollbars on "
     "paper, so the content becomes unreachable rather than scrollable"),
    (re.compile(r"overflow-[xy]\s*:\s*(hidden|auto)", re.I),
     "an axis-specific overflow clip; on paper it removes content in that axis"),
    (re.compile(r"max-height\s*:[^;]*;\s*[^}]*overflow", re.I),
     "a capped height with an overflow rule — the classic clip"),
    (re.compile(r"text-overflow\s*:\s*ellipsis", re.I),
     "`text-overflow: ellipsis` truncates visibly on screen and silently on paper"),
    (re.compile(r"-webkit-line-clamp", re.I),
     "`-webkit-line-clamp` drops every line past the clamp"),
]

_PAGE_URL = re.compile(r"@page[^{]*\{[^}]*url\s*\(", re.I | re.S)


_COMMENT = re.compile(r"/\*.*?\*/", re.S)


def inspect_form(stylesheet: str) -> list[dict]:
    """BEFORE the render: read the stylesheet for the rules that cause silent loss.

    Comments are stripped first, and that is not a nicety. A stylesheet that documents why it does
    NOT set `overflow: hidden` contains the string `overflow: hidden`; scanning raw text reports the
    explanation as the defect. The first run of this module flagged its own comment — a check that
    fires on prose teaches its reader to ignore it, which is worse than no check.
    """
    stylesheet = _COMMENT.sub(" ", stylesheet)
    found = []
    for rx, why in _CLIPPING:
        for m in rx.finditer(stylesheet):
            found.append({"kind": "clipping_rule", "matched": m.group(0).strip(), "why": why})
    for m in _PAGE_URL.finditer(stylesheet):
        found.append({
            "kind": "page_url",
            "matched": m.group(0)[:60].strip(),
            "why": ("a `url()` inside an @page rule — headless Chromium SILENTLY refuses to fetch "
                    "it and the margin box renders empty, with no error"),
        })
    return found


def _norm(s: str) -> str:
    """Collapse whitespace and normalise, so a comparison is about TEXT and not about formatting.

    Rendering legitimately changes whitespace; it does not legitimately change which words are
    present. Comparing raw strings would flag every paragraph and teach the reader to ignore this.
    """
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s)).strip()


def compare_against_render(units: list[tuple[str, str]], rendered_text: str,
                           min_len: int = 12, *, flattened: bool = False) -> dict:
    """AGAINST the render: is every unit of input text present in what was laid out?

    `units` is the inventory built from the ARTIFACT (core/artifact.text_units) — the left-hand side
    of the comparison, and it is built from the source rather than from the HTML so that the two
    sides have independent origins. `rendered_text` is what the engine actually laid out.

    Units shorter than `min_len` characters are counted separately rather than compared: a short
    string matches by accident often enough that its presence would carry no information. They are
    REPORTED as unchecked, not silently passed — an unchecked unit is not a checked one.

    `flattened` SAYS THE CHECK CANNOT SEE. When the draft arrived as markdown or plain text, the
    reader could not tell one part from another and holds the whole body as ONE unit — so this
    comparison runs with a single blob on its left-hand side. It will then report `1 units checked,
    0 absent`, which reads exactly like a clean run and is nothing of the kind: one blob against
    one blob can only detect the loss of the ENTIRE document. A section clipped off the last page,
    a caveat dropped at a page boundary — the two failures this member exists to site — are both
    invisible to it.

    A check that structurally cannot see must not report a pass. So the blindness is carried in the
    result, named, and printed by the caller. This is member 1's own rule turned on this module: a
    comparison that found nothing and a comparison that could not look produce the same numbers,
    and the difference has to be written down by whoever knows it.
    """
    hay = _norm(rendered_text)
    absent, checked, skipped = [], 0, []
    for label, text in units:
        t = _norm(text)
        if not t:
            continue
        if len(t) < min_len:
            skipped.append({"unit": label, "length": len(t)})
            continue
        checked += 1
        if t not in hay:
            # Try the leading half — a unit split across a page or wrapped mid-run can lose an
            # exact whole-string match without losing content. A missing HEAD is the real signal.
            head = t[: max(min_len, len(t) // 2)]
            if head not in hay:
                absent.append({"unit": label, "length": len(t), "starts": t[:60]})
    structurally_blind = bool(flattened) or checked <= 1
    blindness = blindness_short = None
    if structurally_blind:
        blindness_short = (
            f"the left-hand side is {checked} unit(s)"
            + (" — the draft arrived unstructured and was held as one run of text"
               if flattened else "")
            + f". This check can only detect the loss of the WHOLE document, so "
              f"`{checked} checked, {len(absent)} absent` is NOT a pass. Hand this stage "
              f"통합 스킬 5's structured draft to make the question answerable."
        )
        blindness = (
            f"THIS COMPARISON COULD NOT SEE. Its left-hand side is "
            f"{checked} unit(s)"
            + (" because the draft arrived unstructured (markdown/plain) and was held as one "
               "run of text" if flattened else "")
            + ". A single blob against a single blob detects only the loss of the WHOLE document; "
              "a section clipped at a page boundary and a caveat dropped off the last page — the "
              "two losses this question exists to site — are both invisible to it. "
              f"`{checked} checked, {len(absent)} absent` here is NOT a pass and must not be read "
              "as one. To make this question answerable, hand this stage the structured draft "
              "from 통합 스킬 5 rather than a flat file."
        )

    return {
        "checked": checked,
        "absent": absent,
        "absent_count": len(absent),
        "unchecked_short_units": skipped,
        "unchecked_count": len(skipped),
        "structurally_blind": structurally_blind,
        "blindness": blindness,
        "blindness_short": blindness_short,
        "left_hand_side": "built from the draft artifact, not from the HTML",
        "note": (
            "this comparison is run AGAINST the render, not on the PDF. The finished file does not "
            "encode the difference between a page missing content and a page that had none, so no "
            "inspection of it — however thorough — answers this question."
        ),
    }


def siting(findings_before: list[dict], comparison: dict, back_of_document: list[str]) -> dict:
    """Assemble what was found and where. NO verdict about the document.

    `back_of_document` names the parts that sit closest to the page boundary — the parts whose loss
    is invisible because an absent caveat reads as a document with no caveats.
    """
    return {
        "asked": ["BEFORE the render — the stylesheet and page setup",
                  "AGAINST the render — the input inventory beside the laid-out text"],
        "not_asked_of": (
            "the produced PDF. Ruled out as a location by CATEGORY ERROR, not by weakness: a page "
            "missing content and a page that had none look identical, so a better output checker "
            "is still an output checker."
        ),
        "before_render_findings": findings_before,
        "against_render": comparison,
        # Lifted out of the comparison so that a reader of the record cannot miss it. A blind
        # check reports the same numbers as a clean one; only this line separates them.
        "against_render_could_see": not comparison.get("structurally_blind"),
        "against_render_blindness": comparison.get("blindness"),
        "positionally_at_risk": back_of_document,
        "positional_note": (
            "these parts sit at the BACK of the document, closest to the page boundary where "
            "clipping happens. The content most at risk of silent loss is the content that says "
            "what the document does not know."
        ),
        "emits_no_verdict": True,
        "honesty_limit": (
            "nothing reported here is evidence that a run was clean. A run in which no finding "
            "arose is indistinguishable, from the outside, from a run in which this question was "
            "never asked — the evidence that it was asked is the record, not the artifact."
        ),
    }
