"""The presentation form — A LOCAL INVENTION, and written as one.

NOTHING IN THE VAULT VOUCHES FOR THIS FILE. `PRESENTATION_FORM`, `PAGE_FURNITURE` and
`DOCUMENT_STATUS_MARK` were never minted as identities: a full identity cycle was re-run against
three targeted documents specifically to settle them and MEASURED 0 of 4 new candidates settling.
The recorded cause is a scoring layer that does not exist, not a shortage of source material.

So this is a convention THIS DEPLOYMENT writes down for itself. It is not documented practice, not a
standard, and not a deferred member. A reader who finds a form or a status mark named here must not
conclude that an identity defines either. It is written down so that it is at least written down.

WHAT A FORM IS, under this convention:

  - a NAMED, REUSABLE commitment that outlives any one document
  - separable from content — the test is whether the design can change without touching the words
  - the SAME across every document of its class; that sameness is the entire value, so this form is
    NOT adjusted per document to make something fit (that pressure goes to core/pressure.py)
  - versioned, because changing it changes every document rendered afterwards

WHAT A FORM IS NOT:

  - it does not fix which SECTIONS a document has — that belongs to the document's kind and was
    settled by 통합 스킬 4 and 5 before this stage was entered. A form that names required sections
    has stopped being a form and become a schema.
  - it does not decide the document's STATUS. It provides the place on the page where a status mark
    goes; what the mark says is settled by whoever holds the approval record.
  - it does not certify anything about the content. A form correctly applied to content that was
    clipped is still a correctly applied form.

MEASURES: the documented business-document conventions, and they are conventions with reasons, not
constants — 1 inch margins; body text at a size that puts the text column in the 50–75 character
band (66 the stated optimum); line spacing 1.5×; left-aligned with a ragged right edge, because full
justification produces uneven word spacing. Those measures were written for Latin text; NO
equivalent measure for Hangul was found, and that absence is recorded rather than papered over with
a number.

TWO CSS RULES THAT ARE NOT STYLE CHOICES — they are the difference between a page that is complete
and a page that only looks complete:

    overflow: visible        content that overflows its container is CLIPPED on screen and LOST in
                             print. There are no scrollbars on paper, so `overflow: auto` has the
                             same effect as `hidden`: the content becomes unreachable rather than
                             scrollable. Nothing reports it. This form never sets either value, and
                             core/losscheck.py reads the stylesheet back to confirm it.

    no url() in @page        headless Chromium SILENTLY refuses to fetch resources referenced from
                             inside an `@page` rule. A logo placed in a margin box that way renders
                             as nothing, with no error. Page furniture here goes through the print
                             protocol's own header/footer templates instead — which is also the only
                             way to number pages, since `counter(page)` is unusable in headless mode.
"""
from __future__ import annotations

import html as _html

from . import breaking

FORM_NAME = "vault_report_form"
FORM_VERSION = "1"

# The status marks this deployment recognises. What the mark SAYS is a received fact from the draft;
# this table only says how each is rendered. `draft` is the conservative default: an unmarked
# document read as approved would be this stage asserting an approval nobody gave.
STATUS_MARKS = {
    "draft": ("DRAFT", "#b45309"),
    "for_review": ("FOR REVIEW", "#b45309"),
    "approved": ("APPROVED", "#15803d"),
    "final": ("FINAL", "#15803d"),
    "superseded": ("SUPERSEDED", "#b91c1c"),
    "obsolete": ("OBSOLETE — FOR REFERENCE ONLY", "#b91c1c"),
}


def mark_for(state: str) -> tuple[str, str]:
    """The visible mark for a declared state. An UNKNOWN state is shown AS ITSELF, uppercased.

    Not mapped onto a known one and not silently dropped: a state this deployment does not
    recognise is still the state the document declares, and hiding it would leave the page making
    no claim at all.
    """
    return STATUS_MARKS.get(str(state).strip().lower(), (str(state).upper(), "#57534e"))


