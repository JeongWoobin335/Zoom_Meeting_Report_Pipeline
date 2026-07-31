"""Build the HTML and render it. `core/` is the one thing in this composite that ACTS.

TWO ARTIFACTS, AND THE HTML IS ONE OF THEM.

The HTML is NOT scaffolding. That standing is a LOCAL CONVENTION of this deployment —
`INTERMEDIATE_RENDER_ARTIFACT` was never minted and nothing in the vault vouches for it — but it is
the convention this core follows, and the reason is structural rather than aesthetic:

    if the HTML is scaffolding, a missing or failed engine yields NOTHING
    if the HTML is an artifact, a missing or failed engine yields THE HTML PLUS A RECORDED REASON

The second is a COMPLETE result. The first leaves only one way to produce something — a degraded
path, a weaker engine, a lossy conversion — and the artifact that comes out presents itself as the
thing that was asked for while being made differently from every other one, with nothing on its face
saying so. Declaring the intermediate an artifact removes that pressure entirely.

So the HTML is always written, before the engine is even asked for, and it is written to the output
directory rather than a temporary path.

THE RENDER IS NOT AUTHORSHIP. This module lays out content it did not write. Every layout pressure
goes through core/pressure.py's three doors; none of them is an edit. A received gap is RENDERED as
a gap.

WHAT THE PAGE LOOKS LIKE, AND WHERE THAT AUTHORITY COMES FROM. The FORM is door 1 and this stage's
own, so the document is given a document's shape: an opening block carrying its title, its date and
time, its participants and its one-paragraph summary — and NO STATUS MARK. The state the draft
declares is recorded, never stamped; the page makes no state claim at all, and that is settled
rather than missing. Only an explicit `--state` puts a label there, overriding the position.
NO LOGO AND NO BRAND NAME OF ANY KIND — a brand string asserts who stands behind a document, which
is a claim about the document and not a property of its form.

AND THE OPENING BLOCK CARRIES ONLY WHAT ARRIVED. Every place in it is filled if and only if the
artifact carried that fact. A part the artifact does not carry gets no heading, no label, no
placeholder and — this is the one that produced a false statement on a delivered page — no sentence
explaining that it was absent. The two tests are `"unsupported_claims" in doc` and
`doc.get("unsupported_claims")`, and they answer different questions; using the second for both is
how a document holding six unsupported claims came to print *"none recorded"* under a heading.
"""
from __future__ import annotations

import html as _html
import json
import os

from . import artifact, breaking, form, fonts, losscheck, pressure, vocabulary


class EngineUnavailable(Exception):
    """The render engine is missing or failed. Carries the reason that accompanies the HTML."""


def _esc(x) -> str:
    return _html.escape(str(x), quote=False)


def _section_html(sec) -> str:
    if not isinstance(sec, dict):
        return f'<div class="section"><p>{_esc(sec)}</p></div>'
    heading = sec.get("heading")
    body = None
    for key in ("body", "content", "text", "markdown"):
        if sec.get(key):
            body = str(sec[key])
            break
    parts = ['<div class="section">']
    if heading:
        parts.append(f"<h2>{_esc(heading)}</h2>")
    # A section with no body is a GAP and is rendered as one. Skipping it would convert a visible
    # absence into an invisible one — the addition direction of member 3's boundary.
    if body is None:
        parts.append(f'<p class="gap">{_esc(pressure.render_the_gap(None, "content"))}</p>')
    else:
        for para in str(body).split("\n\n"):
            if para.strip():
                parts.append(f"<p>{_esc(para.strip())}</p>")
    parts.append("</div>")
    return "\n".join(parts)


