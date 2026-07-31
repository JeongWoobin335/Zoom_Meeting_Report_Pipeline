"""RUN PREFLIGHT — everything this stage needs, said BEFORE it needs it.

    python -m core.run --preflight
    python -m core.run --preflight --artifact report.json

WHY THIS EXISTS. The operator who built this pipeline has the draft in hand, Chromium installed
and a Korean font on the machine, so they never walk the path a recipient walks. A fresh
recipient who ran the documented command got either an argparse usage line naming `--artifact`,
or:

    STOP — playwright is not installed.

— one thing at a time, each discovered only after the previous one was fixed. Nothing said what
the draft actually has to CARRY, that a font has to be able to draw the document's characters,
or where the output lands. All of it is knowable now, so all of it is said now.

EVERY REQUIRED ITEM GETS A LINE WHETHER IT IS PRESENT OR NOT, with what it is and what breaks
without it. A row that only speaks up when it is missing leaves a reader unable to see why the
things they already have matter, or which absent one to chase first. WHERE THE VALUE COMES FROM
is added only for the absent ones — it is dead weight once you have it.

WHAT THIS MODULE DOES NOT DO. It MEASURES AND REPORTS. It renders nothing, writes no file and
creates no directory. It reads the draft with the same whole-or-nothing reader the render uses,
and it measures font coverage with the same probe — inside the engine that would draw, because
the renderer is the only authority on whether a character comes out as a tofu box. A green line
here is a convenience, never a permission: every stop in `core/run.py` still runs at the moment
of the real render and is the thing entitled to refuse.

AND IT ADJUDICATES NOTHING. A missing named field is REPORTED as missing; nothing is defaulted,
nothing is filled, and a draft that declares no state is not given one.
"""
from __future__ import annotations

import importlib.util
import os

from . import artifact, fonts, naming, record

STAGE = "format_and_render_report (통합 스킬 6)"

RECEIVES = [
    "one filled draft report from compose_report_content (통합 스킬 5), read WHOLE — its named "
    "fields, not one flat blob of text",
    "the state that draft DECLARES — a received fact, RECORDED and never adjudicated here. It "
    "puts no mark on the page; the page makes no state claim at all",
    "no credential. This stage holds none, makes no network call and sends nothing",
]

PRODUCES = [
    "three files sharing one stem under REPORT_RENDER_DIR — `<stem>.pdf`, `<stem>.html` and "
    "`<stem>_render_record.json`, the stem built from the document's own date and title",
    "read next by approve_and_deliver_report (통합 스킬 7+8), which puts the report in front of a "
    "reviewer and attaches the PDF. A missing or failed engine yields the HTML plus a recorded "
    "reason, and that is a COMPLETE result rather than a failure",
]

# The named fields the draft must carry. A draft arriving as one flat blob makes the loss check
# STRUCTURALLY BLIND and produces no cover block and a bad file name — so each is a row of its
# own rather than a single "is there a draft" line.
FIELDS: list[dict] = [
    {"name": "title", "blocking": False,
     "what": "the document's own human title",
     "needed_for": ("the cover block and the FILE NAME. Without it the produced file falls back "
                    "to the artifact id — `ta_123e75681dbd88f4.pdf` lands in a person's mailbox "
                    "saying nothing about what it is"),
     "where": ("compose_report_content writes it as `title`. Failing that the operator can give "
               "one in chat, carried by `--title \"...\"` — used ONLY when the draft carries none")},
    {"name": "datetime", "blocking": False,
     "what": "when the meeting was",
     "needed_for": ("the cover block and the date half of the FILE NAME. Without it the name "
                    "falls back to the RENDER time, which is a fact about this run and not about "
                    "the meeting"),
     "where": ("carried by the draft as `meeting_datetime` / `meeting_date` / `started_at` and "
               "several other spellings, or nested under `meeting`. Nothing on the command line "
               "supplies it — a wrong date is worse than no date")},
    {"name": "participants", "blocking": False,
     "what": "who was in the meeting",
     "needed_for": ("the cover block. Absent, the block simply has no participants line — no "
                    "heading, no placeholder, and no sentence explaining the absence"),
     "where": ("compose_report_content writes it as `participants` (or `attendees` / `speakers`). "
               "Nothing on the command line supplies it: this stage may not author one")},
    {"name": "summary", "blocking": False,
     "what": "the one-paragraph summary",
     "needed_for": "the cover block's opening paragraph. Absent, no paragraph is written for it",
     "where": ("compose_report_content writes it as `summary` (or `executive_summary` / "
               "`abstract`). Nothing on the command line supplies it")},
    {"name": "sections", "blocking": True,
     "what": "the filled body sections, each a named part",
     "needed_for": ("the document itself, AND the loss question. The loss check holds the draft's "
                    "units beside the laid-out page; with one flat blob on its left-hand side it "
                    "can only detect the loss of the WHOLE document, so a clipped section and a "
                    "dropped caveat — the two losses it exists to catch — are invisible to it"),
     "where": ("compose_report_content writes it as `sections`. A markdown or plain-text draft "
               "has no sections to read and is held as ONE unit; re-run compose_report_content "
               "and hand this stage its structured JSON")},
    {"name": "state", "blocking": False,
     "what": "the state the draft DECLARES — `draft`, and standing as official of nothing",
     "needed_for": ("THE RUN RECORD, and nothing else. It is a fact about the draft this run was "
                    "handed, and it puts NO mark on the page. THE PAGE MAKES NO STATE CLAIM AT "
                    "ALL: the reviewer reads THIS PDF in order to decide, so the page telling "
                    "them it is undecided adds nothing; and delivery is closed by default, so a "
                    "PDF that reaches anybody has ALREADY been approved — a `DRAFT` mark can "
                    "therefore only leave this machine stamped on a document that was in fact "
                    "approved, which is a thing that happened. The mark did not prevent a wrong "
                    "reading; it became one"),
     "where": ("compose_report_content writes it as `state` (or `declared_state`), and it is read "
               "and recorded from there. `--state <label>` is NOT the way to supply what the "
               "draft lacks and is NOT a repair for a page carrying no mark — it is the operator "
               "OVERRIDING the position above for one render, and the ONLY thing that ever puts a "
               "mark on the page. **A DRAFT THAT DECLARES A STATE IS NOT A REASON TO PASS IT.** "
               "Approval is recorded BESIDE the document — in the approval record written before "
               "delivery, and in the message body naming the reviewer — never on its face, "
               "because a document re-rendered to carry its decision is no longer the document "
               "that was decided on")},
]

