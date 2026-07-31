"""What the produced files are CALLED — a human's words, not an internal identifier.

The first delivered file out of this stage was called `ta_123e75681dbd88f4.pdf`. That is an
artifact id: a value minted for a pipeline's own bookkeeping. It arrives in a person's mailbox,
sits in a downloads folder next to forty other files, and says nothing about what it is. Nobody
downstream can repair that either — the file is copied, forwarded and archived under whatever name
it had when it left.

So the name is derived from the two things a human uses to find a document again:

    WHEN the meeting was          2026_07_29_00_14
    WHAT it was about             하네스와_루프_엔지니어링

    -> 2026_07_29_00_14_하네스와_루프_엔지니어링.pdf

NAMING IS NOT AUTHORSHIP. Nothing here writes a word into the document. The title is READ from the
artifact (or supplied by the operator on the command line) and only ever shortened for the
filesystem — never composed, never translated, never summarised. The `.html`, the `.pdf` and the run
record all take the same stem, because three files with three different names are three files
nobody can associate.

FALLING BACK, in order, and each step is recorded so the record says which one was used:

    the meeting's date/time carried by the artifact   ->  else the RENDER time (a real fact about
                                                          this run, and labelled as such)
    the artifact's own title-like field               ->  else the operator's --title
                                                      ->  else, LAST RESORT, the artifact id

The last resort is where the old behaviour lives. It is reachable, and it is reached only when the
artifact carried no title and the operator named none — never invented, and never dressed up as a
title.

SANITISING, and why it is not just `re.sub(r'\\W', '_')`:

  * `\\W` would delete Hangul on any pattern not compiled with re.UNICODE semantics for the target,
    and worse, it deletes the parts of a Korean title that carry its meaning. Everything here works
    on the SPECIFIC characters Windows rejects, and leaves every letter of every script alone.
  * path separators are removed rather than replaced, because a title containing `/` must not be
    able to steer the write anywhere.
  * Windows' reserved DEVICE names (CON, PRN, LPT1 …) are still reserved WITH an extension, so a
    document titled `NUL` would produce a file that cannot be created. They are suffixed.
  * a trailing dot or space is silently dropped by the Windows filesystem, which makes the name on
    disk differ from the name in the record. They are stripped here instead.
"""
from __future__ import annotations

import datetime as _dt
import os
import re
import unicodedata

# Where a title may be carried. Read in this order; the first non-empty one wins.
TITLE_FIELDS = ("title", "document_title", "report_title", "subject", "topic", "meeting_topic",
                "heading", "name")

# Where a meeting moment may be carried. Read in this order; the first parseable one wins.
DATETIME_FIELDS = ("meeting_datetime", "meeting_date", "meeting_started_at", "meeting_start",
                   "started_at", "start_time", "occurred_at", "held_at", "datetime", "date")

# Containers a meeting moment or topic is sometimes nested inside.
NESTED_CONTAINERS = ("meeting", "source", "provenance", "origin")

# Characters Windows rejects in a file name, plus the ASCII control range and both separators.
_ILLEGAL = re.compile(r'[<>:"/\\|?*\x00-\x1f]')
_WS = re.compile(r"\s+")
_UNDERSCORES = re.compile(r"_{2,}")

# Reserved device names — reserved with an extension too.
_RESERVED = {"CON", "PRN", "AUX", "NUL"} | {f"COM{i}" for i in range(1, 10)} \
            | {f"LPT{i}" for i in range(1, 10)}

MAX_TITLE_CHARS = 80      # the title part of the stem
MAX_STEM_CHARS = 120      # the whole stem, before any extension

# A title's SUBTITLE separator. A document called
#   "하네스와 루프 엔지니어링 — 에이전트가 일할 환경을 설계하고 반복을 관리하는 법"
# names itself in the first half; the second half is a description of the first. A rehearsal put
# the whole thing in the file name and produced something nobody would type, read aloud or find in
# a folder listing. The head is kept; the full title still stands on the page, where there is room
# for it.
_SUBTITLE = re.compile(r"\s+[—–:]\s+|\s+-\s+")

# Below this, the head is too short to be the document's name on its own and the whole title is
# kept — a title like "회의 — 요약" loses its subject if cut at the dash.
_MIN_HEAD_CHARS = 6


def head_of_title(text: str) -> str:
    """The part of a title that NAMES the document, dropping a trailing subtitle.

    Applied only to the FILE NAME. The title on the page is never shortened — that would be this
    stage editing the document, which it may not do.
    """
    s = str(text).strip()
    m = _SUBTITLE.search(s)
    if not m:
        return s
    head = s[: m.start()].strip()
    return head if len(head) >= _MIN_HEAD_CHARS else s


def sanitise(text: str, *, limit: int = MAX_TITLE_CHARS) -> str:
    """Make one piece of human text safe as a file name WITHOUT mangling Hangul.

    Only the characters the filesystem actually rejects are touched. Every letter — Hangul, Latin,
    Cyrillic, kana — survives, because the point of naming the file after the title is that a human
    reads the title in the file name.
    """
    s = unicodedata.normalize("NFC", str(text))
    s = _ILLEGAL.sub(" ", s)
    s = _WS.sub("_", s.strip())
    s = _UNDERSCORES.sub("_", s).strip("._")
    if len(s) > limit:
        # Cut on an underscore when one is near the limit, so the name ends on a whole word.
        s = s[:limit]
        cut = s.rfind("_")
        if cut >= limit // 2:
            s = s[:cut]
        s = s.strip("._")
    if s.upper() in _RESERVED:
        s = s + "_"
    return s


