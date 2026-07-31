# Zoom Meeting Report Pipeline

**This skill was not written. It was derived.**

Every rule in it — including the ones that make it refuse to do things — came out of a chain that
starts at a source document and ends at executable behaviour, one stage at a time, with no stage
skipped and none taken from memory. The chain is public: it lives in
[Zoom_Meeting_Report_System](https://github.com/JeongWoobin335/Zoom_Meeting_Report_System) *(companion repository)*,
where any constraint below can be traced back to the paragraph that produced it.

What the derivation happened to produce, in this domain, is a pipeline that takes one Zoom meeting
and returns one delivered report.

---

## What it does

One command runs eight sealed stages in order, resuming from disk if the run was interrupted:

| # | stage | 통합 스킬 | what it settles |
|---|---|---|---|
| 1 | `credential_access_foundation` | 1 | credential custody and the Zoom app / MCP access surface — **writes no file** |
| 2 | `meeting_open_and_invite` | 2a | opens the run, mints the run id, settles the invitee set, invites |
| 3 | `bot_join_and_capture` | 2b | joins as a **visible participant bot** and captures audio |
| 4 | `transcribe_captured_audio` | 3 | one sealed transcript artifact with its evidentiary ceiling stated inside it |
| 5 | `judge_transcript_purpose` | 4 | what kind of output this material should become — **or a named decline** |
| 6 | `compose_report_content` | 5 | fills that kind's form with actual content, plus a composition record |
| 7 | `format_and_render_report` | 6 | applies a form and renders one PDF **without changing what it says** |
| 8 | `approve_and_deliver_report` | 7+8 | one human decision, then delivery, then the run's record is **closed** |

The stages are composites in their own right — 9, 6, 3, 9, 7, 5, 4 and 4 member skills respectively,
each invoked unchanged. The top-level skill invokes **nothing but those eight**, through 15 generated
edge callers, in one owning context. It records no meeting, transcribes nothing, judges nothing,
writes no sentence of the report, renders nothing and sends nothing. **Files written by the top-level
composite: 0.**

## What it refuses to do

This is the part that came out of the derivation rather than out of a feature list. Each refusal
traces to a named node in the companion repository.

- **Nothing is sent without an explicit approval from an identified reviewer.** Delivery is held
  closed by default; "someone approved it" is rejected — the reviewer must be named, and the approval
  record is written to disk *before* anything is routed. → `HUMAN_REVIEW_APPROVAL_GATE`
- **A claim it cannot ground is dropped from the document, not softened.** The drop is recorded
  beside the report, against the clause it failed. The document does not mention that anything was
  dropped. → `TRANSCRIPT_EVIDENCE_CLAIM`
- **A speaker it cannot attribute gets no field at all** — not "unknown", not an empty heading. A
  self-introduction inside a transcript is recognizer output, not attribution. → `SPEAKER_ATTRIBUTION_BASIS`
- **The invitee list is never used as attendance.** Two different facts. → `MEETING_MINUTES_RECORD`
- **`delivered` never means "the person was reached."** The record's subject is an *address*, bounded
  by a time, carrying its limit. Silence after a send guarantees nothing. → `RECIPIENT_REACHABILITY_CLAIM`
- **The PDF makes no state claim on its face.** Delivery is closed by default, so a PDF that reaches
  anybody was already approved — a `DRAFT` mark could only leave stamped on an approved document.
  Approval is recorded *beside* the file — an approval record written to disk before anything is
  routed, and the reviewer named in the message body — so that the bytes reviewed and the bytes
  delivered are one file.
- **A missing render engine yields HTML plus a recorded reason as a *complete* result**, never a
  degraded PDF. → `SILENT_RENDER_LOSS`
- **The bot is a visible participant.** Its display name is asked for every run and is never
  defaulted — that name is the entire consent basis toward the other participants.
- **A run in which nothing was refused should be read as a failure.**

## What a real run refused

From one actual delivery, recorded in the judgment and composition documents beside the report:

```
declines fired              : none of the four causes
kinds blocked on merit      : 2   one because the subject question was answered
                                  "what was said" rather than "what the body did";
                                  one because the discussion that kind requires
                                  never took place
purposes marked unroutable  : 4   each with a reason that has content,
                                  never a bare flag
claims dropped              : 8   each recorded against the clause it failed —
                                  attribution to a named person ·
                                  an attendee roster ·
                                  a quantitative claim asserted as fact ·
                                  prescriptive statements about unreleased products ·
                                  a quotation asserted as fact ·
                                  a claim resting only on broken recognizer output ·
                                  a statement about audio the transcript withheld ·
                                  procedural instruction the material did not carry
absences said, three states : "no decisions" (not "none generated") ·
                                  "no action items" (not "omitted") ·
                                  "speakers unidentifiable" (a standing condition) ·
                                  "attendance underivable"
audit gaps, each categorised: 4   two missing ids · one boundary · one terminal
```

The seven-question audit trail closed with five answered and four gaps, each named by category.
**That trail is the only evidence the discipline ran** — an irreversible act leaves the same trace
outside whether it ran or not, so the proof is what was *not* sent.

---

## Requirements

- **Windows.** Credential storage uses `setx` and the User registry. Everything else is portable;
  this is the one hard dependency.
- **Python 3.11+**, plus `playwright` (`playwright install chromium`) and `PyAudioWPatch`.
- **A Zoom app with the Meeting SDK enabled.** The Meeting SDK key/secret is a **different
  credential class** from a Server-to-Server OAuth token — an S2S token does not authenticate a join,
  and fails it in a way that looks like a bug. Both are required.
- **An SMTP account** for invitations and delivery. For Gmail, an **app password**, not the account
  password.
- Telegram and Discord are optional. Absent, they are written into the record as **named gaps** and
  block nothing.

## Setup

Copy the `zoom_meeting_report_pipeline_skill/` folder from this repository into your skills
registry, so that its `SKILL.md` sits exactly one level below the registry root:

```
~/.claude/skills/zoom_meeting_report_pipeline_skill/SKILL.md
```

Then **point the skill at your credentials file** — say where it is, and that is the whole of it. The
skill reads the file, tells you which names it found and which are still missing, and stores them.
**No value is ever printed back**, and none is written into this repository.

The file is `KEY=VALUE`, one per line:

```
ZOOM_ACCOUNT_ID=...
ZOOM_CLIENT_ID=...
ZOOM_CLIENT_SECRET=...
ZOOM_MEETING_SDK_KEY=...
ZOOM_MEETING_SDK_SECRET=...
SMTP_HOST=smtp.gmail.com
SMTP_USER=you@gmail.com
SMTP_PASSWORD=...          # Gmail: an APP PASSWORD, not the account password
SMTP_FROM=you@gmail.com
TELEGRAM_BOT_TOKEN=...     # optional
```

`SMTP_PORT` defaults to 587 and is not a secret. The four `SMTP_*` names are one group — supply all
four or none.

## Running it

Invoke the skill. It announces the whole route once, previews the five questions it will ask later
(**requiring no answer**), reads how far the run has already got from what the stages wrote to disk,
and starts at the first unfinished stage.

The five questions stay with the stage that needs them, and are asked at the moment that stage runs:

| | question | asked by |
|---|---|---|
| 1 | the bot's display name | stage 3, immediately before the join — **never defaulted** |
| 2 | recognizer checkpoint and meeting language | stage 4 |
| 3 | target audience | stage 6, **after the meeting has happened** |
| 4 | consent basis and redaction | stage 6, **blocking** |
| 5 | reviewer name and decision | stage 8 — nothing is sent without it |

Questions 3 and 4 cannot honestly be answered before the meeting happened, which is why nothing is
front-loaded at entry.

### Resuming

The only genuine break is the wait until meeting time, and it is expressed as a **file**, never as a
held session. Stage 2 finalizes a durable run record and ends; the process may exit, the session may
end. On re-entry the same probe runs and the run resumes at the first unfinished stage. **Four
seconds and four days are the same read** — the skill cannot tell them apart, because it never asks.

## Where the output lands

Inside each stage's own folder by default, overridable per stage:

| stage | env var | default |
|---|---|---|
| 2a | `MEETING_RUN_DIR` | `<stage>/_runs` |
| 2b | `MEETING_CAPTURE_DIR` | `<stage>/_sessions` |
| 6 | `REPORT_RENDER_DIR` | `<cwd>/_renders` |
| 7+8 | `DELIVERY_RUN_DIR` | `<stage>/_deliveries` |

---

## Licence

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 Woobin Jeong.

## Companion repository

[Zoom_Meeting_Report_System](https://github.com/JeongWoobin335/Zoom_Meeting_Report_System) — the knowledge vault this
skill was derived from. 63 source documents → 50 identities → 250 derivation files → 130 skills → 86
recorded deployments. If you want to know why any rule above exists, it is answered there.
