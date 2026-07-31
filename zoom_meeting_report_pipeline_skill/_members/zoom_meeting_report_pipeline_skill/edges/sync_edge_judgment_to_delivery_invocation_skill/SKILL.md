---
name: sync_edge_judgment_to_delivery_invocation_skill
description: "Edge invocation caller for sync edge E11, judge_transcript_purpose -> approve_and_deliver_report (positions 5 -> 8, forward shortcut, span 3). Carries F2(a) — the judgment's EXCLUSION FACTS — to the review gate and puts them IN FRONT OF THE REVIEWER BEFORE THE DECISION, not merely before the member is entered. One of the two edges this whole authoring run exists to install. It carries information to a decision, never a new stop, and it strengthens the default-closed gate without widening it. Discharges and STOPS. Calls both composites UNCHANGED."
---

# sync_edge_judgment_to_delivery_invocation_skill

Caller skill owning the sync calling behavior of edge **E11** — positions **5 → 8**, forward shortcut, span
3. It does not modify either composite; it sequences them and preserves
`finalize_then_read_before_proceed`.

## ONE OF THE TWO FACTS THAT MUST STOP BEING THROWN AWAY

The consumer asks for this payload in its own text, and names both producers:

> *"**and say what this gate cannot see.** It reads the DRAFT. What `compose_report_content` (통합 스킬 5)
> and `judge_transcript_purpose` (통합 스킬 4) **excluded** — content dropped for missing modality, claims
> cut for want of evidence — lives in **their** records, and **no edge carries it here.** **Do not let a
> quiet gate stand in for a clean document: name that limit when you show the grounding.**"*

***"No edge carries it here" is not a refusal. It is the consumer asking for the edge, at a level where no
route over the eight existed to build one.*** **This caller is that route.**

**F2(a) — the payload, at its own grain:** which of the **four separately named declines** fired (including
`needs_user_choice`) · the **unroutable marks with reasons that have content** · the **ungroundable required
fields**, marked before emission · `dropped_claims[]`, **each against the clause it failed**.

> ***"The only evidence this composite ever ran is the refusals it wrote down."*** **A reviewer not shown
> them is deciding on a document whose refusals are invisible.**

## THE PROCEED-POINT IS TIGHTER HERE — BEFORE THE DECISION, not before the member

At every other consumer, *proceed* means the member runs. **Position 8 contains a decision**, and the
settled constraint is that the exclusion facts must be **IN FRONT OF THE REVIEWER BEFORE THE DECISION**.

> **This guarantee is discharged only if the finalized payload is read and SHOWN before the decision is
> taken** — in the same screen as the member's own `--show`, which that member deliberately exempts from its
> terseness rule (*"`--show` stays FULL … what the reviewer is shown IS the decision they must make"*) —
> **and not merely before the member is entered.**

**How that is achieved without changing the member.** The member has no flag for a judgment document, and
none is added. **This caller hands the record over as a readable path on disk** — exactly the way that
member's recipient set already arrives — and requires that it be put in front of the reviewer **alongside**
the member's own `--show` output, **before `--decide` is run**. **The member's own `--show` does the showing
of the draft's grounding; its own gate takes the decision.** Nothing in the member's procedure, roster or
caller set is touched.

## FOUR BOUNDS, restated and not loosened

1. **It changes no member.** The payload arrives at position 8's boundary as a readable path.
2. **It does not open the delivery gate.** Delivery stays **held CLOSED by default**, opened only on an
   **explicit approval from an IDENTIFIED, NAMED reviewer**, with a preflight-stop that refuses dispatch
   entry when no approval record is READABLE. ***Carrying more facts to the reviewer STRENGTHENS the gate;
   it does not widen it.*** **Nothing is sent without that approval.**
3. **It does not make the exclusion facts a BLOCK.** It carries **information to a decision**, not a new
   stop. `judge_transcript_purpose`'s decline reaches the operator as a **QUESTION** and stays one.
4. **It is not a licence to summarize.** *"Not summarized away."* The record travels **as itself**, at its
   own grain, **with each drop still attached to the clause it failed.** A finalize-then-read guarantee is
   over the WHOLE finalized payload, never over a digest of it.

