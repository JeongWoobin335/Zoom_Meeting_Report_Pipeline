---
name: sync_edge_eduschema_to_classifier_invocation_skill
description: "Edge invocation caller for the sync edge E2 EDUCATION_MATERIAL_SCHEMA -> OUTPUT_PURPOSE_CLASSIFICATION (CROSS-LANE, Lane 2 -> Lane 1; feeds barrier J1 as slot J1.b). It invokes the producer once at fan-out F0, reads the FINALIZED choose/block gate verdict naming which clause fired plus the ten-field menu, fills its J1 slot — and then STOPS unless the whole three-slot ledger is complete. Crossing a lane boundary does NOT make this a weaker edge: it is an ordinary finalize-then-read handoff. Lane 2 does NOT close here — it is consumed again at J2. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_eduschema_to_classifier_invocation_skill

Caller skill owning the sync calling behavior of edge **E2** — a **cross-lane** handoff from Lane 2
(`education-form`) into Lane 1, and **slot J1.b** of the composite's first wait-for-all barrier. It does not
modify the atomic skills; it sequences them and preserves `finalize_then_read_before_proceed`.

## a cross-lane edge is NOT a weaker edge

Concurrency in this composite lives in the **gaps between lanes, never on a handoff**. Having become
runnable at a different moment, or from a different entry point, changes nothing about what the consumer
must have in hand before it proceeds. **E2 is sync exactly like the other nine.** No edge in this composite
is "async instead of sync".

Where the producer is incomparable with **another** producer of the same consumer, that is a fact about
those two producers, not about either edge — and it makes the consumer's obligation **stronger**, not
looser: it must have read **every** one of its producers' finalized outputs before it proceeds.

## this IS a join-feeding caller — it does not invoke its consumer on arrival

`OUTPUT_PURPOSE_CLASSIFICATION` has **in-degree 3**, and **0 of its 3 producer pairs are comparable**. Two
incomparable members can never share a chain, so this is a cross-lane reconvergence under *every* minimum
cover.

**What stops this caller invoking on its own arrival.** After discharging its read it marks slot `J1.b` in
the ledger owned by
[async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md)
and **evaluates the whole ledger**. If `J1.a` (E1) or `J1.c` (E3) is outstanding, **it stops**. It invokes
**only if it is the caller that completes the ledger**. *"My producer has finalized, so the classifier may
start"* is refused; so is *"my producer sits at position 2 in the sequence file's recorded linear
extension"*, that extension being one of exactly six and a property of an arbitrary choice.

## the producer is invoked HERE, exactly once

`EDUCATION_MATERIAL_SCHEMA` has **in-degree 0** — fed only by the composite's boundary input, which is not
an edge — and this caller dispatches it at fan-out **F0**, opening **Lane 2**.

Its second out-edge, **E5** (`EDU → TRANSCRIPT_DERIVED_MINUTES_DRAFT`), is held by
[sync_edge_eduschema_to_draft_invocation_skill](../sync_edge_eduschema_to_draft_invocation_skill/SKILL.md),
which **does not re-invoke the producer**. One invocation, two reads, two distinct payloads: a **gate
verdict** here, a **form** there.

## Lane 2 does NOT close here

**Lane 2 is consumed TWICE** — here at J1, where its choose/block gate verdict is compared as a destination,
and again at **J2**, where its ten required fields are handed over as the form to be walked (E5). Two
consumptions, two distinct payloads, two different barriers.

The lane is a **single member**, so nothing in the structure makes the second consumption visible; it is
recorded here for that reason. **A lane does not close at the first join it feeds. Lane 2 closes at J2.**
A reader that models it as ending here would silently drop E5, and with it the ten-field menu — which E7
provably cannot supply.

## why finalize-then-read is load-bearing here rather than bookkeeping

The consumer states that its confirm test *"has to be run against the **destination**"*. **Running it
against a destination whose own gate has not yet fired is not running it against a smaller destination — it
is selecting a purpose the destination may be about to refuse**, on grounds the confidence comparison cannot
express: block on a decisions-only meeting with no teaching content, on unavailable required visual
evidence, or when *"the AI would need to invent examples, policy, or product behavior not in evidence"*.

