"""Orchestrate approve_and_deliver_report (통합 스킬 7+8) with a PREFLIGHT-STOP.

Three ways in — the middle one is the human's, and it is a separate invocation on purpose:

    # 0. what this stage needs, present or absent, and how to supply what is not.
    #    Opens no transport, approves nothing, sends nothing, writes nothing.
    python -m core.run --preflight [--run-id <run>] [--artifact report.json] [--pdf report.pdf]

    # 1. show the reviewer what the gate requires them to see, and stop
    python -m core.run --show --artifact report.json --run-id <run>

    # 2. record the human's decision (this writes the approval record)
    python -m core.run --decide approve --reviewer "정범" --artifact report.json --run-id <run>

    # 3. deliver what was approved — refuses entry if the approval record cannot be read
    python -m core.run --deliver --artifact report.json --run-id <run> [--pdf out.pdf]

    python -m core.run --status --run-id <run>     # what has been sent, and what has not
    python -m core.run --list-runs                 # the runs 통합 스킬 2a settled

The recipient set is NOT asked for. It was settled by meeting_open_and_invite (통합 스킬 2a)
and is read from that skill's run record.

Delivery is irreversible and is this pipeline's second such act. `--deliver` sends real mail
to real people; `--dry-run` plans without sending.

REPORTING. `--show` is the reviewer's evidence and stays FULL — the gate exists to put the
grounding in front of a human, and that is a decision they must make. `--deliver` and
`--status` say only what was SENT, to WHOM, and what was BLOCKED. Everything else is already
in the trail file and the send store, which is where it belongs.

THE MESSAGE BODY IS A COVERING NOTE, NEVER THE ARTIFACT'S SERIALISATION. A recipient gets a
handful of human lines — what this is, which meeting, that the document is attached — and the
document itself travels as the ATTACHMENT. That is the ATTACH branch of
`SPLIT OR ATTACH, NEVER TRUNCATE`; a covering note truncates nothing, because the whole
document is in the file. When no rendered file is supplied there is nothing to attach, so the
document's own PROSE is carried in the message instead and the channel adapter splits it —
still never truncated, and still never JSON.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import os
import re
import sys

from . import (approval, channels, creds, dispatch, envelope, preflight, recipients, sendkey,
               trail)


# The judgment document `judge_transcript_purpose` (통합 스킬 4) writes beside the artifact records
# its own id as a table row:   | `judgment_set_id` | `jset_…` |
#
# READ THE LINE, NOT A PATTERN ACROSS IT. A first attempt matched from the key to the next
# backtick and captured the table's own `|` separator as the value — the id was "found" and it was
# punctuation. Taking the backticked tokens ON THE KEY'S LINE and dropping the key itself cannot
# make that mistake: a separator is not inside backticks.
_KEY = "judgment_set_id"
_TICKED = re.compile(r"`([^`\n]+)`")

# The ISO 8601 date/time separator, matched ONLY where it separates a date from a time. A bare
# `T` anywhere else in the string is a letter in somebody's words, not a separator.
_ISO_SEP = re.compile(r"(?<=\d)T(?=\d)")


def _id_on_key_line(text: str) -> str | None:
    for line in text.splitlines():
        if _KEY not in line:
            continue
        for tok in (t.strip() for t in _TICKED.findall(line)):
            if tok and tok != _KEY:
                return tok
        # No backticks on the row — take the last non-empty cell instead.
        cells = [c.strip() for c in line.split("|") if c.strip() and c.strip() != _KEY]
        if cells:
            return cells[-1]
    return None


def judgment_id_beside(artifact_path: str) -> tuple[str | None, str | None]:
    """The judgment run's id, READ from the judgment document sitting beside the artifact.

    WHY THIS IS NOT LEFT TO THE OPERATOR. The trail asks which judgment run produced this
    report. The answer exists — the judgment document records it — but it reached the trail only
    when somebody remembered to type `--ai-run-id`. On a real run nobody did, and the trail
    closed with the question unanswered while the value sat on disk two directories away. A fact
    that is present and recoverable should not depend on being retyped.

    NOTHING IS INVENTED. No judgment document, no readable id, no guess: this returns None and
    the trail records the NAMED GAP exactly as it did before. An operator's explicit
    `--ai-run-id` always wins — this only fills a hole, and never overrules an answer.
    """
    if not artifact_path:
        return None, None
    stem = re.sub(r"\.(content|report_content)\.json$|\.json$", "", artifact_path)
    for candidate in (f"{stem}.judgment.md", f"{artifact_path}.judgment.md"):
        if not os.path.exists(candidate):
            continue
        try:
            with open(candidate, encoding="utf-8") as f:
                found = _id_on_key_line(f.read())
        except OSError:
            continue
        if found:
            return found, candidate
    return None, None


def _load_artifact(path: str) -> dict:
    """Read the artifact 통합 스킬 5/6 handed over.

    `utf-8-sig` rather than `utf-8`: this is the one file that comes from OUTSIDE this
    package, and Windows tooling routinely writes a UTF-8 BOM. `utf-8-sig` reads both — a
    BOM-prefixed file and a plain one — so a byte-order mark is not a reason to refuse an
    approved report.
    """
    if not os.path.isfile(path):
        raise SystemExit(f"STOP — no artifact at {path}")
    with open(path, encoding="utf-8-sig") as f:
        if path.lower().endswith(".json"):
            try:
                return json.load(f)
            except json.JSONDecodeError as e:
                raise SystemExit(f"STOP — {path} is not readable JSON: {e}")
        return {"artifact_id": os.path.basename(path), "kind": "unknown",
                "body": f.read(), "state": "draft"}


# --------------------------------------------------------------------------------------
# The message a person actually reads.
#
# THE DEFECT THIS REPLACES: the old `_body_of` fell through to `json.dumps(artifact)` for any
# artifact without a `body` key — and the artifact this pipeline actually produces carries
# `sections`, not `body`. Recipients received the whole artifact serialised, escaped newlines
# and all. The PDF attached correctly and the body ruined it.
#
# There is now NO serialising branch anywhere below, under any fallback. The worst case is a
# short correct sentence naming the document.
# --------------------------------------------------------------------------------------

# Where the document's human title may be found. The upstream stage carries `title`; the
# others are accepted rather than demanded, because a key name is not worth a broken subject.
TITLE_KEYS = ("title", "document_title", "report_title", "heading", "name")


def _text_of(value) -> str:
    return value.strip() if isinstance(value, str) and value.strip() else ""


def _title_of(artifact: dict) -> str:
    """The document's own human title, if it carries one. Never an id, never a kind token."""
    for k in TITLE_KEYS:
        t = _text_of(artifact.get(k))
        if t:
            return t
    return ""


