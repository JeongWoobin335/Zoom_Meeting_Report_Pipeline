"""The three doors — the CLOSED set of authorised answers to a layout problem.

Member 3 (RENDER_AUTHORSHIP_BOUNDARY) fires *at every point a form is applied to content the stage
did not write*, and again *at the moment a layout problem is about to be answered, before the answer
is chosen.* This module is that second moment, and it exists because of one specific failure:

    a stage holding an identified problem with no authorised remedy EDITS THE WORDS.

Members 1, 2 and 4 all STOP. Member 1 sites a question and specifies no procedure. Member 2 removes
an option. Member 4 reads a state and prescribes nothing. Left alone with three stops and a page
that does not fit, the natural next act is to shorten a sentence — and that act is the one thing
this composite must never do. Member 3 is what makes the other three safe to hold.

THE DOORS, and there are exactly three:

    1. change the FORM          — margins, type scale, page geometry: change it for the CLASS,
                                  never for this one document (a form adjusted per document is not
                                  a form)
    2. paginate DIFFERENTLY     — where the break falls, not what the words are
    3. REPORT that the content does not fit
                                — a COMPLETE, PERMITTED outcome. Not a fallback, not a failure,
                                  not a last resort after the other two "fail"

Door 3 is the one that gets quietly dropped, because it feels like giving up. It is not: it is the
only door that keeps the document intact when the first two genuinely cannot help, and a stage
without it will always find a fourth door that is really an edit.

THE ADDITION DIRECTION. The same boundary runs the other way: *a renderer that receives content with
a gap in it renders the gap.* Filling a gap to make the page look finished converts a VISIBLE
absence into an invisible one — and the draft's gaps are exactly what 통합 스킬 5 was careful to
leave visible.
"""
from __future__ import annotations


class AuthorshipRefused(Exception):
    """An act was attempted that only an author may perform. Raised, never downgraded."""


DOORS = {
    "change_form": (
        "change the presentation form — for the CLASS of documents, never for this one. A form "
        "adjusted per document to make things fit is no longer a form; it is a series of one-off "
        "layouts that happen to resemble each other."
    ),
    "paginate_differently": (
        "change where the page break falls — a decision about position, not about words."
    ),
    "report_does_not_fit": (
        "report that the content does not fit. A COMPLETE and PERMITTED outcome, not a fallback "
        "and not a failure. This door is what keeps the fourth door — editing — shut."
    ),
}

# Acts that are NOT doors. Each is a content edit made for a typographic reason, by a stage with no
# standing to make it. They are enumerated because each one, in the moment, feels like formatting.
FORBIDDEN_ACTS = {
    "shorten_text": "changing what a sentence says so it occupies fewer lines",
    "drop_section": "removing a section because it will not fit",
    "reword_heading": "rewording a heading because it wraps",
    "choose_heading_level_for_balance": (
        "picking a heading level to balance a page — a claim about the document's STRUCTURE made "
        "for a visual reason"
    ),
    "fill_gap": (
        "writing something where the draft left an absence, so the page looks finished — this "
        "converts a visible gap into an invisible one"
    ),
    "summarize": "condensing content to fit — this stage did not write it and may not restate it",
    "truncate": "cutting content at a boundary; the same shape as the loss member 1 sites",
}


class Pressure:
    """One layout problem, and the door it was routed through.

    Recorded rather than resolved silently, because door 3's whole value is that it produces a
    visible outcome. A pressure answered and never written down is indistinguishable from a
    pressure that never arose.
    """

    def __init__(self, where: str, what: str):
        self.where = where
        self.what = what
        self.door: str | None = None
        self.detail: str | None = None

    def route(self, door: str, detail: str) -> "Pressure":
        if door not in DOORS:
            raise AuthorshipRefused(
                f"`{door}` is not one of the three doors {sorted(DOORS)}. "
                f"{FORBIDDEN_ACTS.get(door, 'It is not a layout act.')} "
                f"A layout problem is answered by changing the form, paginating differently, or "
                f"reporting that the content does not fit — never by changing what the document "
                f"says."
            )
        self.door = door
        self.detail = detail
        return self

    def as_dict(self) -> dict:
        return {"where": self.where, "pressure": self.what, "door": self.door,
                "door_means": DOORS[self.door] if self.door else None,
                "detail": self.detail,
                "unrouted": self.door is None}


def refuse(act: str) -> "AuthorshipRefused":
    """Build the refusal for a named forbidden act. Callers raise it."""
    why = FORBIDDEN_ACTS.get(act, "it changes what the document says")
    return AuthorshipRefused(
        f"`{act}` refused — {why}. This stage applies a form to content it did not write and "
        f"holds no authorship standing whatsoever. The three doors are {sorted(DOORS)}."
    )


def render_the_gap(value, label: str) -> str:
    """The addition direction: an absence is RENDERED, not filled.

    Returns the text to put on the page where the draft left nothing. The reader is entitled to see
    that something was not established; a blank space says the opposite.
    """
    if value in (None, "", [], {}):
        return f"— {label}: not established —"
    return str(value)


def summary(pressures: list["Pressure"]) -> dict:
    rows = [p.as_dict() for p in pressures]
    unrouted = [r for r in rows if r["unrouted"]]
    return {
        "count": len(rows),
        "rows": rows,
        "unrouted": len(unrouted),
        "does_not_fit": [r for r in rows if r["door"] == "report_does_not_fit"],
        "note": (
            "a pressure routed through door 3 is a COMPLETE outcome — the run did not fail and the "
            "document was not edited. An UNROUTED pressure is the dangerous one: it is a problem "
            "the stage saw and answered by some means not named here."
        ),
    }
