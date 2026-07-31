---
name: sync_edge_compose_to_render_invocation_skill
description: "Edge invocation caller for sync edge E12, compose_report_content -> format_and_render_report (positions 6 -> 7, spine, span 1). Hands the filled draft over WHOLE, as the producer's SEVEN named fields — title, datetime, meeting_datetime, participants, summary, sections, state — never as one flat markdown blob, because a flat blob makes the consumer's loss check structurally blind. WHOLE is part of the payload. Calls both composites UNCHANGED."
---

# sync_edge_compose_to_render_invocation_skill

Caller skill owning the sync calling behavior of edge **E12** — positions **6 → 7**, spine, span 1. It does
not modify either composite; it sequences them and preserves `finalize_then_read_before_proceed`.

## WHOLE IS PART OF THE PAYLOAD

The producer: *"**Hand it over as a JSON object, and use THESE KEY NAMES.**"* The consumer's preflight
*"names the fields the draft must carry **BY NAME** … and says what each one costs when absent.
**`sections` is the blocking one:** a draft arriving as one flat blob makes the loss check **structurally
blind**."*

> **A truncated or flattened draft does not arrive smaller. It arrives with the consumer's whole-or-nothing
> discipline unrunnable.** *"A context that saw a truncated draft could not run member 1's discipline at
> all."*

**The payload is the PRODUCER'S SEVEN keys:**
`title` · `datetime` · **`meeting_datetime`** · `participants` · `summary` · `sections` · `state`.

**The roster divergence is carried, not repaired (G5 / H5 / M5 / S3).** The consumer's preflight names
**six**, omitting `meeting_datetime` — **yet its own `naming.py` consumes exactly that value**, and its
absence is the recorded cause of a silent overwrite of the draft PDF that went to the reviewer.
**This caller hands over the SEVEN. Neither sealed file is edited, and the divergence stays open.**

`participants` is present **only when the pipeline actually has them** — usually it does not, and then the
field is **simply absent**, never `unknown` and never an empty heading. **An absent field is absent, not
blank.**

## Procedure (sync: finalize_then_read_before_proceed)

1. **Do not invoke the producer.** `compose_report_content` was invoked exactly once by
   [sync_edge_capture_to_compose_invocation_skill](../sync_edge_capture_to_compose_invocation_skill/SKILL.md)
   (E7).
2. **Confirm the filled draft is FINALIZED and WHOLE** — a closed JSON object using the producer's key
   names, with `sections` present and complete. **A partial read may not be handed on.** If composition was
   **SUPPRESSED**, there is no draft: report the suppression as one line naming what would unblock it and
   **do not enter position 7.** A suppression is a suppression, not a warning.
3. **Read the seven named fields.** Do not rename, flatten, merge or serialize them into one body.
4. **Only then invoke [format_and_render_report](../../../format_and_render_report/SKILL.md) UNCHANGED,
   exactly once:** `python -m core.run --render --artifact report.json`.
   **Its own preflight names the fields BY NAME and its whole-or-nothing draft read stays live** — this
   caller does not swallow it, and a green line upstream is a convenience, never a permission.
5. Hand position 7's three same-stem outputs to
   [sync_edge_render_to_delivery_invocation_skill](../sync_edge_render_to_delivery_invocation_skill/SKILL.md)
   (E15). **Do not re-invoke position 7 there.**

## what this caller does NOT hand on

**Position 7 consumes `report.json`; it does not produce one.** Its outputs are only `<stem>.html`,
`<stem>.pdf` and `<stem>_render_record.json`. **So the JSON that reaches the review gate is position 6's
own, carried by
[sync_edge_compose_draft_to_delivery_invocation_skill](../sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md)
(E13), not a relay through here.** This caller carries the draft to the renderer and to nowhere else.

The composition record (`*.composition.md`) is **not** part of E12's payload either — it travels on
[sync_edge_compose_record_to_delivery_invocation_skill](../sync_edge_compose_record_to_delivery_invocation_skill/SKILL.md)
(E14), straight to the review gate.

## Bounds this caller holds

- **It changes nothing the document says.** Applying a form is position 7's act, and it is forbidden to
  alter the words.
- **It does not adjudicate the draft state.** `state` is handed over **as a field, set and not implied**,
  for the renderer to place on the face of the document.
- **It routes no layout pressure into the words.** The three doors — change the form, paginate differently,
  or report that the content does not fit — are position 7's, and the third is a **COMPLETE outcome**.
- **It renders nothing, re-composes nothing, and re-selects no kind.**

## Guarantee

`finalize_then_read_before_proceed`, **and WHOLE is inside the payload.** Payload: the filled draft as the
producer's seven named fields. **Producer not invoked here; consumer invoked here** (position 7 has
in-degree 1 — no barrier, direct invocation).

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [compose_report_content](../../../compose_report_content/SKILL.md), [format_and_render_report](../../../format_and_render_report/SKILL.md)
- reads -> [compose_report_content](../../../compose_report_content/SKILL.md)'s finalized filled draft, whole; guarantee **E12** and finding **S3** in zoom_meeting_report_pipeline_sync.md; payload **E12** and finding **G5** in zoom_meeting_report_pipeline_edge.md
- writes -> the single invocation of [format_and_render_report](../../../format_and_render_report/SKILL.md)
- nextSkill -> [sync_edge_render_to_delivery_invocation_skill](../sync_edge_render_to_delivery_invocation_skill/SKILL.md)
- nextInput -> [format_and_render_report](../../../format_and_render_report/SKILL.md)'s three same-stem files
- sourceInvocation -> zoom_meeting_report_pipeline_invocation.md
- edge -> **E12** `compose_report_content -> format_and_render_report` (sync, spine, 6 -> 7, span 1)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_capture_to_compose_invocation_skill](../sync_edge_capture_to_compose_invocation_skill/SKILL.md)
- consumerInvokedHere -> true (in-degree 1; no barrier)
- feedsJoin -> none
- memberSkillsUnchanged -> true