def _document_text(artifact: dict) -> str:
    """The document's own PROSE as plain text — never a serialisation.

    Used only where there is no rendered file to attach: something has to carry the document,
    and the channel adapter splits it rather than trimming it.
    """
    parts: list[str] = []
    for k in ("body", "content", "markdown", "text"):
        t = _text_of(artifact.get(k))
        if t:
            parts.append(t)
            break
    else:
        for sec in artifact.get("sections") or []:
            if isinstance(sec, dict):
                h = _text_of(sec.get("heading"))
                if h:
                    parts.append(h)
                for key in ("body", "content", "text", "markdown"):
                    t = _text_of(sec.get(key))
                    if t:
                        parts.append(t)
                        break
            else:
                t = _text_of(sec)
                if t:
                    parts.append(t)

    # The candour parts sit at the BACK of the document and are carried with it. Dropping them
    # here would be truncation performed one layer above the adapter that refuses it.
    for part, label in (("open_questions", ("열린 질문", "Open questions")),
                        ("unsupported_claims", ("근거가 확인되지 않은 서술",
                                                "Claims without evidence"))):
        rows = []
        for item in artifact.get(part) or []:
            if isinstance(item, dict):
                for key in ("question", "claim", "text", "body"):
                    t = _text_of(item.get(key))
                    if t:
                        rows.append(t)
                        break
            else:
                t = _text_of(item)
                if t:
                    rows.append(t)
        if rows:
            head = label[0] if _korean("".join(parts) or "가") else label[1]
            parts.append(head + "\n" + "\n".join(f"- {r}" for r in rows))

    return "\n\n".join(parts).strip()


def _korean(text: str) -> bool:
    return any(0xAC00 <= ord(ch) <= 0xD7A3 or 0x1100 <= ord(ch) <= 0x11FF for ch in text)


def _language(*texts: str) -> str:
    """The language the report is written in, when that is determinable.

    Determinable from the document's own words. When there are no words at all it is NOT
    determinable, and the operator's language is the honest default — the minimal fallback
    message below is written in it.
    """
    joined = "".join(t for t in texts if t)
    if _korean(joined):
        return "ko"
    return "en" if joined.strip() else "ko"