def _list_html(items, label: str) -> str:
    """The parts that say what the document does NOT know.

    CALLED ONLY FOR A PART THE ARTIFACT ACTUALLY CARRIED. That precondition is the whole repair:
    the delivered PDF's last page once read *"— unsupported claims: none recorded —"* under a
    heading, for a document holding six of them, because the reader upstream had invented an empty
    list and this function faithfully printed what it was handed. An absent part now never reaches
    here at all — build_html renders no heading and no line for it — so there is no branch here
    for `None`, and there must not be one: a branch for absence in a renderer is a sentence about
    absence on a page.

    An empty list that WAS carried is a different fact and is still said, because the draft said
    it: 통합 스킬 5 counted, and counted zero.
    """
    if not items:
        return (f'<p class="gap">— {_esc(label)}: none recorded in the draft —</p>')
    rows = []
    for it in items:
        if isinstance(it, dict):
            for key in ("claim", "question", "text", "body"):
                if it.get(key):
                    rows.append(f"<li>{_esc(it[key])}</li>")
                    break
            else:
                rows.append(f"<li>{_esc(json.dumps(it, ensure_ascii=False))}</li>")
        else:
            rows.append(f"<li>{_esc(it)}</li>")
    return "<ul>\n" + "\n".join(rows) + "\n</ul>"


def _cover_html(doc: dict, state_label: str | None, given_title: str | None) -> str:
    """The opening block — a document's front, built ONLY from facts the artifact carried.

    Every place here is conditional, and each condition is the same one: was this fact READ? A
    place with nothing to put in it is rendered as nothing — not as a label with an empty value,
    and not as a line saying the fact was not available. That line is Defect 1 in another costume:
    it is this stage writing a sentence about the document into the document.

    NO LOGO AND NO BRAND NAME. See the form's stylesheet for why.
    """
    facts = artifact.cover_facts(doc, given_title)
    if not facts and not state_label:
        return ""      # nothing was carried, so there is no opening block. Not an empty one.
    out = ['<div class="cover">']

    if facts.get("title"):
        out.append(f'<h1>{_esc(facts["title"])}</h1>')

    if facts.get("datetime_text"):
        out.append(f'<div class="meta"><span class="label">Date</span>'
                   f'{_esc(facts["datetime_text"])}</div>')
    if facts.get("participants"):
        out.append(f'<div class="meta"><span class="label">Participants</span>'
                   f'{_esc(", ".join(facts["participants"]))}</div>')

    # The status mark is a RECEIVED fact, rendered and not adjudicated — so it goes on the page
    # when a state was received, and nothing goes there when none was. A mark this stage supplied
    # would be this stage making the claim rather than carrying one.
    if state_label:
        mark, colour = form.mark_for(state_label)
        out.append(f'<p class="status"><span class="status-mark" style="color:{colour};'
                   f'border-color:{colour}">{_esc(mark)}</span></p>')

    if facts.get("summary"):
        for para in str(facts["summary"]).split("\n\n"):
            if para.strip():
                out.append(f'<p class="summary">{_esc(para.strip())}</p>')

    out.append("</div>")
    return "\n".join(out)


def build_html(doc: dict, css: str, state_label: str | None, title: str | None,
               given_title: str | None = None) -> str:
    """Compose the document. NOT ONE WORD IS CHANGED.

    Nothing here shortens, drops, rewords, summarises or truncates. The only transformation applied
    to any text is HTML escaping, which is a representation change and not a content change.

    AND NOTHING HERE IS INVENTED EITHER. A part the artifact does not carry gets no heading, no
    placeholder and no explanation — it gets nothing, which is what the artifact said about it.
    Inventing a section is the same act as inventing a section's contents, one level up.
    """
    body = [_cover_html(doc, state_label, given_title)]

    for sec in (doc.get("sections") or []):
        body.append(_section_html(sec))

    # The back of the document. Given a page of its own by the form, because this is the content
    # closest to the boundary where clipping happens and it is the content whose loss is invisible.
    #
    # `in doc` and not `doc.get(...)`: a part the draft did not carry is ABSENT, and an absent part
    # is not rendered — no heading, no "none recorded" line, nothing. The delivered PDF that
    # asserted this document knew of no gaps, while it held six unsupported claims and three open
    # questions, was produced by exactly the missing distinction between these two tests.
    back = []
    if "unsupported_claims" in doc:
        back.append("<h2>Unsupported claims</h2>")
        back.append(_list_html(doc.get("unsupported_claims"), "unsupported claims"))
    if "open_questions" in doc:
        back.append("<h2>Open questions</h2>")
        back.append(_list_html(doc.get("open_questions"), "open questions"))
    if back:
        body.append('<div class="not-established">')
        body.extend(back)
        body.append("</div>")

    head_title = title or (artifact.cover_facts(doc, given_title).get("title") or "")
    return (
        "<!doctype html>\n<html lang=\"ko\">\n<head>\n<meta charset=\"utf-8\">\n"
        f"<title>{_esc(head_title)}</title>\n<style>\n{css}\n</style>\n</head>\n<body>\n"
        + "\n".join(body)
        + "\n</body>\n</html>\n"
    )


