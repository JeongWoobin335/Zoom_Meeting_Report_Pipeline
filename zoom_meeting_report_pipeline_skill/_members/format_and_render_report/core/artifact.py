"""Read 통합 스킬 5's filled draft report artifact — WHOLE, or not at all.

The composite's interface says it plainly: *"A context that saw a truncated draft could not run
member 1's discipline at all."* Member 1 asks whether everything that went in came out; a reader
that silently dropped part of the input has destroyed the question before it was asked.

So this module has NO partial-read path, NO field-subset path, and NO "best effort" path. It either
returns the whole artifact or raises.

WHAT THE ARTIFACT CARRIES, and why each piece is load-bearing here:

    sections           the filled content, every claim bound back to a transcript unit
    unsupported_claims claims whose evidence was empty — EXCLUDED from the sections, not flagged
                       inside them, so they are a SEPARATE part of the document and not a marker
    open_questions     unresolved matters, which may NOT be emptied by promotion
    state              'draft', set and not implied, standing as official of nothing

The last three sit at the BACK of the document, which is where a page boundary clips. That is not
an aside: it means the content most at risk of silent loss is the content that says what the
document does not know.

AN ABSENT PART IS NOT AN EMPTY PART, AND THIS MODULE MAY NOT CONVERT ONE INTO THE OTHER.

That rule was written here from the start and this module broke it anyway. The markdown/plain path
built its document with `"unsupported_claims": []` and `"open_questions": []` — keys nothing had
read, holding lists nothing had counted. `missing_parts()` then found nothing missing, because the
keys were there; the renderer found empty lists and printed *"— unsupported claims: none recorded
—"*; and a delivered PDF told its reader, on its own last page, that the document knew of no gaps.
The document had six unsupported claims and three open questions.

Nothing downstream could catch it, because after the invention there was no difference left to
catch: an invented empty list and a genuine empty list are the same bytes. The only place the fact
survives is HERE, at the read, and the only way to keep it is to NOT PUT THE KEY IN. So:

    a part that was READ           -> the key is present, holding whatever was read (empty included)
    a part that was NOT READ       -> THE KEY IS ABSENT, and every reader downstream sees that

No default, no `setdefault`, no `or []`, no "conservative" placeholder. A default is an assertion,
and this module is not entitled to make assertions about a document it did not write.
"""
from __future__ import annotations

import json
import os
import unicodedata

from . import naming


class DraftUnreadable(Exception):
    """The draft could not be read WHOLE. Never downgraded to a partial read."""


# The parts a filled draft is expected to carry. Absence is reported, never invented.
EXPECTED_PARTS = ("kind", "sections", "unsupported_claims", "open_questions", "state")

# Where a one-paragraph summary and the participant list may be carried, for the opening block.
# Read like every other part: present if carried, absent otherwise, never defaulted.
# The spellings a declared state may arrive under. `state` is canonical; the others are what the
# composing stage has actually been observed to write. See `declared_state` for why a synonym is
# tolerated and a default still is not.
STATE_FIELDS = ("state", "declared_state", "workflow_state", "document_state")

SUMMARY_FIELDS = ("summary", "executive_summary", "abstract", "overview", "one_paragraph_summary")
PARTICIPANT_FIELDS = ("participants", "attendees", "speakers", "present", "members")


def load(path: str) -> dict:
    """Read the draft artifact whole.

    `utf-8-sig` rather than `utf-8`: this file comes from OUTSIDE this package and Windows tooling
    routinely writes a UTF-8 BOM. `utf-8-sig` reads both, so a byte-order mark is not a reason to
    refuse a draft — the same fix 통합 스킬 7+8 needed.
    """
    if not os.path.isfile(path):
        raise DraftUnreadable(f"no draft artifact at {path}")
    try:
        with open(path, encoding="utf-8-sig") as f:
            raw = f.read()
    except OSError as e:
        raise DraftUnreadable(f"{path} could not be read: {e}") from e
    if not raw.strip():
        raise DraftUnreadable(f"{path} is empty — an empty file is not an empty document")

    if path.lower().endswith(".json"):
        try:
            doc = json.loads(raw)
        except json.JSONDecodeError as e:
            raise DraftUnreadable(f"{path} is not readable JSON: {e}") from e
        if not isinstance(doc, dict):
            raise DraftUnreadable(f"{path} holds {type(doc).__name__}, not a report object")
    else:
        # A markdown/plain draft. One text unit, the whole body, and NOT ONE KEY THIS READER DID
        # NOT READ. It does not parse headings into sections, because guessing a section boundary
        # would be this stage deciding what the document's parts are — 통합 스킬 5's job. And it
        # does not supply `kind`, `state`, `unsupported_claims` or `open_questions`: nothing in a
        # plain file said anything about them, so they are ABSENT, which is what they are.
        doc = {
            "sections": [{"heading": None, "body": raw}],
            "_unparsed": True,
            "_flattened": True,     # the whole body is ONE unit — see `is_flattened`
        }

    if doc.get("artifact_id"):
        doc["_artifact_id_source"] = "read from the draft"
    else:
        # Not a document part: an internal handle this run needs to refer to the input at all.
        # Derived, and SAID to be derived, so nothing downstream reads it as the draft's own id.
        doc["artifact_id"] = os.path.basename(path)
        doc["_artifact_id_source"] = "DERIVED from the file name — the draft carried none"
    doc["_source_path"] = os.path.abspath(path)
    doc["_source_bytes"] = len(raw.encode("utf-8"))
    return doc


