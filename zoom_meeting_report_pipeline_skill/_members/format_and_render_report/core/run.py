"""Orchestrate format_and_render_report (통합 스킬 6) with a RUNTIME PREFLIGHT-STOP.

    # everything this stage needs, present or absent, and how to supply what is not
    python -m core.run --preflight [--artifact report.json]

    # what fonts on this machine can draw this document (renders nothing)
    python -m core.run --probe --artifact report.json

    # apply the form and render one PDF
    python -m core.run --render --artifact report.json [--font "Malgun Gothic"] [--title "..."]

    # re-render after the state changed (a state transition is a RE-RENDER, not an edit)
    python -m core.run --render --artifact report.json --state approved

Output location:

    REPORT_RENDER_DIR   where the .html, the .pdf and the run record land
                        (default: <cwd>/_renders — it follows the CURRENT WORKING DIRECTORY, so
                        the same command run from two places writes to two places. Set the
                        variable to pin it to one directory.)

The three files share one stem, derived from the document's date/time and its human title —
`2026_07_29_00_14_하네스와_루프_엔지니어링.pdf` — because a human receives this file by email and an
internal artifact id tells them nothing. See core/naming.py.

WHAT THIS ENTRY POINT PRINTS, and why it is short.

  TELL THE OPERATOR ONLY WHAT THEY MUST DECIDE AND WHAT IS BLOCKED. EVERYTHING ELSE GOES TO THE
  RUN RECORD.

That is the vault-wide convention, and this entry point used to break it comprehensively: it
printed the form, the font, the break setting, the HTML path, the unit counts, the settled
self-sufficiency position and a three-line essay on each — a paragraph per check, every one of them
a verdict nobody asked for, and the one line that mattered buried in the middle. A successful
render now prints what landed, where it landed, and anything genuinely blocked or genuinely a
decision. The evidence — every check, every finding, every settled state — goes to the record,
which is where evidence belongs and where it survives the terminal scrollback.

WHAT THIS ENTRY POINT WILL NOT DO, and each refusal is one of the four members':

  * it will not read a truncated draft — a context that saw a partial draft could not ask the loss
    question at all
  * it will not render with a font that cannot draw the document's characters — tofu is baked in
    and no downstream stage can repair it
  * it will not emit `word-break: break-all` — an overflow is a layout pressure, and pressure has
    doors
  * it will not change one word to make something fit — no section dropped, no heading reworded,
    no gap filled
  * it will not invent a part the draft did not carry, or a state the draft did not declare — an
    absent part is not an empty one, and a default is an assertion
  * it will not produce a degraded PDF when the engine is missing or fails — HTML plus a recorded
    reason is a COMPLETE result
  * it will not adjudicate the document's state, approve anything, or send anything

This composite is the pipeline's SIXTH stage. It ends at a rendered file and a written record;
approve_and_deliver_report (통합 스킬 7+8) takes it from there and this stage holds nothing open.
"""
from __future__ import annotations

import argparse
import os
import sys