def prepare(doc: dict, out_dir: str, *, requested_font: str | None,
            requested_break: str | None, title: str | None, stem: str,
            state_label: str | None, given_title: str | None = None) -> dict:
    """Everything that must happen BEFORE the PDF exists.

    Order matters and is not arbitrary: the break setting is settled at the moment it is chosen
    (member 2's second moment); the stylesheet is read for clipping rules while they can still
    change (member 1, before); font coverage is measured before anything is drawn, because
    afterwards a tofu box is indistinguishable from an intended one.
    """
    os.makedirs(out_dir, exist_ok=True)

    # Member 2's second moment — the setting is chosen HERE, and a refused value raises.
    break_setting = breaking.choose(requested_break)

    from playwright.sync_api import sync_playwright  # noqa: PLC0415

    result: dict = {"break_setting": break_setting, "form": form.describe()}

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        try:
            # Coverage — measured in the engine that will draw, before it draws.
            sel = fonts.select(page, artifact.characters(doc), requested_font)
            result["font"] = fonts.report(sel)

            css = form.stylesheet(sel["css_family"], break_setting)

            # Member 1, BEFORE: read the stylesheet for the rules that lose content silently.
            # Member 2, second look: read it back for a refused break value that entered elsewhere.
            before = losscheck.inspect_form(css)
            before += [{"kind": "break_setting", "matched": m, "why": m}
                       for m in breaking.audit(css)]
            result["before_render_findings"] = before

            # Does the document talk about ITSELF? Measured on the text the composing stage handed
            # over — before the render, which is the only point where it can still be changed.
            # Reported, never repaired: this stage holds no authorship standing.
            result["vocabulary"] = vocabulary.scan(
                "\n".join(t for _, t in artifact.text_units(doc))
                + "\n" + "\n".join(str(v) for v in artifact.cover_facts(doc, given_title).values())
            )

            html = build_html(doc, css, state_label, title, given_title)
            html_path = os.path.join(out_dir, f"{stem}.html")
            with open(html_path, "w", encoding="utf-8") as f:
                f.write(html)
            result["html_path"] = html_path
            result["html_standing"] = (
                "an ARTIFACT, not scaffolding — a LOCAL CONVENTION of this deployment. If the "
                "engine is missing or fails, this file plus a recorded reason is a COMPLETE "
                "result, which is what removes the pressure to produce a degraded PDF."
            )

            # Member 1, AGAINST: hold the input inventory beside what was actually laid out.
            page.set_content(html, wait_until="load")
            laid_out = page.evaluate("() => document.body.innerText")
            result["against_render"] = losscheck.compare_against_render(
                artifact.text_units(doc), laid_out,
                flattened=artifact.is_flattened(doc))
            result["css"] = css
        finally:
            browser.close()
    return result


def render_pdf(html_path: str, pdf_path: str, *, title: str | None,
               state_label: str | None) -> None:
    """Produce the PDF. Page furniture goes through the protocol's templates, not through CSS.

    `counter(page)` and CSS-declared headers/footers are unusable in headless Chromium, and a
    `url()` inside an `@page` rule is silently not fetched. The protocol's own
    `header_template` / `footer_template` is the working path.
    """
    from playwright.sync_api import sync_playwright  # noqa: PLC0415

    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            page = browser.new_page()
            page.goto("file:///" + os.path.abspath(html_path).replace("\\", "/"),
                      wait_until="load")
            page.pdf(
                path=pdf_path,
                format="A4",
                print_background=True,
                display_header_footer=True,
                header_template=form.header_template(title or ""),
                # The footer carries what there is to carry: a state only if one was received, a
                # title only if one exists. It never composes a label out of nothing.
                footer_template=form.footer_template(" · ".join(
                    p for p in ((form.mark_for(state_label)[0] if state_label else None), title)
                    if p)),
                margin={"top": "25mm", "bottom": "20mm", "left": "25mm", "right": "25mm"},
            )
        finally:
            browser.close()