def _when(recipient_set: dict) -> str:
    """The meeting's time, IN THE READER'S OWN CLOCK. An unparsable value is simply not shown.

    THE DEFECT THIS REPLACES. A UTC instant used to go out verbatim — `2026-07-30 02:15:00 UTC`
    in the message body, while the PDF cover of the SAME delivery said
    `2026년 7월 30일 오전 11시 15분`. Both were correct and both named the same instant, and the
    recipient was left to work that out. Two clocks in one delivery is a puzzle, not a fact.

    The stored records are NOT touched by this. `decided_at`, `reserved_at`, `settled_at` and the
    trail keep their machine form; this is the one place a human reads a time, and it is the only
    place converted.

    Conversion is arithmetic on a stated offset, not a guess: a value that says `Z` or names an
    offset is shifted into local time and LABELLED with the zone it is being shown in. A value
    carrying no zone at all is shown exactly as written and labelled with nothing — inventing a
    zone for it would be asserting something the upstream record never said.
    """
    raw = _text_of(recipient_set.get("meeting_start"))
    if not raw:
        return ""
    try:
        moment = _dt.datetime.fromisoformat(raw.replace("Z", "+00:00").replace("z", "+00:00"))
    except ValueError:
        # Unparsable: shown AS WRITTEN, claimed as nothing.
        #
        # `raw.replace("T", " ")` used to stand here, meaning to soften the ISO separator in
        # `2026-07-30T11:15`. It replaced EVERY capital T: `sometime Thursday` reached the
        # recipient as `sometime  hursday`, and `TBD` as ` BD`. The separator is a POSITION, not a
        # letter — it only ever sits between a date and a time — so it is replaced there or not at
        # all, and every other T is somebody's word.
        return _ISO_SEP.sub(" ", raw, count=1)
    if moment.tzinfo is None:
        return moment.strftime("%Y-%m-%d %H:%M")   # no zone stated, so none is invented
    local = moment.astimezone()
    label = local.strftime("%Z") or local.strftime("%z")
    return f"{local.strftime('%Y-%m-%d %H:%M')} {label}".strip()


def subject_for(artifact: dict, recipient_set: dict, lang: str | None = None) -> str:
    """The subject line a person reads.

    The document's own title first, the meeting's topic second, a generic name last. **No
    internal kind token, no run id, no artifact id** — none of the three is anything a
    recipient can do anything with, and the first of them used to lead the line.
    """
    lang = lang or _language(_title_of(artifact), _text_of(recipient_set.get("topic")),
                             _document_text(artifact))
    return (_title_of(artifact)
            or _text_of(recipient_set.get("topic"))
            or ("회의 보고서" if lang == "ko" else "Meeting report"))