from . import (artifact, embedding, fonts, losscheck, naming, preflight, pressure, record,
               render, vocabulary)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="core.run")
    # NOT `required=True`. `--preflight` exists to be runnable on a machine that has nothing,
    # including no draft — a surface that refuses to describe what it needs until you already
    # have the main thing it needs is the failure this flag was added to remove. Every other
    # path still stops on a missing draft, with the same words, a few lines below.
    ap.add_argument("--artifact", help="the filled draft report from compose_report_content")
    ap.add_argument("--preflight", action="store_true",
                    help="name every input this stage needs — present or absent — what each is "
                         "for, and how to supply the missing ones. Renders nothing")
    ap.add_argument("--render", action="store_true", help="apply the form and render the PDF")
    ap.add_argument("--probe", action="store_true", help="report font coverage only; render nothing")
    ap.add_argument("--font", default=None, help="a font family to use (tested, never trusted)")
    ap.add_argument("--break-setting", default=None,
                    help="a line-break value; refused values raise rather than being replaced")
    ap.add_argument("--title", default=None,
                    help="a title, used only if the artifact carries none of its own")
    ap.add_argument("--state", default=None,
                    help="put a state label ON THE PAGE. The page carries NO mark without this, "
                         "and that is settled, not missing: a draft that declares a state is NOT "
                         "a reason to pass it. Approval is recorded beside the document, never on "
                         "its face")
    ap.add_argument("--out", default=None, help="output directory (overrides REPORT_RENDER_DIR)")
    ap.add_argument("--overwrite", action="store_true",
                    help="replace files already standing under this stem. Without it a stem that "
                         "already exists STOPS the run rather than destroying what is there")
    args = ap.parse_args(argv)

    out_dir = args.out or record.root()

    # ---- the preflight surface: what this stage needs, before it needs it ----
    if args.preflight:
        chk = preflight.checklist(args.artifact, out_dir=args.out, requested_font=args.font)
        print("\n".join(preflight.report(chk)))
        return 0 if chk["can_run"] else 2

    if not args.artifact:
        print("STOP — give --artifact <the filled draft report from compose_report_content>")
        print("       `python -m core.run --preflight` names every input this stage needs.")
        return 2

    # ---- read the draft WHOLE, or stop ----
    try:
        doc = artifact.load(args.artifact)
    except artifact.DraftUnreadable as e:
        print(f"STOP — {e}")
        print("       The draft is read whole or not at all: a context that saw a truncated draft")
        print("       could not ask the loss question at all.")
        return 2

    missing = artifact.missing_parts(doc)

    # The state the DOCUMENT declares. It goes into the run record, where it is a fact about the
    # draft this run was handed.
    state = args.state or artifact.declared_state(doc)

    # What goes ON THE PAGE — and by default that is NOTHING.
    #
    # A `DRAFT` mark used to be stamped on the cover and in every page footer, on the ground that
    # a document is official of nothing until approved and the page should say so. That ground
    # does not hold in this pipeline, and a delivered report proved it: the reviewer reads THIS
    # PDF in order to decide, so they do not need the page to tell them it is undecided; and the
    # delivery gate is closed by default, so a PDF that reaches anybody has ALREADY been approved.
    # The only way a `DRAFT` mark can leave this machine is stamped on a document that was in fact
    # approved — which is what happened. The mark did not prevent a wrong reading; it became one.
    #
    # So the page carries a state ONLY when the operator explicitly asks for one with `--state`.
    # The document's own declared state is still read, still recorded, and never invented.
    page_state = args.state
    title, _ = naming.document_title(doc, args.title)

    # ---- probe only: this output IS the decision material, so it stays ----
    if args.probe:
        from playwright.sync_api import sync_playwright  # noqa: PLC0415
        chars = artifact.characters(doc)
        with sync_playwright() as p:
            b = p.chromium.launch()
            try:
                page = b.new_page()
                res = fonts.probe(page, fonts.CANDIDATES, chars)
            finally:
                b.close()
        print(f"{len(chars)} distinct characters; hangul present: {artifact.has_hangul(doc)}\n")
        any_variable = False
        for fam, row in res.items():
            miss = row.get("missing") or []
            mark = ("all have glyphs" if not miss
                    else f"{len(miss)} render as TOFU e.g. {''.join(miss[:12])!r}")
            # `family_resolved` is NOT printed — see core/fonts.py for the argument. What IS
            # printed is whether the family exists on this machine, which is the fact a reader
            # choosing a font is actually after, and whether it is variable, which decides whether
            # the engine can subset it as CID or falls back to Type3 outlines.
            tail = ""
            if fonts.installed(fam) is False:
                tail = "   NOT INSTALLED — a substitute would draw"
            elif fonts.variability(fam).get("variable"):
                tail, any_variable = "   VARIABLE FONT", True
            print(f"  {fam:<22} {mark}{tail}")
        if any_variable:
            print("\nVARIABLE FONT — Chromium's print path cannot subset one as a CID font; it")
            print("emits Type3 glyph procedures instead. The text still draws everywhere, the file")
            print("is several times larger, and it carries no typeface identity. A static family")
            print("of the same design avoids that path.")
        print("\na TOFU box is the only thing here that stops a render: it is baked into the PDF")
        print("for every reader and nothing downstream can repair it.")
        return 0

    if not args.render:
        print("STOP — choose one: --preflight, --probe, --render")
        return 2

    # ---- what the files will be called ----
    name = naming.output_stem(doc, given_title=args.title, fallback_id=doc.get("artifact_id"))
    stem = name["stem"]
    paths = naming.paths_for(out_dir, stem)

    # ---- a stem already standing is NOT overwritten ----
    # The stem is derived from the document's date and title, so two documents that agree on both
    # produce one name. The case that actually occurs is this composite's own: `draft -> approved`
    # is a RE-RENDER, same date, same title — and the draft PDF and its render record are exactly
    # what a later reader needs to answer "what did the reviewer approve?". Destroying them is
    # irreversible and was, until now, silent. It is now a decision the operator makes by name.
    standing = [p for p in (paths["pdf"], paths["html"], paths["record"]) if os.path.exists(p)]
    if standing and not args.overwrite:
        print(f"STOP — files already stand under this stem: {stem}")
        for p in standing:
            print(f"  {p}")
        print("  Nothing was written. This stem comes from the document's own date and title, so a")
        print("  re-render of the same document lands here again — a DRAFT -> APPROVED re-render")
        print("  most of all, and that draft is the evidence of what the reviewer was shown.")
        print("  Choose one: --out <another directory>, or --overwrite to replace them.")
        return 2

    # ---- BEFORE and AGAINST the render ----
    pressures: list[pressure.Pressure] = []
    try:
        prep = render.prepare(doc, out_dir, requested_font=args.font,
                              requested_break=args.break_setting, title=title, stem=stem,
                              state_label=page_state, given_title=args.title)
    except fonts.NoCoveringFont as e:
        print(f"STOP — {e}")
        return 2
    except ImportError:
        print("STOP — playwright is not installed. This stage adds no new dependency; it is the")
        print("       same engine bot_join_and_capture (통합 스킬 2b) already requires:")
        print("         pip install playwright && playwright install chromium")
        return 2

    # ---- the decisions, and only the decisions ----
    if missing:
        print(f"NOT CARRIED BY THE DRAFT — {', '.join(missing)}")
        print("  Nothing was supplied for these and nothing was rendered for them. An ABSENT part")
        print("  is not an EMPTY one, and this stage does not fill either.")
    if page_state is None:
        # A fact about what the reader will see — NOT a decision anybody has to make, and NOT a
        # defect notice. An earlier wording named the declared state and then said "pass --state to
        # put one there", which reads as an omission to correct; a run read it exactly that way,
        # re-rendered with the mark, and the DRAFT-stamped PDF was approved and delivered. So this
        # says what is settled and offers nothing to fix. The declared state is in the run record.
        declared = f"the draft declares {state!r}" if state else "the draft declares none"
        print(f"NO STATE ON THE PAGE — {declared}, and the page carries no mark. THIS IS SETTLED,")
        print("  NOT MISSING, AND IT IS NOT A REASON TO RE-RENDER. A reviewer reads THIS PDF in")
        print("  order to decide, and the delivery gate is closed by default — so a PDF that")
        print("  reaches anyone was ALREADY approved, and a mark could only leave here stamped on")
        print("  an approved document. Approval is recorded BESIDE the document — the approval")
        print("  record written before delivery, and the reviewer named in the message body — so")
        print("  that the bytes reviewed and the bytes delivered are ONE file.")

    var = (prep.get("font") or {}).get("variability") or {}
    if var.get("variable"):
        print(f"VARIABLE FONT — {prep['font']['family']} is installed only as a variable font "
              f"({', '.join(var.get('variable_files') or [])}).")
        print("  Chromium cannot subset it as a CID font and emits Type3 glyph procedures instead:")
        print("  a several-times-larger file whose text carries no typeface identity. Name a static")
        print("  family with --font if that is not what you want.")

    for f in prep["before_render_findings"]:
        print(f"BEFORE-RENDER FINDING [{f['kind']}] {f['why']}")

    # A DECISION, which is why it prints: re-run the composing stage, or accept the document as it
    # is. Nothing here blocks the render and nothing is removed.
    for line in vocabulary.lines(prep.get("vocabulary") or {"clean": True}):
        print(line)

    cmp_ = prep["against_render"]
    if cmp_.get("structurally_blind"):
        # A loss check that structurally cannot see must say so rather than report a pass. The
        # short form is here; the full statement is in the record.
        print(f"LOSS CHECK BLIND — {cmp_['blindness_short']}")
    for a in cmp_["absent"]:
        print(f"ABSENT FROM THE LAID-OUT PAGE: {a['unit']} — {a['starts']!r}")
        pressures.append(
            pressure.Pressure(a["unit"], "present in the draft, absent from the laid-out page")
            .route("report_does_not_fit",
                   "reported rather than repaired — this stage may not change what the document "
                   "says, and door 3 is a COMPLETE outcome"))

    back = ["unsupported_claims", "open_questions"]
    siting = losscheck.siting(prep["before_render_findings"], cmp_, back)

    # ---- render ----
    pdf_path = paths["pdf"]
    outcome, engine_reason, emb = "rendered_pdf", None, None
    try:
        render.render_pdf(prep["html_path"], pdf_path, title=title, state_label=page_state)
    except Exception as e:                                  # noqa: BLE001 — reason is the payload
        outcome, engine_reason = "html_only", f"{type(e).__name__}: {e}"
        pdf_path = None
        print(f"NO PDF — the engine did not produce one: {engine_reason}")
        print("  This is a COMPLETE result, not a failure: the HTML is an artifact and the reason")
        print("  is recorded beside it. No degraded PDF was produced by a weaker path.")
    else:
        # Member 4: read the produced file's position. A STATE, never a fault — so it is SETTLED
        # and RECORDED, and printed to nobody. There is nothing here for the operator to decide.
        emb = embedding.settle(pdf_path)

    rec = record.write(
        artifact_id=doc["artifact_id"], stem=stem, outcome=outcome, doc_state=state,
        siting=siting, pressures=pressure.summary(pressures),
        font=prep.get("font"), embedding=emb, form_desc=prep["form"],
        paths={"draft": doc["_source_path"], "html": prep["html_path"], "pdf": pdf_path},
        engine_reason=engine_reason, naming=name, missing_parts=missing,
        vocabulary=prep.get("vocabulary"))

    landed = pdf_path or prep["html_path"]
    print(f"{os.path.basename(landed)}")
    print(f"  {landed}")
    print(f"  {rec['record_path']}")
    return 0 if outcome == "rendered_pdf" else 0   # html_only is a COMPLETE result, not an error


if __name__ == "__main__":
    sys.exit(main())
