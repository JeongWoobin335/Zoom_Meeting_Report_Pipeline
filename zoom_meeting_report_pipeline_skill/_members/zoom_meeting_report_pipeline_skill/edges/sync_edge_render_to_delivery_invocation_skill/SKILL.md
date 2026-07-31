---
name: sync_edge_render_to_delivery_invocation_skill
description: "Edge invocation caller for sync edge E15, format_and_render_report -> approve_and_deliver_report (positions 7 -> 8, spine, span 1). Carries the rendered PDF ATTACHED WHOLE with its same-stem .html and render record. A missing or failed engine yields HTML plus a recorded reason as a COMPLETE result, not a degraded one. This is the ATTACH branch of SPLIT OR ATTACH, NEVER TRUNCATE — the document is never serialised into a message body. Discharges and STOPS. Calls both composites UNCHANGED."
---

# sync_edge_render_to_delivery_invocation_skill

Caller skill owning the sync calling behavior of edge **E15** — positions **7 → 8**, spine, span 1. It does
not modify either composite; it sequences them and preserves `finalize_then_read_before_proceed`.

## THREE SAME-STEM FILES, AND ALL THREE ARE THE PAYLOAD

Position 7 emits `<stem>.html` · `<stem>.pdf` · `<stem>_render_record.json`, and the producer names its own
reader: *"the three same-stem files `approve_and_deliver_report` (통합 스킬 7+8) attaches."*

The PDF **makes no state claim on its face.** The state the draft declares is read and written to the
render record; it is **not stamped**, and its absence from the page is **SETTLED, NOT MISSING**. The
reviewer at position 8 reads THIS PDF in order to decide, and delivery is closed by default — so a PDF
that reaches anybody has already been approved, and a `DRAFT` mark could only leave here stamped on an
approved document. **Approval travels BESIDE this payload, never on it**: the approval record position 8
writes before it routes anything, and the reviewer named in the message body. That is what keeps **the
bytes reviewed and the bytes delivered ONE file** — a document re-rendered to carry its own decision is
no longer the document that was decided on.

**A missing or failed engine yields HTML plus a recorded reason as a COMPLETE result, not a degraded PDF.**
**That too is a finalized payload**, and this caller carries it as one rather than treating it as a failure
or substituting a re-render. **The font-embedding position (`embedded` / `embedded subset` / `referenced`)
is a STATE in the render record, never a fault** — and it has no reader here; **inventing one is forbidden
by the producer's own step 7, so this caller does not act on it** (finding G6 / S6, carried and not
repaired).

## ATTACHED, NEVER SERIALISED INTO A BODY

> *"The artifact is NEVER serialised into the body, under any fallback. This is the ATTACH branch of
> **SPLIT OR ATTACH, NEVER TRUNCATE**."*

The message body is **a short human covering note** beside the attachment — what the document is, which
meeting and when, that it is attached, and its state where genuinely applicable.

***A finalize-then-read guarantee never authorises truncating the payload to fit a channel.*** A truncating
adapter returns 200 while deleting exactly the candour sections the pipeline spent five stages preserving,
because `unsupported_claims` and `open_questions` sit at the **back** of the document. **This caller hands
the file over whole and hands over no shortened form of it.**

## this caller DISCHARGES AND STOPS

Position 8's five producers are **totally ordered**, so its in-degree-6 fan-in is **join-SHAPED, not
join-BEHAVED** — **no barrier, no ledger, no slot**, wait-for-all discharged **by the order**, invoker
designated **statically**.
**[sync_edge_compose_draft_to_delivery_invocation_skill](../sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md)
(E13) invokes.** This caller discharges before that invocation, because the PDF must be readable when the
member is entered; **its payload's USE POINT is later — when the message is shaped, at `--deliver`, inside
the still-open span.** **A read landing inside a span another caller opened is nesting, not a second
entry.**

## Procedure (sync: finalize_then_read_before_proceed)

1. **Do not invoke the producer.** `format_and_render_report` was invoked exactly once by
   [sync_edge_compose_to_render_invocation_skill](../sync_edge_compose_to_render_invocation_skill/SKILL.md)
   (E12).
2. **Confirm the three same-stem files are written and CLOSED** — `<stem>.html`, `<stem>.pdf`,
   `<stem>_render_record.json` — **or** that the engine-absent branch produced HTML plus a recorded reason.
   **Read the render record**: the loss question's answer, the pagination outcome, the font-embedding state.
   **A zero exit code answers *did the engine finish*, not *is everything still there*** — the render record
   is what answers the second, and it is read.
3. **Discharge and STOP.** Hand the `<stem>.pdf` path (or the HTML-plus-reason result) to the E13 caller,
   **to be ATTACHED at `--deliver`.** **Do not invoke position 8 here.**

## Bounds this caller holds

- **It re-renders nothing.** A `draft → approved` re-render at the same stem silently overwrites the draft
  PDF and its render record; this caller performs no render and requests none.
- **It changes nothing the document says**, does not re-paginate, and does not resolve a "does not fit"
  outcome by editing words — that outcome is **COMPLETE**, and it is reported as itself.
- **It renders no gap invisible.** A received gap is rendered **as a gap**.
- **It does not decide whether or what to send.** That is the reviewer's, behind the default-closed gate.

## Guarantee

`finalize_then_read_before_proceed`. Payload: the rendered PDF, **attached WHOLE**, with its same-stem
`.html` and render record, **making no state claim on its face** — the declared state is recorded, not
stamped, and approval travels beside this payload rather than on it. **Producer not invoked here;
consumer not invoked here.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [format_and_render_report](../../../format_and_render_report/SKILL.md), [approve_and_deliver_report](../../../approve_and_deliver_report/SKILL.md)
- reads -> [format_and_render_report](../../../format_and_render_report/SKILL.md)'s three finalized same-stem files; guarantee **E15** in zoom_meeting_report_pipeline_sync.md; payload **E15** in zoom_meeting_report_pipeline_edge.md
- writes -> the `<stem>.pdf` path, handed to [sync_edge_compose_draft_to_delivery_invocation_skill](../sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md) to be ATTACHED
- nextSkill -> [sync_edge_judgment_to_delivery_invocation_skill](../sync_edge_judgment_to_delivery_invocation_skill/SKILL.md)
- nextInput -> [judge_transcript_purpose](../../../judge_transcript_purpose/SKILL.md)'s finalized judgment document, read for its exclusion facts
- sourceInvocation -> zoom_meeting_report_pipeline_invocation.md
- edge -> **E15** `format_and_render_report -> approve_and_deliver_report` (sync, spine, 7 -> 8, span 1)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_compose_to_render_invocation_skill](../sync_edge_compose_to_render_invocation_skill/SKILL.md)
- consumerInvokedHere -> false (discharge-and-stop)
- consumerInvokedBy -> [sync_edge_compose_draft_to_delivery_invocation_skill](../sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md)
- distinctFrom -> **E13** — the PDF and the JSON are two edges. *A PDF cannot show that a field was ABSENT rather than zero.*
- feedsJoin -> none (join-SHAPED, not join-BEHAVED; no barrier, no ledger)
- memberSkillsUnchanged -> true