## this caller DISCHARGES AND STOPS

Position 8 has **in-degree 6 from 5 distinct producers** and must be invoked **exactly once**. All five
producers are **totally ordered among themselves** along the spine, so the fan-in is **join-SHAPED, not
join-BEHAVED** — the wait-for-all is discharged **by the order**, and there is **no barrier, no ledger and
no slot**. The invoker is designated **statically**, sound here precisely because the producers are a chain.

**[sync_edge_compose_draft_to_delivery_invocation_skill](../sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md)
(E13) is the designated invoker** — its payload is the `--artifact` without which the member cannot be
entered at all. **This caller discharges FIRST and stops**, so its record is in hand when `--show` runs.

## Procedure (sync: finalize_then_read_before_proceed)

1. **Do not invoke the producer.** `judge_transcript_purpose` was invoked exactly once by the E8 caller,
   and its judgment document was already read by the E10 caller **for a different payload**. **E10 and E11
   are two guarantees over one document; neither absorbs the other.**
2. **Confirm the judgment document is still FINALIZED and READABLE at position 8's time.** Span 3 changes
   nothing: the record is durable and the read is a read.
3. **Read F2(a) whole** — the fired decline and its cause, the unroutable marks with their reasons, the
   ungroundable required fields, and `dropped_claims[]` each against its failed clause.
4. **Discharge and STOP.** Hand the path and the read facts to
   [sync_edge_compose_draft_to_delivery_invocation_skill](../sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md),
   **with the requirement that they be in front of the reviewer before `--decide` is run.**
   **Do not invoke position 8 here, and do not run `--decide` here.**

## Guarantee

`finalize_then_read_before_proceed`, **with a tighter proceed-point: read AND SHOWN BEFORE THE DECISION.**
Payload: **F2(a)**, the judgment's exclusion facts, at their own grain. **Producer not invoked here;
consumer not invoked here.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [judge_transcript_purpose](../../../judge_transcript_purpose/SKILL.md), [approve_and_deliver_report](../../../approve_and_deliver_report/SKILL.md)
- reads -> [judge_transcript_purpose](../../../judge_transcript_purpose/SKILL.md)'s finalized judgment document, directly and past positions 6 and 7; guarantee **E11** and findings **S5** / *Where "proceeds" lands at position 8* in zoom_meeting_report_pipeline_sync.md; payload **E11** and **F2** in zoom_meeting_report_pipeline_edge.md
- writes -> the exclusion-fact record path, handed to [sync_edge_compose_draft_to_delivery_invocation_skill](../sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md) for the pre-decision screen
- nextSkill -> [sync_edge_compose_record_to_delivery_invocation_skill](../sync_edge_compose_record_to_delivery_invocation_skill/SKILL.md)
- nextInput -> [compose_report_content](../../../compose_report_content/SKILL.md)'s finalized `*.composition.md`
- sourceInvocation -> zoom_meeting_report_pipeline_invocation.md
- edge -> **E11** `judge_transcript_purpose -> approve_and_deliver_report` (sync, shortcut, 5 -> 8, span 3)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_transcript_to_judgment_invocation_skill](../sync_edge_transcript_to_judgment_invocation_skill/SKILL.md)
- consumerInvokedHere -> false (discharge-and-stop)
- consumerInvokedBy -> [sync_edge_compose_draft_to_delivery_invocation_skill](../sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md)
- siblingGuaranteeOverSameDocument -> [sync_edge_judgment_to_compose_invocation_skill](../sync_edge_judgment_to_compose_invocation_skill/SKILL.md) (E10 — **not merged**)
- pairedExclusionFactEdge -> [sync_edge_compose_record_to_delivery_invocation_skill](../sync_edge_compose_record_to_delivery_invocation_skill/SKILL.md) (E14 — the other half of F2; **two records, two payloads, two guarantees**)
- feedsJoin -> none (join-SHAPED, not join-BEHAVED; no barrier, no ledger)
- memberSkillsUnchanged -> true