def message_body(artifact: dict, recipient_set: dict, *,
                 attachment_path: str | None = None,
                 approval_record: dict | None = None) -> str:
    """A SHORT HUMAN MESSAGE. Never the artifact, in any form, under any fallback.

    WHO APPROVED IT, AND WHEN — and NOT that it is a draft.

    This body used to end with *"this document is a draft"* whenever the artifact's own `state`
    said `draft`, and that line went out on a report a named reviewer had explicitly approved. It
    was false at the moment it was read. The artifact's `state` is the state of the DRAFT that was
    composed; it is not the standing of the thing in the recipient's hands, because nothing reaches
    a recipient at all until the gate opens, and the gate opens only on an approval.

    So the draft line is gone, and what a recipient is told instead is the fact that actually
    holds: an identified person approved this, and when. Where no approval record is supplied
    NOTHING is claimed either way — the line is simply absent, never replaced by a guess and never
    replaced by the old draft sentence.
    """
    title = _title_of(artifact)
    topic = _text_of(recipient_set.get("topic"))
    doc = _document_text(artifact)
    lang = _language(title, topic, doc)
    when = _when(recipient_set)
    attached = os.path.basename(attachment_path) if attachment_path else ""

    reviewer = _text_of((approval_record or {}).get("reviewer"))
    decided = _text_of((approval_record or {}).get("decided_at"))
    if decided:
        decided = _ISO_SEP.sub(" ", decided, count=1)[:16]

    if not (title or topic):
        # Genuinely nothing to name. Still a sentence a person can read.
        note = ("첨부된 문서를 확인해 주세요." if lang == "ko"
                else "Please see the attached document.")
        head = [note] if attached else [
            ("아래 문서를 확인해 주세요." if lang == "ko"
             else "Please see the document below.")]
    elif lang == "ko":
        head = ["안녕하세요.", "", "아래 문서를 보내드립니다.", ""]
        if title:
            head.append(f"  문서: {title}")
        if topic:
            head.append(f"  회의: {topic}")
        if when:
            head.append(f"  일시: {when}")
        head.append("")
        head.append(f"문서 전문은 첨부된 {attached} 파일에 있습니다." if attached
                    else "문서 전문은 이 메일 본문에 이어집니다.")
        if reviewer:
            head.append(f"검토·승인: {reviewer}" + (f" ({decided})" if decided else ""))
        head += ["", "감사합니다."]
    else:
        head = ["Hello,", "", "Please find the document below.", ""]
        if title:
            head.append(f"  Document: {title}")
        if topic:
            head.append(f"  Meeting:  {topic}")
        if when:
            head.append(f"  Date:     {when}")
        head.append("")
        head.append(f"The full document is in the attached file {attached}." if attached
                    else "The full document follows in this message.")
        if reviewer:
            head.append(f"Reviewed and approved by {reviewer}"
                        + (f" on {decided}." if decided else "."))
        head += ["", "Regards,"]

    body = "\n".join(head).strip()
    if attached or not doc:
        return body
    # Nothing to attach: the document's own prose travels in the message, WHOLE. The adapter
    # splits it if a channel is too small. It is never trimmed and never serialised.
    return body + "\n\n" + ("—" * 20) + "\n\n" + doc


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="core.run")
    ap.add_argument("--run-id", help="the run this delivery belongs to")
    ap.add_argument("--meeting", help="find 2a's run record by meeting number instead")
    ap.add_argument("--artifact", help="the report artifact from 통합 스킬 5/6")
    ap.add_argument("--pdf", help="a rendered file to attach (통합 스킬 6's output)")
    ap.add_argument("--subject", default=None)
    ap.add_argument("--show", action="store_true", help="render the reviewer's grounding, then stop")
    ap.add_argument("--decide", choices=approval.DECISIONS, help="record the human's decision")
    ap.add_argument("--reviewer", help="the IDENTIFIED reviewer — required with --decide")
    ap.add_argument("--note", default=None)
    ap.add_argument("--deliver", action="store_true", help="send to the approved recipients")
    ap.add_argument("--dry-run", action="store_true", help="plan the sends without sending")
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--telegram-chat", action="append", default=[])
    ap.add_argument("--discord-webhook", action="append", default=[])
    ap.add_argument("--list-runs", action="store_true")
    ap.add_argument("--preflight", action="store_true",
                    help="name every input this stage needs — present or absent — what each is "
                         "for, and how to supply the missing ones. Opens no transport, approves "
                         "nothing, sends nothing")
    ap.add_argument("--transcript-id", default=None,
                    help="which transcript this report came from — supply it when the "
                         "artifact does not carry it (trail question 2)")
    ap.add_argument("--ai-run-id", default=None,
                    help="which AI/judgment run produced the material — supply it when the "
                         "artifact does not carry it (trail question 3)")
    args = ap.parse_args(argv)

    if args.preflight:
        # Deliberately BEFORE the run-record lookup below: that lookup STOPS on a missing
        # record, and a surface that exists to say what is missing may not itself be stopped
        # by the thing being missing.
        chk = preflight.checklist(run_id=args.run_id, meeting=args.meeting,
                                  artifact_path=args.artifact, pdf_path=args.pdf)
        print("\n".join(preflight.report(chk)))
        return 0 if chk["can_run"] else 2

    if args.list_runs:
        rows = recipients.list_runs()
        if not rows:
            print("no run records found from 통합 스킬 2a")
            return 1
        for r in rows:
            print(f"  {r['run_id']}  meeting {r['meeting_number']}  "
                  f"invitees {r['invitee_count']}  — {r['topic']}")
        return 0

    if args.status:
        if not args.run_id:
            print("STOP — --status needs --run-id")
            return 2
        st = sendkey.status(args.run_id)
        # Short by discipline: what was sent, to whom, what is unresolved. The full rows are
        # in the store on disk and that is where they belong.
        for r in st["rows"]:
            if r["state"] == sendkey.SETTLED:
                print(f"  {r['outcome']:<9} {r['channel']} -> {r['target']}")
        for r in st["rows"]:
            if r["state"] != sendkey.SETTLED:
                print(f"  UNKNOWN   {r['channel']} -> {r['target']}  "
                      f"(reserved, never settled — the send may have happened)")
        print(f"{st['settled']} settled, {st['reserved_without_outcome']} unresolved  "
              f"— {st['store_path']}")
        return 0

    record = recipients.load_run(run_id=args.run_id, meeting_number=args.meeting)
    if record is None:
        print("STOP — no run record from 통합 스킬 2a matched. The recipient set is NOT")
        print("       re-elicited here; it was settled when the meeting was opened.")
        print("       Try:  python -m core.run --list-runs")
        print("       Or:   python -m core.run --preflight   — every input this stage needs,")
        print("             present or absent, and where each missing one comes from.")
        return 2
    rset = recipients.recipient_set(record)
    run_id = args.run_id or record.get("run_id")

    if not args.artifact:
        print("STOP — give --artifact (the report from 통합 스킬 5/6)")
        return 2
    artifact = _load_artifact(args.artifact)

    # ---- what the reviewer must be shown, before any decision ----
    if args.show:
        print(json.dumps(approval.grounding(artifact), ensure_ascii=False, indent=2))

        # The outgoing text, read for what should not leave with it. NOT a new stopping point:
        # the reviewer is already standing here, and this is one more thing on the screen they
        # are already reading. Scanned as it will actually go out — subject and body, exactly
        # what dispatch will hand the transport.
        scan = envelope.scan(subject_for(artifact, rset),
                             message_body(artifact, rset, attachment_path=args.pdf,
                                          approval_record=approval.load(run_id)))
        print("\nwhat is about to leave, scanned:")
        for line in envelope.lines(scan):
            print(f"  {line}")

        print(f"\nrecipients settled by 통합 스킬 2a ({rset['count']}):")
        for r in rset["recipients"]:
            mark = "  (invitation bounced)" if r["invitation_outcome"] == "bounced" else ""
            print(f"  - {r['address']}{mark}")
        print("\nNothing was decided and nothing was sent. Record a decision with --decide.")
        return 0

    # ---- record the human's decision ----
    if args.decide:
        if not args.reviewer:
            print("STOP — --decide requires --reviewer. 'Someone approved it' is not what")
            print("       the gate says; the reviewer must be IDENTIFIED.")
            return 2
        try:
            rec = approval.record_decision(
                run_id=run_id, artifact=artifact, reviewer=args.reviewer,
                decision=args.decide, grounding_shown=True, note=args.note)
        except approval.GateClosed as e:
            print(f"STOP — {e}")
            return 2
        print(json.dumps({k: rec[k] for k in
                          ("run_id", "reviewer", "decision", "decided_at", "releases",
                           "routing")}, ensure_ascii=False, indent=2))
        if not rec["releases"]:
            print("\nnothing is released. reject routes to feedback, which LEAVES this")
            print("composite — it is not a delivery outcome and not a failure of this run.")
        return 0

    # ---- deliver ----
    if not args.deliver:
        print("STOP — choose one: --preflight, --show, --decide <d>, --deliver, --status, "
              "--list-runs")
        return 2

    # The credential posture is only worth a line where it BLOCKS or where it costs a
    # destination. A channel that resolved needs no announcement.
    post = creds.posture()
    if post["blocking"]:
        print(f"STOP — {post['blocking_reason']}")
        return 2

    extra = ([{"channel": "telegram", "target": c} for c in args.telegram_chat] +
             [{"channel": "discord", "target": w} for w in args.discord_webhook])

    # ---- is there a send store this process is NOT going to read? ----
    # The exactly-once guarantee rests on finding what an earlier run wrote. Where it cannot, it
    # does not fail loudly — it reads an absent store as "nothing was sent" and sends again. So
    # the places a store could be standing are looked at BEFORE anything goes out, and a store
    # found elsewhere STOPS the run. It is never read from, never merged, and never adopted:
    # choosing which record of an irreversible act to believe is the operator's, not this
    # process's.
    stray = sendkey.stores_elsewhere(run_id)
    if stray and not args.dry_run:
        print("STOP — a send store for this run exists where this process does not read.")
        for p in stray:
            print(f"  {p}")
        print(f"  This process reads: {sendkey.store_path(run_id)}")
        print("  Proceeding would read an absent store as 'nothing was sent' and could deliver a")
        print("  second copy to a real person. Nothing was sent and no key was reserved.")
        print("  Point DELIVERY_RUN_DIR at the directory that holds the run's own store, or")
        print("  confirm it is genuinely absent — this stage will not choose between them.")
        return 2

    subject = args.subject or subject_for(artifact, rset)
    # The approval record is READABLE here or this path was never reached: the dispatch
    # gate refuses entry without one. So the body can name who approved, from the record
    # itself rather than from anything supplied on the command line.
    body = message_body(artifact, rset, attachment_path=args.pdf,
                        approval_record=approval.load(run_id))

    # ---- the one refusal, checked on the bytes that are actually about to go ----
    # An approval releases what the reviewer approved. It does not release a HOST TOKEN: whoever
    # receives a `start_url` takes the meeting as its host, and there is no report in which that
    # was what anyone meant. Everything else this scan finds was reported on the grounding screen
    # and is the reviewer's to judge — only this one thing is refused, and it is refused even
    # here, after an approval, because an approval cannot have meant it.
    out_scan = envelope.scan(subject, body)
    if out_scan["must_not_send"]:
        print("STOP — the outgoing text carries a host entry link or its token.")
        for line in envelope.lines(out_scan):
            print(f"  {line}")
        print("  Nothing was sent and no send key was reserved. This is not overridable by an")
        print("  approval: the reviewer approved a report, not the handing over of meeting")
        print("  control. Re-compose without it, or send the join URL — never the start URL.")
        return 2
    if out_scan["noticed"] and not args.dry_run:
        # Reported once more at the moment of sending, because the grounding screen may have
        # been read some time ago. Nothing is blocked by it.
        print("in the outgoing text (reported, not blocking): "
              + " · ".join(f"{k} {v}" for k, v in sorted(out_scan["counts"].items())))

    try:
        result = dispatch.dispatch(
            run_id=run_id, artifact=artifact, recipient_set=rset, subject=subject,
            body=body, attachment_path=args.pdf,
            extra_destinations=extra, dry_run=args.dry_run)
    except approval.GateClosed as e:
        print(f"STOP — {e}")
        print("Nothing was sent. Record a decision first with --decide.")
        return 2

    if args.dry_run:
        # A dry run exists so a human can decide whether to send. That is a decision, so the
        # message itself is shown — it is the thing being decided about.
        print(f"subject: {subject}")
        print("body:")
        for line in body.splitlines():
            print(f"  | {line}")
        print(f"\nwould send to {len(result['attempted'])}: "
              + ", ".join(f"{r['channel']}:{r['target']}" for r in result["attempted"]))
        _print_blocked(result)
        print("dry run — nothing was sent, nothing was reserved.")
        return 0

    # The operator's own value always wins. Only where none was given is the judgment document
    # beside the artifact consulted — and only to fill a hole, never to overrule an answer.
    judgment_id = args.ai_run_id
    if not judgment_id:
        judgment_id, from_doc = judgment_id_beside(args.artifact)
        if judgment_id:
            print(f"  judgment run read from {os.path.basename(from_doc)}: {judgment_id}")

    closed = trail.close(run_id=run_id, recipient_set=rset,
                         approval_record=approval.load(run_id),
                         dispatch_result=result, artifact=artifact,
                         transcript_artifact_id=args.transcript_id,
                         judgment_id=judgment_id)

    for r in result["attempted"]:
        print(f"  {r.get('outcome','?'):<9} {r['channel']} -> {r['target']}")
    _print_blocked(result)
    print(f"trail CLOSED — {closed['answered']}/7 answered, {closed['gap_count']} gaps"
          + (f", unanswered: {', '.join(closed['unanswered'])}" if closed["unanswered"] else "")
          + f"  — {closed['path']}")
    return 0


def _print_blocked(result: dict) -> None:
    """What did NOT go out, and why. The rest of the dispatch record is on disk."""
    for r in result.get("not_attempted", []):
        print(f"  BLOCKED   {r.get('channel')} -> {r.get('target')}: not attempted "
              f"({r.get('gap')})")
    for r in result.get("skipped_exactly_once", []):
        print(f"  NOT RESENT {r.get('channel')} -> {r.get('target')} "
              f"({r.get('state')} under the send key)")


if __name__ == "__main__":
    raise SystemExit(main())