def is_flattened(doc: dict) -> bool:
    """Whether this reader could see the document's PARTS, or only its bytes.

    A markdown/plain draft arrives as one run of text. Nothing here can tell a section from a
    heading from an open question inside it without guessing, so it is held as ONE unit — which is
    honest about the read and DEVASTATING for the loss question downstream, whose left-hand side is
    then a single blob. See core/losscheck.py: a comparison with one unit on the left is not a
    comparison, and it must say so rather than report a pass.
    """
    return bool(doc.get("_flattened"))


def missing_parts(doc: dict) -> list[str]:
    """Which expected parts are absent. Reported as an absence; NOTHING is filled in.

    An absent `open_questions` and an empty `open_questions` are different facts and are kept
    different: the first says the draft did not carry the part, the second says it carried it
    empty. Collapsing them would let a missing part read as a resolved one.

    `state` is answered through `declared_state`, which accepts the several spellings the composing
    stage has been seen to write. Testing the canonical key alone would report a document that
    DECLARED its state as declaring none — which is what a rehearsal actually produced, and which
    put a stateless page in front of a reader.
    """
    out = []
    for k in EXPECTED_PARTS:
        if k == "state":
            if declared_state(doc) is None:
                out.append(k)
        elif k not in doc:
            out.append(k)
    return out


def declared_state(doc: dict) -> str | None:
    """The state the draft DECLARES, or None when it declares none.

    A received fact, rendered and NOT adjudicated: this stage knows what state it was handed and
    cannot determine whether that state is correct — that is settled by whoever holds the approval
    record, and this composite ends before approval.

    THIS USED TO DEFAULT TO 'draft', and the defence was that 'draft' is the conservative
    direction. It is the same fabrication as the empty `open_questions` list, in a costume: a
    document that declared no state would come back from this stage carrying a DRAFT mark it never
    declared, and no reader of the page could tell the difference between a state the document
    asserted and one this renderer supplied. A mark is a claim. This stage may render a received
    claim; it may not make one. When no state was received, None is returned, `missing_parts`
    reports `state`, no mark goes on the page, and the operator is told — they can pass `--state`,
    which is a state GIVEN rather than invented.

    SEVERAL SPELLINGS ARE ACCEPTED, and that is not laxity. A rehearsal against a real composed
    draft found 통합 스킬 5 writing `declared_state` while this reader looked only for `state`, so a
    document that DID declare draft came through as declaring nothing and went to the page with no
    mark. Reading one spelling and calling the fact absent is the same error as inventing it, in
    the opposite direction: both put something on the page that the document did not say.

    What is NOT relaxed: if none of the spellings is present, the answer is still None. Tolerating
    a synonym is not the same as supplying a default.
    """
    for key in STATE_FIELDS:
        s = doc.get(key)
        if isinstance(s, str) and s.strip():
            return s.strip()
    return None