The gate is read off the **material** (choose: *"the meeting explains a concept … teaching-like transcript
language"*), not off a selected purpose, so it is evaluable **before** the selection — which is what makes
it the *"second, independent route to none of these"*.

## Procedure (sync: finalize_then_read_before_proceed; join-feeding, cross-lane)

1. **Invoke the producer exactly once**, UNCHANGED:
   [EDUCATION_MATERIAL_SCHEMA](../../../EDUCATION_MATERIAL_SCHEMA/SKILL.md). This is its single invocation
   in the composite.
2. **Confirm the producer's output is FINALIZED**, then **READ** it. The exact payload:
   - the **choose/block gate verdict** for the `education_material` kind, evaluated against this material,
     **naming which clause fired**;
   - the **ten required fields as a MENU** — `title`, `target_audience`, `learning_objectives`,
     `prerequisite_knowledge`, `modules`, `key_concepts`, `examples`, `practice_questions`,
     `source_evidence_map`, `uncertainty_review_notes` — the destination field set the consumer's question 2
     is run against.
3. **Fill slot `J1.b`** in the J1 ledger, carrying the payload just read.
4. **Evaluate the whole ledger.** If `J1.a` or `J1.c` is outstanding, **STOP here.**
5. **Only if this caller completes the ledger**, invoke
   [OUTPUT_PURPOSE_CLASSIFICATION](../../../OUTPUT_PURPOSE_CLASSIFICATION/SKILL.md) **exactly once**,
   UNCHANGED, passing all three payloads together.
6. **Keep Lane 2 OPEN.** Register with
   [async_edge_join_j2_invocation_skill](../async_edge_join_j2_invocation_skill/SKILL.md) that this lane
   still owes E5 — the ten-field **form** — to slot `J2.b`.
7. **Nothing is owed back.** `OUTPUT_PURPOSE_CLASSIFICATION -> EDUCATION_MATERIAL_SCHEMA` was **refused**
   (R3): the selected purpose is bound in the Purpose-Specific Generation Contract and consumed at 통합 5,
   not here. *"This fixes it"* — it does not fill it. **Inside this composite the payload runs the other
   way.**
8. **No sibling relay.** `EDUCATION_MATERIAL_SCHEMA ↔ DEVELOPMENT_DRAFT_SCHEMA` is refused in **both**
   directions (R7, *parallel siblings*, *"Do not read the linear neighbour 26 as an edge"*). This caller
   never routes its payload through the sibling schema and never reads the sibling's.

## Guarantee

`finalize_then_read_before_proceed` — **cross-lane, and ordinary.** The producer finalizes its gate verdict
with the clause that fired and its ten-field menu; this caller reads them finalized; the consumer proceeds
only afterwards. **Discharging this read entitles this caller to fill one slot, not to start the consumer,
and not to close its lane.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> judge_transcript_purpose_invocation.md
- reads -> judge_transcript_purpose_edge.md (payload E2), judge_transcript_purpose_sync.md (guarantee E2), judge_transcript_purpose_async.md (J1, Lane 2), judge_transcript_purpose_mode.md
- edge -> E2 EDUCATION_MATERIAL_SCHEMA -> OUTPUT_PURPOSE_CLASSIFICATION (sync, CROSS-LANE L2 -> L1; in the transitive reduction)
- producerSkill -> [EDUCATION_MATERIAL_SCHEMA](../../../EDUCATION_MATERIAL_SCHEMA/SKILL.md)
- consumerSkill -> [OUTPUT_PURPOSE_CLASSIFICATION](../../../OUTPUT_PURPOSE_CLASSIFICATION/SKILL.md)
- producerInvokedHere -> true (in-degree 0; Lane 2 opener at fan-out F0)
- consumerInvokedHere -> only if this caller COMPLETES the J1 ledger; never on its own arrival
- feedsJoin -> J1, slot J1.b
- barrierOwner -> [async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md)
- siblingSlotCallers -> [sync_edge_record_to_classifier_invocation_skill](../sync_edge_record_to_classifier_invocation_skill/SKILL.md), [sync_edge_devschema_to_classifier_invocation_skill](../sync_edge_devschema_to_classifier_invocation_skill/SKILL.md)
- sameProducerOtherEdge -> [sync_edge_eduschema_to_draft_invocation_skill](../sync_edge_eduschema_to_draft_invocation_skill/SKILL.md) (E5; second consumption of Lane 2, at J2)
- laneClosesHere -> false (Lane 2 closes at J2)
- atomicSkillsUnchanged -> true
