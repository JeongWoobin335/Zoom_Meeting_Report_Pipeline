"""Member 4's axis — where the produced file sits on ONE self-sufficiency property.

READ, NOT DIAGNOSED. None of the positions is a fault:

    embedded                the glyph program is in the file; the file draws itself anywhere
    embedded subset         the glyphs actually used are in the file, under a custom name
                            (`ABCDEF+Name`) — a SUCCESS mode, whose cost is whose typeface the file
                            carries
    referenced              the font is named, not carried; what draws depends on where it is
                            opened
    type3 glyph procedures  each glyph is a little content stream carried in the file and drawn by
                            the viewer like any other marks — no font program, no font name. The
                            outlines ARE in the file, so it draws itself anywhere; what it does not
                            carry is a typeface IDENTITY, and its text is drawn rather than set

`referenced` is a REQUEST, not a defect. A referenced file renders perfectly on the machine that
produced it — which is exactly why the preview is not an answer to this question. *"The preview
looked fine"* is a claim about a rendering; the question is about the file.

THE FOURTH POSITION, AND WHY IT HAD TO BE NAMED.

This module read `/BaseFont` and `/FontFile*` and nothing else. A Type3 font presents NEITHER: its
glyphs live in `/CharProcs`, its name is usually absent, and there is no font program to point at.
So on a real delivered file — Korean text drawn with DOZENS of unnamed Type3 fonts per page, and
one incidental `CAAAAA+ArialMT` subset for the page furniture — this module saw the one Latin
subset, matched its rule, and reported the whole document as `embedded_subset`. That was simply
false: nothing about the Korean text on those pages was an embedded subset of anything.

The failure was not the rule. It was that a three-value model was asked about a file whose state
was not one of the three, and a model with no room for the answer returns the nearest one it has.
So the position is named, defined in the same voice as the other three, and — this is the whole
discipline of this member — NOT GRADED. Type3 is genuinely self-sufficient: the outlines are in the
file and it renders anywhere. It is a state, like the rest. That it also produces a much larger
file and text a reader's tooling cannot always search is a CONSEQUENCE, recorded as one, and not a
verdict this member is entitled to reach.

A FILE MAY HOLD MORE THAN ONE KIND AT ONCE, and the delivered one did. Where that happens the mix
is reported as a mix (`position: "mixed"`, with every position present listed), because naming one
of them as *the* position is the same error one layer up.

STANDING: `type3_glyph_procedures` and `mixed` are this deployment's LOCAL EXTENSION of the axis.
FONT_EMBEDDING_STATE names three positions; nothing in the vault vouches for a fourth. It is
written here because the file's actual state has to be sayable, and it is marked as local so that
nobody reads it as the member's own.

HOW IT IS READ. Straight out of the PDF's own structure — no library, no parsing of the whole file:

    /FontFile /FontFile2 /FontFile3   present => a glyph program IS in the file
    ABCDEF+Name                        a six-letter tag before `+` => a SUBSET
    /Subtype /Type3 + /CharProcs       glyphs carried as content streams
    /Type0 + /Identity-H               a CID font, the structure CJK requires
"""
from __future__ import annotations

import re

POSITIONS = {
    "embedded": "the glyph program is carried in the file; it draws itself anywhere",
    "embedded_subset": ("the glyphs actually used are carried, under a custom name — a SUCCESS "
                        "mode whose cost is whose version of the typeface the file carries"),
    "referenced": ("the font is named but not carried; what draws depends on where the file is "
                   "opened. A REQUEST, not a defect"),
    "type3_glyph_procedures": (
        "the glyphs are carried as drawing procedures rather than as a font program — the outlines "
        "ARE in the file and it draws itself anywhere, but it carries no typeface identity and its "
        "text is drawn rather than set. Self-sufficient, and NOT a fault"
    ),
    "mixed": ("the file holds more than one kind at once — every position present is listed, "
              "because naming one of them as THE position would be a claim the file does not make"),
    "no_text_font": "the file names no text font at all",
}

# Positions this deployment added to the member's three. Marked so a reader of the record cannot
# mistake a local extension for the member's own vocabulary.
LOCAL_EXTENSIONS = ("type3_glyph_procedures", "mixed")

