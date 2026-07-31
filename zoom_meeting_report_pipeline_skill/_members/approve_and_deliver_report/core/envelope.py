"""What is about to leave, scanned for what should not leave with it.

WHY THIS EXISTS, AND WHY IT DID NOT BEFORE. `format_and_render_report` (통합 스킬 6) records in
its own run record that an *enforced safety envelope* is among the things it does NOT produce,
and tells the operator to confirm the enforcement happens at the delivery gate. It did not happen
there either: no member of this pipeline read the outgoing bytes for anything that should not be
in them. On a real run the check was performed BY HAND, by an operator who noticed the gap. It
passed — and a check that depends on somebody noticing is not a check.

THE SPLIT, AND IT IS THE WHOLE DESIGN.

    REFUSED   the host `start_url` and its `zak` token — and nothing else
    REPORTED  every other URL, filesystem path and internal identifier

**Only one thing is refused, because only one thing has no legitimate reading.** A `start_url`
carries a host token: whoever holds it can take the meeting as its host. A report that carries it
hands meeting control to every recipient. There is no report in which that is what was meant.

**Everything else is REPORTED TO THE REVIEWER AND DECIDED BY THEM.** A meeting about a public
website produces a report that names that website, and a scan that blocked it would stop a
pipeline that has never yet blocked anywhere — turning a real improvement into a new refusal. So
this module measures and says; it does not tidy, and it does not silently strip. That is the same
discipline `format_and_render_report`'s own vocabulary scan states for itself: *it measures and
reports; the operator decides.*

WHERE THE FINDINGS GO. Onto the grounding screen the reviewer already reads before deciding —
**not into a new stopping point.** The reviewer is standing there anyway; this adds a line to what
they are looking at, and the pipeline still stops in exactly the places it stopped before.

WHAT THIS IS NOT. Not a redactor, not a classifier of sensitivity, not a judgement about whether
the report should be sent. It reads bytes and names what it found.
"""
from __future__ import annotations

import re

# ---------------------------------------------------------------------------
# THE ONE REFUSAL. A Zoom start_url carries `zak=`, the host token. Both spellings of the
# host-entry link are matched, and the bare token is matched on its own in case a URL was
# broken across lines and only the query survived.
# ---------------------------------------------------------------------------
HOST_TOKEN = (
    ("start_url", re.compile(r"https?://[^\s<>\"']*/s/\d+[^\s<>\"']*", re.I)),
    ("start_url", re.compile(r"https?://[^\s<>\"']*\bstart_url\b[^\s<>\"']*", re.I)),
    ("zak_token", re.compile(r"\bzak=[A-Za-z0-9._\-]{8,}", re.I)),
)

# ---------------------------------------------------------------------------
# REPORTED, never refused.
# ---------------------------------------------------------------------------
NOTICED = (
    ("url", re.compile(r"https?://[^\s<>\"')\]]+")),
    ("windows_path", re.compile(r"\b[A-Za-z]:\\[^\s<>\"'|]+")),
    ("unix_path", re.compile(r"(?<![\w.])/(?:home|Users|tmp|var|mnt)/[^\s<>\"']+")),
    ("internal_id", re.compile(r"\b(?:ta_[0-9a-f]{8,}|jset_[\w]+|run_\d+_\d+_\d+|rpt_[\w]+)\b")),
)


def _window(text: str, start: int, end: int, span: int = 34) -> str:
    """A little context around a hit, so the reviewer can see WHERE it sits."""
    a = max(0, start - span)
    b = min(len(text), end + span)
    return ("…" if a else "") + " ".join(text[a:b].split()) + ("…" if b < len(text) else "")


def scan(*parts: str) -> dict:
    """Read what is about to go out. Returns findings; decides nothing, changes nothing."""
    text = "\n".join(p for p in parts if p)

    refused: list[dict] = []
    for kind, rx in HOST_TOKEN:
        for m in rx.finditer(text):
            refused.append({"kind": kind, "where": _window(text, m.start(), m.end())})

    noticed: list[dict] = []
    seen: set[tuple[str, str]] = set()
    for kind, rx in NOTICED:
        for m in rx.finditer(text):
            hit = m.group(0)
            # A start_url already refused above is not also reported as an ordinary URL.
            if any(hit in r["where"] or hit.lower().find("zak=") >= 0 for r in refused):
                continue
            key = (kind, hit)
            if key in seen:
                continue
            seen.add(key)
            noticed.append({"kind": kind, "found": hit,
                            "where": _window(text, m.start(), m.end())})

    counts: dict[str, int] = {}
    for n in noticed:
        counts[n["kind"]] = counts.get(n["kind"], 0) + 1

    return {
        "scanned_chars": len(text),
        "refused": refused,
        "must_not_send": bool(refused),
        "noticed": noticed,
        "counts": counts,
        "standing": (
            "MEASURED AND REPORTED, never repaired. Nothing here was removed, rewritten or "
            "softened. The one refusal is a host token, which hands meeting control to whoever "
            "receives it and has no reading in which that was intended. Everything else is the "
            "reviewer's to judge — a report about a public site is supposed to name that site."
        ),
        "not_a_claim": (
            "a clean scan is NOT a statement that the report is safe to send. It is a statement "
            "that these patterns were not found in these bytes."
        ),
    }


def lines(result: dict) -> list[str]:
    """The findings as the reviewer reads them, on the screen they already read."""
    out: list[str] = []
    if result.get("must_not_send"):
        out.append("REFUSED — a host entry link or its token is in the outgoing text.")
        for r in result["refused"]:
            out.append(f"    [{r['kind']}] {r['where']}")
        out.append("    Whoever receives this takes the meeting as its HOST. It does not go out.")

    n = result.get("noticed") or []
    if n:
        summary = " · ".join(f"{k} {v}" for k, v in sorted(result["counts"].items()))
        out.append(f"IN THE OUTGOING TEXT — {summary}   (reported; yours to judge)")
        for item in n[:8]:
            out.append(f"    {item['found']}")
        if len(n) > 8:
            out.append(f"    … and {len(n) - 8} more, all in the delivery record")
    elif not result.get("must_not_send"):
        out.append("IN THE OUTGOING TEXT — no URL, path or internal identifier found.")
        out.append("    Not a statement that the report is safe to send; only that these were "
                   "not found.")
    return out
