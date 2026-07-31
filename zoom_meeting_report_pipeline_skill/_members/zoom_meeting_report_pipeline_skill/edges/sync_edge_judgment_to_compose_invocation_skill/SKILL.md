---
name: sync_edge_judgment_to_compose_invocation_skill
description: "Edge invocation caller for sync edge E10, judge_transcript_purpose -> compose_report_content (positions 5 -> 6, spine, span 1). Reads the finalized judgment document — the selected kind OR the NAMED DECLINE, the required sections as a MENU, and every ungroundable required field marked BEFORE emission. A named decline is a fully valid finalized payload handed over as itself, and it reaches the operator as a QUESTION, never a BLOCK. Discharges and STOPS. Calls both composites UNCHANGED."
---

# sync_edge_judgment_to_compose_invocation_skill

Caller skill owning the sync calling behavior of edge **E10** — positions **5 → 6**, spine, span 1. It does
not modify either composite; it sequences them and preserves `finalize_then_read_before_proceed`.

## THE DOCUMENT IS THE FINALIZE

`judge_transcript_purpose` **has no `core/` and writes no record file — the judgment document is its only
output.** So the finalize is the document itself: a separate `.md` emitted **beside** the sealed transcript
artifact, written and closed.

Payload, as the consumer names it: **the selected kind OR the named decline**, the **required sections as a
MENU** read from the destination's own field set, and **every ungroundable required field marked BEFORE
emission** — the only moment the question is answerable.

## A DECLINE IS A PAYLOAD, NOT A FAILURE

Four separately named decline causes exist, including `needs_user_choice`. **A named decline is a fully
valid finalized payload and must be handed over AS ITSELF** — not repaired, not re-judged, not defaulted to
a kind, and not summarized into a status line.

> ***"The only evidence this composite ever ran is the refusals it wrote down … A run in which nothing was
> refused is not a clean run. It should be read as a failure."***

**The decline reaches the operator as a QUESTION and stays one. This caller inserts no stop and removes
none.** It does not re-select the kind, and whether and how to use the decline stays position 6's call.

## this caller DISCHARGES AND STOPS

Position 6 has **in-degree 3** (E7 · E9 · E10) over a **totally ordered** producer set (positions 3 < 4 <
5), so the fan-in is **join-SHAPED, not join-BEHAVED** — the wait-for-all is discharged **by the order**,
and there is **no barrier, no ledger and no slot**. The invoker is designated **statically**, which is sound
here precisely because the producers are mutually comparable.

**[sync_edge_capture_to_compose_invocation_skill](../sync_edge_capture_to_compose_invocation_skill/SKILL.md)
(E7) invokes position 6.** This caller discharges and stops. **Nothing runs between the two, so the
guarantee — that the judgment document is finalized and read before position 6 begins — is fully
accomplished.**

## Procedure (sync: finalize_then_read_before_proceed)

1. **Do not invoke the producer.** `judge_transcript_purpose` was invoked exactly once by
   [sync_edge_transcript_to_judgment_invocation_skill](../sync_edge_transcript_to_judgment_invocation_skill/SKILL.md)
   (E8).
2. **Confirm the judgment document is WRITTEN AND CLOSED** beside the artifact. An open document may not be
   read past — a kind read before the ungroundable-field marks were made would be a menu missing the marks
   the consumer must not fill.
3. **Read it whole**: the selected kind or the named decline, the required-section MENU, the ungroundable
   marks, the unroutable marks with their reasons, and the standing declaration.
4. **Discharge and STOP.** Hand the document's path to
   [sync_edge_capture_to_compose_invocation_skill](../sync_edge_capture_to_compose_invocation_skill/SKILL.md),
   which invokes position 6 with it and with E9's artifact together. **Do not invoke position 6 here.**

## Bounds this caller holds

- **It does not judge and does not re-select the kind.** Both arrive already settled.
- **It does not fill an ungroundable field.** The **maker of a main motion** and **attendance** were marked
  before emission and stay unfilled; nothing here may fill them.
- **It does not summarize the document.** *"Not summarized away."* It travels as itself, at its own grain.
- **It is not E11.** The same document is read again by
  [sync_edge_judgment_to_delivery_invocation_skill](../sync_edge_judgment_to_delivery_invocation_skill/SKILL.md)
  for a distinct payload — the **exclusion facts to the reviewer before the decision**. **Two reads, two
  guarantees, and neither absorbs the other.**

## Guarantee

`finalize_then_read_before_proceed`. Payload: the judgment document — selected kind **or** named decline,
required sections as a MENU, ungroundable required fields marked before emission. **Producer not invoked
here; consumer not invoked here.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [judge_transcript_purpose](../../../judge_transcript_purpose/SKILL.md), [compose_report_content](../../../compose_report_content/SKILL.md)
- reads -> [judge_transcript_purpose](../../../judge_transcript_purpose/SKILL.md)'s finalized judgment document; guarantee **E10** in zoom_meeting_report_pipeline_sync.md; payload **E10** in zoom_meeting_report_pipeline_edge.md
- writes -> the judgment document's path, handed to [sync_edge_capture_to_compose_invocation_skill](../sync_edge_capture_to_compose_invocation_skill/SKILL.md)
- nextSkill -> [sync_edge_capture_to_compose_invocation_skill](../sync_edge_capture_to_compose_invocation_skill/SKILL.md)
- nextInput -> the judgment document plus E9's citable unit set, together
- sourceInvocation -> zoom_meeting_report_pipeline_invocation.md
- edge -> **E10** `judge_transcript_purpose -> compose_report_content` (sync, spine, 5 -> 6, span 1)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_transcript_to_judgment_invocation_skill](../sync_edge_transcript_to_judgment_invocation_skill/SKILL.md)
- consumerInvokedHere -> false (discharge-and-stop)
- consumerInvokedBy -> [sync_edge_capture_to_compose_invocation_skill](../sync_edge_capture_to_compose_invocation_skill/SKILL.md)
- siblingGuaranteeOverSameDocument -> [sync_edge_judgment_to_delivery_invocation_skill](../sync_edge_judgment_to_delivery_invocation_skill/SKILL.md) (E11 — **not merged**)
- feedsJoin -> none (join-SHAPED, not join-BEHAVED; no barrier, no ledger)
- memberSkillsUnchanged -> true