# Everything else a run needs, beside the draft's own fields.
INPUTS: list[dict] = [
    {"key": "--artifact", "name": "the filled draft", "blocking": True,
     "what": "the draft report artifact from compose_report_content (통합 스킬 5), read WHOLE",
     "needed_for": ("everything. There is no partial-read path: a context that saw a truncated "
                    "draft could not ask the loss question at all"),
     "where": ("the JSON compose_report_content wrote. The operator can give the path in chat or "
               "name the file; it is carried by `--artifact <path>`")},
    {"key": "font", "name": "a font that can DRAW it", "blocking": True,
     "what": ("a font family with a real glyph for every character in this document — measured "
              "by drawing each one in the engine that will produce the PDF"),
     "needed_for": ("the render. A character with no glyph comes out as a TOFU BOX baked into the "
                    "PDF for every reader, and nothing downstream can repair it. This is the one "
                    "font question that can stop a run"),
     "where": ("install a family that covers the document — on Windows, Malgun Gothic ships with "
               "the Korean language pack — or name one you have with `--font \"<family>\"`. A "
               "named family is tested, never trusted on its name")},
    {"key": "playwright", "name": "playwright importable", "blocking": True,
     "what": "the render engine's Python binding",
     "needed_for": ("both the coverage probe and the PDF. Without it there is no engine to draw "
                    "in and no engine to measure in"),
     "where": ("`pip install playwright` — NOT a new dependency for this pipeline: it is the same "
               "engine bot_join_and_capture (통합 스킬 2b) already requires")},
    {"key": "chromium", "name": "chromium installed", "blocking": True,
     "what": "the browser binary playwright drives",
     "needed_for": ("the same two things. The pip install and the browser download are separate "
                    "steps and the second is the one that gets forgotten"),
     "where": "`playwright install chromium` — a download, separate from the pip install"},
    {"key": "REPORT_RENDER_DIR", "name": "REPORT_RENDER_DIR", "blocking": False,
     "what": "where the .pdf, the .html and the run record land",
     "needed_for": ("nothing at run time — it has a default. The default follows the CURRENT "
                    "WORKING DIRECTORY (`<cwd>/_renders`), so the same command run from two "
                    "places writes to two places, and the record the composite CLOSES on is the "
                    "one that moves"),
     "where": ("nothing has to be supplied — the default is in force. To pin it to one absolute "
               "directory instead of following the cwd, set it as an environment variable: "
               "`setx REPORT_RENDER_DIR \"<path>\"` (a NEW terminal then sees it), or give it for "
               "one run with `--out <path>`")},
]


def _dep_present(module: str) -> bool:
    try:
        return importlib.util.find_spec(module) is not None
    except (ImportError, ValueError):
        return False