def _parse_moment(value) -> _dt.datetime | None:
    """Read a date/time out of whatever the upstream stage happened to write.

    Returns None rather than guessing. A wrong date in a file name is worse than no date, because
    it is the field a human sorts by.
    """
    if isinstance(value, _dt.datetime):
        return value
    if isinstance(value, _dt.date):
        return _dt.datetime(value.year, value.month, value.day)
    if isinstance(value, (int, float)) and value > 10_000_000:
        try:
            return _dt.datetime.fromtimestamp(float(value))
        except (OSError, OverflowError, ValueError):
            return None
    if not isinstance(value, str) or not value.strip():
        return None
    raw = value.strip()
    try:
        return _dt.datetime.fromisoformat(raw.replace("Z", "+00:00").replace("z", "+00:00"))
    except ValueError:
        pass
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d",
                "%Y/%m/%d %H:%M", "%Y/%m/%d", "%Y.%m.%d %H:%M", "%Y.%m.%d",
                "%Y%m%dT%H%M%S", "%Y%m%d"):
        try:
            return _dt.datetime.strptime(raw, fmt)
        except ValueError:
            continue
    m = re.search(r"(\d{4})\D{0,2}(\d{1,2})\D{0,2}(\d{1,2})(?:\D{1,3}(\d{1,2})\D?(\d{2}))?", raw)
    if m:
        y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
        hh = int(m.group(4) or 0)
        mm = int(m.group(5) or 0)
        try:
            return _dt.datetime(y, mo, d, hh, mm)
        except ValueError:
            return None
    return None


def _lookup(doc: dict, fields: tuple[str, ...]):
    """First non-empty field, searched at the top level and one level into known containers."""
    for key in fields:
        v = doc.get(key)
        if v not in (None, "", [], {}):
            return v, key
    for container in NESTED_CONTAINERS:
        sub = doc.get(container)
        if isinstance(sub, dict):
            for key in fields:
                v = sub.get(key)
                if v not in (None, "", [], {}):
                    return v, f"{container}.{key}"
    return None, None


def meeting_moment(doc: dict) -> tuple[_dt.datetime | None, str | None, bool]:
    """The document's own date/time, if it carries one. (moment, field, has_time_of_day)."""
    value, field = _lookup(doc, DATETIME_FIELDS)
    if value is None:
        return None, None, False
    moment = _parse_moment(value)
    if moment is None:
        return None, None, False
    has_time = not (moment.hour == 0 and moment.minute == 0
                    and isinstance(value, str) and not re.search(r"\d{1,2}:\d{2}", value))
    return moment, field, has_time


def document_title(doc: dict, given: str | None) -> tuple[str | None, str | None]:
    """The document's human title. (title, where it came from) — or (None, None).

    An operator's `--title` is a GIVEN title and outranks nothing: the artifact's own title is
    preferred, because the document naming itself is the stronger fact. `--title` is what fills the
    hole when the artifact carries none.
    """
    value, field = _lookup(doc, TITLE_FIELDS)
    if isinstance(value, str) and value.strip():
        return value.strip(), field
    if given and str(given).strip():
        return str(given).strip(), "--title"
    return None, None


def output_stem(doc: dict, *, given_title: str | None, render_time: _dt.datetime | None = None,
                fallback_id: str | None = None) -> dict:
    """The stem the `.html`, the `.pdf` and the run record all share.

    Returns the stem AND the basis for it, so the run record can say which fallback was taken
    rather than leaving a reader to infer it from the name.
    """
    render_time = render_time or _dt.datetime.now()

    moment, moment_field, has_time = meeting_moment(doc)
    if moment is not None:
        stamp = moment.strftime("%Y_%m_%d_%H_%M" if has_time else "%Y_%m_%d")
        stamp_basis = f"the artifact's `{moment_field}`"
    else:
        stamp = render_time.strftime("%Y_%m_%d_%H_%M")
        stamp_basis = "the RENDER time — the artifact carried no readable meeting date"

    title, title_field = document_title(doc, given_title)
    if title:
        head = head_of_title(title)
        title_part = sanitise(head)
        title_basis = f"the artifact's `{title_field}`" if title_field != "--title" \
            else "the operator's --title"
        if head != title:
            title_basis += " (subtitle dropped from the FILE NAME only — the page keeps it whole)"
    else:
        # The last resort is an internal id, and when it was derived from a file name it still
        # carries that file's extension. `x.md.pdf` announces the accident; strip it.
        last = str(fallback_id or doc.get("artifact_id") or "report")
        last = re.sub(r"\.(json|md|markdown|txt|htm|html|rst)$", "", last, flags=re.I)
        title_part = sanitise(last)
        title_basis = ("LAST RESORT — the artifact id, because the artifact carried no title-like "
                       "field and none was given. Not a title, and not presented as one")

    stem = "_".join(p for p in (stamp, title_part) if p) or "report"
    if len(stem) > MAX_STEM_CHARS:
        stem = stem[:MAX_STEM_CHARS].strip("._")
    if stem.upper() in _RESERVED:
        stem += "_"

    return {
        "stem": stem,
        "date_part": stamp,
        "date_basis": stamp_basis,
        "title_part": title_part,
        "title_basis": title_basis,
        "title_read": title,
        "note": ("the .html, the .pdf and this record share one stem. The name is DERIVED from the "
                 "document, never composed: no word of the title was written, translated or "
                 "shortened for meaning — only cut for the filesystem's length limit."),
    }


def paths_for(out_dir: str, stem: str) -> dict:
    return {
        "html": os.path.join(out_dir, f"{stem}.html"),
        "pdf": os.path.join(out_dir, f"{stem}.pdf"),
        "record": os.path.join(out_dir, f"{stem}_render_record.json"),
    }