_BASEFONT = re.compile(rb"/BaseFont\s*/([#\w+\-,.]+)")
_SUBSET_TAG = re.compile(r"^[A-Z]{6}\+")
_TYPE3 = re.compile(rb"/Subtype\s*/Type3\b")
_CHARPROCS = re.compile(rb"/CharProcs\b")


def settle(pdf_path: str) -> dict:
    """Settle the produced file's position. A STATE, read from the artifact's own metadata."""
    with open(pdf_path, "rb") as f:
        raw = f.read()

    names = [m.group(1).decode("latin-1", "replace") for m in _BASEFONT.finditer(raw)]
    distinct = sorted(set(names))
    programs = sum(raw.count(k) for k in (b"/FontFile2", b"/FontFile3"))
    programs += max(0, raw.count(b"/FontFile") - programs)  # /FontFile also matches the longer keys
    subset_tagged = [n for n in distinct if _SUBSET_TAG.match(n)]
    named_whole = [n for n in distinct if not _SUBSET_TAG.match(n)]

    type3_fonts = len(_TYPE3.findall(raw))
    charprocs = len(_CHARPROCS.findall(raw))

    # Each position is established INDEPENDENTLY, from its own evidence. Nothing here decides
    # between them by precedence, because the file is entitled to be in several at once.
    present: list[str] = []
    if type3_fonts:
        present.append("type3_glyph_procedures")
    if programs and subset_tagged:
        present.append("embedded_subset")
    if programs and named_whole:
        present.append("embedded")
    if not programs and named_whole:
        present.append("referenced")

    if not present and not distinct and not type3_fonts:
        position, present = "no_text_font", ["no_text_font"]
    elif not present:
        # Names, but no program and no Type3 procedures.
        position, present = "referenced", ["referenced"]
    elif len(present) == 1:
        position = present[0]
    else:
        position = "mixed"

    if position == "mixed":
        means = ("more than one kind is present in this one file — "
                 + "; ".join(f"{p}: {POSITIONS[p]}" for p in present))
    else:
        means = POSITIONS[position]

    return {
        "position": position,
        "position_means": means,
        "positions_present": present,
        "mix": ([{"position": p, "means": POSITIONS[p]} for p in present]
                if position == "mixed" else None),
        "local_extension": [p for p in present if p in LOCAL_EXTENSIONS] or None,
        "local_extension_note": (
            "FONT_EMBEDDING_STATE names three positions. `type3_glyph_procedures` and `mixed` are "
            "this deployment's local extension of the same axis, in the same voice and under the "
            "same rule — a STATE, never a fault. Nothing in the vault vouches for them; they are "
            "here because a file whose state is not one of the three must still be sayable, and "
            "reporting it as the nearest of the three is a false statement about the file."
        ),
        "fonts": distinct,
        "subset_tagged": subset_tagged,
        "glyph_programs_present": programs,
        "type3_fonts": type3_fonts,
        "type3_charprocs": charprocs,
        "type3_note": (
            "Type3 glyphs are drawing procedures carried in the file. The text renders anywhere "
            "and needs nothing installed — and it carries no typeface identity, is usually much "
            "larger on disk, and is not always searchable or extractable by a reader's tooling. "
            "Those are CONSEQUENCES, recorded as consequences. This member reads a state and "
            "grades none."
        ) if type3_fonts else None,
        "cid_type0": raw.count(b"/Type0"),
        "identity_h": raw.count(b"/Identity-H"),
        "read_from": "the produced file's own font dictionaries",
        "not_read_from": (
            "the preview. A referenced file renders perfectly on the machine that produced it, so "
            "'the preview looked fine' is a claim about a rendering and not an answer to this "
            "question."
        ),
        "is_not": [
            "a pass or a fail — none of the positions is a defect",
            "a coverage check — whether the font can DRAW this document's characters is a "
            "different question, asked before the render in core/fonts.py",
            "a detection, and no claim that anything was lost",
        ],
        "unconsumed": True,
        "unconsumed_note": (
            "this value has no reader. Recorded at seven grains of this composite's authoring and "
            "carried unrepaired at each; no consumer is invented here. It is settled, written "
            "down, and left."
        ),
    }