def _chromium() -> tuple[bool | None, str]:
    """Is the browser binary on this machine? Nothing is launched to find out."""
    if not _dep_present("playwright"):
        return None, "not checked — playwright itself is not importable"
    try:
        from playwright.sync_api import sync_playwright  # noqa: PLC0415
        with sync_playwright() as p:
            path = p.chromium.executable_path
    except Exception as e:                      # noqa: BLE001 — the reason is the payload
        return None, f"could not be determined: {type(e).__name__}"
    if path and os.path.isfile(path):
        return True, path
    return False, (path or "no executable path reported")


def _font_coverage(doc: dict | None) -> dict:
    """Which installed family can draw THIS document. The existing probe, unchanged.

    Renders nothing to a file: it draws each character into an off-screen canvas inside the same
    engine that would produce the PDF and compares the bitmap against code points that have a
    glyph in no font. Skipped entirely when there is no draft to measure against — a coverage
    answer with no document is not a weaker answer, it is an answer to a different question.
    """
    if doc is None:
        return {"measured": False,
                "why": "no readable draft — there are no characters to check a font against"}
    if not _dep_present("playwright"):
        return {"measured": False, "why": "playwright is not importable, so nothing can be drawn"}
    chars = artifact.characters(doc)
    try:
        from playwright.sync_api import sync_playwright  # noqa: PLC0415
        with sync_playwright() as p:
            b = p.chromium.launch()
            try:
                res = fonts.probe(b.new_page(), fonts.CANDIDATES, chars)
            finally:
                b.close()
    except Exception as e:                      # noqa: BLE001
        return {"measured": False,
                "why": f"the engine could not be started: {type(e).__name__}: {e}"}

    covering, rows = [], []
    for fam in fonts.CANDIDATES:
        row = res.get(fam) or {}
        miss = row.get("missing") or []
        inst = fonts.installed(fam)
        var = fonts.variability(fam)
        if not miss and inst:
            covering.append(fam)
        rows.append({"family": fam, "missing": len(miss), "sample": "".join(miss[:8]),
                     "installed": inst, "variable": bool(var.get("variable"))})
    return {"measured": True, "distinct_characters": len(chars),
            "hangul": artifact.has_hangul(doc), "covering": covering, "rows": rows}


def draft_fields(doc: dict | None) -> list[dict]:
    """Which named fields the draft actually carries. Read, never filled."""
    if doc is None:
        return [{**f, "present": False, "detail": None} for f in FIELDS]
    cover = artifact.cover_facts(doc)
    title, title_field = naming.document_title(doc, None)
    moment, moment_field, _ = naming.meeting_moment(doc)
    secs = doc.get("sections") or []
    flat = artifact.is_flattened(doc)
    state = artifact.declared_state(doc)
    got = {
        "title": (bool(title), f"`{title_field}`" if title else None),
        "datetime": (moment is not None, f"`{moment_field}`" if moment else None),
        "participants": (bool(cover.get("participants")),
                         f"{len(cover.get('participants') or [])} named"
                         if cover.get("participants") else None),
        "summary": (bool(cover.get("summary")), None),
        "sections": (bool(secs) and not flat,
                     ("held as ONE flat unit — the draft was not structured JSON"
                      if flat else f"{len(secs)} section(s)") if secs else None),
        "state": (state is not None, f"declares `{state}`" if state else None),
    }
    out = []
    for f in FIELDS:
        present, detail = got[f["name"]]
        out.append({**f, "present": present, "detail": detail})
    return out


def checklist(artifact_path: str | None = None, *, out_dir: str | None = None,
              requested_font: str | None = None) -> dict:
    """Measure everything a run needs. Renders nothing, writes nothing, creates no directory."""
    doc, draft_error = None, None
    if artifact_path:
        try:
            doc = artifact.load(artifact_path)
        except artifact.DraftUnreadable as e:
            draft_error = str(e)

    chromium_ok, chromium_detail = _chromium()
    cov = _font_coverage(doc)
    env_dir = os.environ.get("REPORT_RENDER_DIR")

    present = {
        "--artifact": doc is not None,
        "font": bool(cov.get("covering")),
        "playwright": _dep_present("playwright"),
        "chromium": chromium_ok is True,
        "REPORT_RENDER_DIR": bool(env_dir or out_dir),
    }
    detail = {
        "--artifact": (os.path.abspath(artifact_path) if doc is not None else
                       (draft_error or "not given")),
        "font": (("covered by: " + ", ".join(cov["covering"])) if cov.get("covering")
                 else cov.get("why") or "no probed family covers this document"),
        "playwright": None,
        "chromium": chromium_detail,
        "REPORT_RENDER_DIR": (f"set to {env_dir}" if env_dir else
                              (f"given for this run as {out_dir}" if out_dir else
                               f"unset — defaults to {record.root()}")),
    }
    rows = [{**r, "present": present[r["key"]], "detail": detail[r["key"]]} for r in INPUTS]
    fields = draft_fields(doc)

    blocking_absent = ([r["key"] for r in rows if r["blocking"] and not r["present"]]
                       + [f["name"] for f in fields if f["blocking"] and not f["present"]])
    return {
        "stage": STAGE,
        "inputs": rows,
        "fields": fields,
        "coverage": cov,
        "draft_read": doc is not None,
        "draft_error": draft_error,
        "requested_font": requested_font,
        "blocking_absent": blocking_absent,
        "can_run": not blocking_absent,
    }