def stylesheet(font_family: str, break_setting: dict | None = None) -> str:
    """The form, as CSS. One string, versioned, applied whole."""
    return f"""/* {FORM_NAME} v{FORM_VERSION} — a LOCAL CONVENTION; no identity vouches for it */
@page {{
  size: A4;
  margin: 25.4mm;            /* 1 inch, the documented business-document standard */
  /* NO url() here — headless Chromium silently refuses to fetch @page resources.
     Page furniture and page numbers go through the print protocol's header/footer
     templates, because counter(page) is unusable in headless mode. */
}}

html, body {{ overflow: visible; }}   /* never hidden, never auto — see the module docstring */

body {{
  font-family: {font_family};
  font-size: 11pt;
  line-height: 1.5;
  text-align: left;          /* ragged right; full justification spaces words unevenly */
  color: #1c1917;
{breaking.css(break_setting)}
}}

h1, h2, h3 {{ line-height: 1.3; margin: 1.2em 0 0.5em; break-after: avoid; }}
h1 {{ font-size: 18pt; }}
h2 {{ font-size: 14pt; }}
h3 {{ font-size: 12pt; }}

p, li {{ orphans: 2; widows: 2; }}    /* minimum lines left at a page bottom / top */

/* Tables scroll on screen and CANNOT on paper. `overflow: visible` and a repeating header row
   are what keep a long table readable across a page break instead of clipped at one. */
table {{ width: 100%; border-collapse: collapse; overflow: visible; margin: 1em 0; }}
thead {{ display: table-header-group; }}
th, td {{ border: 1px solid #d6d3d1; padding: 6px 8px; text-align: left; vertical-align: top; }}

pre, code {{ white-space: pre-wrap; overflow: visible; }}   /* wrap rather than clip */

/* THE OPENING BLOCK. Form, and only form: it holds a place for the document's title, its date and
   time, its participants and its one-paragraph summary — and it fills each place ONLY when the
   artifact carried that fact. A place with nothing to put in it is not rendered at all: no
   heading, no label, and above all no sentence explaining that something was absent, which would
   be this stage writing a line the document does not contain.

   THERE IS NO LOGO AND NO BRAND MARK, and no slot for one. The reference document shown to this
   deployment carried a company banner; nothing here reproduces it. A brand string on a page is an
   assertion about who stands behind the document, and this stage has no standing to make it — and
   separately, a logo in a print margin is the exact `url()`-inside-`@page` that headless Chromium
   silently declines to fetch. */
.cover {{ border-bottom: 2px solid #1c1917; padding-bottom: 6mm; margin-bottom: 9mm; }}
.cover h1 {{ margin: 0 0 0.45em; break-after: avoid; }}
.cover .meta {{ margin: 0.15em 0; font-size: 10pt; color: #44403c; }}
.cover .meta .label {{ display: inline-block; min-width: 6.5em; color: #78716c; }}
.cover .summary {{ margin: 0.9em 0 0; }}
.cover .status {{ margin: 0.9em 0 0; }}

.section {{ break-inside: auto; }}

/* The parts that say what the document does NOT know. They sit at the BACK, which is closest to
   the page boundary where clipping happens, so they are given a page of their own rather than
   whatever space is left over. They are not decoration and they are not an appendix. */
.not-established {{ break-before: page; }}
.not-established h2 {{ color: #b45309; }}
.gap {{ color: #78716c; font-style: italic; }}

.status-mark {{
  display: inline-block; padding: 2px 10px; border: 2px solid; border-radius: 3px;
  font-weight: 700; letter-spacing: 0.08em; font-size: 10pt;
}}
"""


def header_template(title: str) -> str:
    """Running header. Supplied to the print protocol, NOT to CSS — see the module docstring."""
    return (
        '<div style="font-size:8pt;color:#78716c;width:100%;padding:0 12mm;'
        'font-family:sans-serif;">'
        f'<span>{_html.escape(title)}</span></div>'
    )


def footer_template(state_label: str) -> str:
    """Running footer with the page number and the document's declared state.

    `pageNumber` / `totalPages` are the print protocol's own tokens. This is the working path for
    page numbering; `counter(page)` is not available in headless mode.
    """
    return (
        '<div style="font-size:8pt;color:#78716c;width:100%;padding:0 12mm;'
        'font-family:sans-serif;display:flex;justify-content:space-between;">'
        f'<span>{_html.escape(state_label)}</span>'
        '<span class="pageNumber"></span> / <span class="totalPages"></span>'
        '</div>'
    )


def describe() -> dict:
    """What this form commits to — reported so a run record can carry it."""
    return {
        "form": FORM_NAME,
        "version": FORM_VERSION,
        "standing": (
            "a LOCAL CONVENTION of this deployment. PRESENTATION_FORM, PAGE_FURNITURE and "
            "DOCUMENT_STATUS_MARK were never minted as identities; nothing in the vault vouches "
            "for this form, and finding it named here is not evidence that an identity defines it."
        ),
        "fixes": ["page size and margins", "type scale and line spacing", "alignment",
                  "table setting", "running header and footer", "where the status mark goes",
                  "the opening block's shape — title, date/time, participants, summary"],
        "does_not_fix": [
            "which sections the document has — settled by the document's kind, upstream",
            "what the status mark SAYS — settled by whoever holds the approval record",
            "whether the content survived rendering — a correctly applied form says nothing "
            "about that",
            "which of the opening block's places are filled — each is filled only if the artifact "
            "carried that fact, and an empty place is not rendered",
        ],
        "carries_no_brand": (
            "there is no logo, no brand name and no slot for either. A brand string asserts who "
            "stands behind a document, which this stage has no standing to assert."
        ),
        "measures_note": (
            "the 50–75 character line-length band and the 1-inch margin come from Latin-text "
            "business-document practice. NO equivalent measure for Hangul was found in the "
            "corpus, and none is invented here."
        ),
        "per_document_adjustment": (
            "REFUSED. A form adjusted per document to make content fit is not a form. That "
            "pressure goes to the three doors."
        ),
    }