def cover_facts(doc: dict, given_title: str | None = None) -> dict:
    """The facts an opening block may carry — ONLY those the artifact actually carries.

    Every key in the returned dict was READ. A part the artifact does not carry is not in here,
    which is what lets the renderer print nothing for it rather than print a heading with an
    explanation of its own absence underneath. That explanation is Defect 1 wearing a different
    costume, and it is refused in the same words.
    """
    facts: dict = {}

    title, title_field = naming.document_title(doc, given_title)
    if title:
        facts["title"] = title
        facts["title_source"] = title_field

    moment, moment_field, has_time = naming.meeting_moment(doc)
    if moment is not None:
        facts["datetime_text"] = moment.strftime("%Y-%m-%d %H:%M" if has_time else "%Y-%m-%d")
        facts["datetime_source"] = moment_field

    for key in PARTICIPANT_FIELDS:
        v = doc.get(key)
        if isinstance(v, (list, tuple)) and v:
            facts["participants"] = [_person(p) for p in v]
            facts["participants_source"] = key
            break
        if isinstance(v, str) and v.strip():
            facts["participants"] = [v.strip()]
            facts["participants_source"] = key
            break

    for key in SUMMARY_FIELDS:
        v = doc.get(key)
        if isinstance(v, str) and v.strip():
            facts["summary"] = v.strip()
            facts["summary_source"] = key
            break
        if isinstance(v, (list, tuple)) and v and all(isinstance(x, str) for x in v):
            facts["summary"] = "\n\n".join(x.strip() for x in v if x.strip())
            facts["summary_source"] = key
            break

    return facts


def _person(p) -> str:
    """A participant as the artifact wrote them. Nothing is composed, reordered or titled."""
    if isinstance(p, dict):
        for key in ("name", "display_name", "full_name", "user_name", "speaker", "label", "email"):
            if p.get(key):
                return str(p[key])
        return json.dumps(p, ensure_ascii=False)
    return str(p)


def text_units(doc: dict) -> list[tuple[str, str]]:
    """Every piece of text in the draft, as (part_label, text).

    This is the inventory member 1's question is asked AGAINST — what went in, enumerated before
    anything is rendered, so that the comparison has a left-hand side. Built from the artifact and
    never from the HTML.
    """
    out: list[tuple[str, str]] = []

    # The opening block's facts are laid out on the page like any other text, so they belong in the
    # inventory the loss question is asked against. Only what was READ appears — cover_facts is
    # called without the operator's --title, because a title the operator typed is not draft
    # content and its presence on the page is not evidence about the draft.
    cover = cover_facts(doc)
    if cover.get("title"):
        out.append(("title", cover["title"]))
    if cover.get("summary"):
        out.append(("summary", cover["summary"]))
    for i, person in enumerate(cover.get("participants") or []):
        out.append((f"participants[{i}]", person))

    for i, sec in enumerate(doc.get("sections") or []):
        if isinstance(sec, dict):
            if sec.get("heading"):
                out.append((f"sections[{i}].heading", str(sec["heading"])))
            for key in ("body", "content", "text", "markdown"):
                if sec.get(key):
                    out.append((f"sections[{i}].{key}", str(sec[key])))
                    break
        elif sec:
            out.append((f"sections[{i}]", str(sec)))

    for part in ("unsupported_claims", "open_questions"):
        for i, item in enumerate(doc.get(part) or []):
            if isinstance(item, dict):
                for key in ("claim", "question", "text", "body"):
                    if item.get(key):
                        out.append((f"{part}[{i}].{key}", str(item[key])))
                        break
                else:
                    out.append((f"{part}[{i}]", json.dumps(item, ensure_ascii=False)))
            elif item:
                out.append((f"{part}[{i}]", str(item)))
    return out


def characters(doc: dict) -> set[str]:
    """Every distinct character the document will ask the renderer to draw.

    NFC-normalised, and that normalisation is load-bearing rather than tidy. Hangul has two
    representations: precomposed syllables (U+AC00–U+D7A3, one code point per syllable block) and
    conjoining Jamo (U+1100…, several code points per block). KS X 1026 exists to stop a line break
    landing INSIDE a syllable — which is only expressible at all in the decomposed form. Normalising
    to NFC makes each syllable block a single code point, so no line-breaking algorithm downstream
    has a position inside a block to break at.

    This does not license `word-break: break-all` — see core/breaking.py, which refuses it anyway
    and for a reason that survives normalisation.
    """
    chars: set[str] = set()
    for _, t in text_units(doc):
        chars.update(unicodedata.normalize("NFC", t))
    chars.discard("\n")
    chars.discard("\r")
    chars.discard("\t")
    return chars


def has_hangul(doc: dict) -> bool:
    """Whether any Hangul is present — which decides nothing on its own.

    Member 2's trigger is STANDING, not occasional: the corpus supplies no Hangul column measure,
    so overflow is the expected condition rather than an exception. This function reports a fact;
    it is not a gate, and a False here does not switch off the Korean discipline for a document
    that later gains Hangul.
    """
    for _, t in text_units(doc):
        for ch in t:
            o = ord(ch)
            if 0xAC00 <= o <= 0xD7A3 or 0x1100 <= o <= 0x11FF or 0x3130 <= o <= 0x318F:
                return True
    return False