def report(chk: dict) -> list[str]:
    """The whole thing in one pass. Blocking first; nothing held back for a later round."""
    ok, no, bad = "  OK  ", "  --  ", "  !!  "
    out: list[str] = [f"RUN PREFLIGHT — {chk['stage']}",
                      "measures and reports. Nothing is rendered and no file is written.", ""]

    out.append("WHAT THIS STAGE RECEIVES, AND FROM WHERE")
    for line in RECEIVES:
        out.append(f"  · {line}")
    out.append("")
    out.append("WHAT THIS STAGE PRODUCES, AND WHO READS IT NEXT")
    for line in PRODUCES:
        out.append(f"  · {line}")
    out.append("")

    out.append("REQUIRED INPUTS  (every one of them, present or absent)")
    for r in chk["inputs"]:
        mark = ok if r["present"] else (bad if r["blocking"] else no)
        tag = "BLOCKING" if r["blocking"] else "optional"
        out.append(f"{mark}{r['name']:<24} {tag:<9} {r['what']}")
        out.append(f"        needed for: {r['needed_for']}")
        if r.get("detail"):
            out.append(f"        {r['detail']}")
        if not r["present"]:
            out.append(f"        supply it:  {r['where']}")

    out.append("")
    out.append("WHAT THE DRAFT MUST CARRY BY NAME  (a flat blob is not a draft)")
    if not chk["draft_read"]:
        out.append("        No draft was read, so none of these could be measured. They are listed")
        out.append("        because they are what the draft has to carry when one arrives.")
    for f in chk["fields"]:
        mark = ok if f["present"] else (bad if f["blocking"] else no)
        tag = "BLOCKING" if f["blocking"] else "optional"
        out.append(f"{mark}{f['name']:<24} {tag:<9} {f['what']}")
        out.append(f"        needed for: {f['needed_for']}")
        if f.get("detail"):
            out.append(f"        read from: {f['detail']}")
        if not f["present"]:
            out.append(f"        supply it:  {f['where']}")

    cov = chk["coverage"]
    out.append("")
    out.append("FONT COVERAGE  (measured by DRAWING each character in the engine that would draw)")
    if not cov.get("measured"):
        out.append(f"        not measured — {cov.get('why')}")
    else:
        out.append(f"        {cov['distinct_characters']} distinct characters; "
                   f"hangul present: {cov['hangul']}")
        for row in cov["rows"]:
            if row["installed"] is False:
                tail = "NOT INSTALLED — a substitute would draw"
            elif row["variable"]:
                tail = "VARIABLE FONT — Chromium emits Type3 outlines, not a CID subset"
            else:
                tail = ""
            body = ("all characters have glyphs" if not row["missing"]
                    else f"{row['missing']} render as TOFU e.g. {row['sample']!r}")
            out.append(f"{ok if not row['missing'] and row['installed'] else no}"
                       f"{row['family']:<24} {body}   {tail}".rstrip())

    out.append("")
    out.append("HOW TO SUPPLY WHAT IS MISSING")
    out.append("  The draft and the font are the operator's; the engine is a one-time install.")
    out.append("    · the DRAFT — the operator names the file compose_report_content wrote, in")
    out.append("      chat, and it goes on `--artifact <path>`. Its named fields are not supplied")
    out.append("      here at all: a field the draft did not carry is ABSENT, and this stage may")
    out.append("      not invent one, and `--title` fills only what the draft LACKS. `--state` is")
    out.append("      NOT in that family: the page carries no state mark by default and that is")
    out.append("      SETTLED, not missing — a draft declaring one is no reason to pass it.")
    out.append("    · the FONT — install a covering family, or name one you have with `--font`.")
    out.append("    · the ENGINE — `pip install playwright && playwright install chromium`.")
    out.append("    · REPORT_RENDER_DIR — an environment variable, or `--out <path>` for one run.")
    out.append("  No credential is read and none is needed: this stage sends nothing.")

    out.append("")
    if chk["blocking_absent"]:
        out.append("NOT READY — blocking and absent: " + ", ".join(chk["blocking_absent"]))
        out.append("Nothing was rendered and nothing was written.")
    else:
        out.append("READY — every blocking input is in hand. That is not a promise about the")
        out.append("document: the loss question, the break setting and the three doors are asked")
        out.append("at the render itself, and each can still stop it.")
    return out
