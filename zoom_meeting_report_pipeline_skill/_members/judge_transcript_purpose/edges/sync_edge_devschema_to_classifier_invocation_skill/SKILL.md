---
name: sync_edge_devschema_to_classifier_invocation_skill
description: "Edge invocation caller for the sync edge E3 DEVELOPMENT_DRAFT_SCHEMA -> OUTPUT_PURPOSE_CLASSIFICATION (CROSS-LANE, Lane 3 -> Lane 1; feeds barrier J1 as slot J1.c). It invokes the producer once at fan-out F0, reads the FINALIZED choose/block gate verdict with the clause that fired, the twelve-field menu and the STATED-vs-IMPLIED boundary, fills its J1 slot — and then STOPS unless the whole three-slot ledger is complete. Crossing a lane boundary does NOT make this a weaker edge. Lane 3 does NOT close here — it is consumed again at J2. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_devschema_to_classifier_invocation_skill

Caller skill owning the sync calling behavior of edge **E3** — a **cross-lane** handoff from Lane 3
(`development-form`) into Lane 1, and **slot J1.c** of the composite's first wait-for-all barrier. It does
not modify the atomic skills; it sequences them and preserves `finalize_then_read_before_proceed`.

## a cross-lane edge is NOT a weaker edge

Concurrency lives in the gaps **between** lanes, never on a handoff. **E3 is sync exactly like the other
nine**, and the consumer's obligation is *stronger* for having incomparable producers, not looser: it must
have read **every** one of them.

## this IS a join-feeding caller — it does not invoke its consumer on arrival

`OUTPUT_PURPOSE_CLASSIFICATION` has **in-degree 3** and **0 of its 3 producer pairs are comparable** — the
producer set is the composite's unique maximum antichain, the strongest form the "different groups" clause
can take.

**What stops this caller invoking on its own arrival.** After discharging its read it marks slot `J1.c` in
the ledger owned by
[async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md)
and **evaluates the whole ledger**. If `J1.a` (E1) or `J1.b` (E2) is outstanding, **it stops**. It invokes
**only if it is the caller that completes the ledger**. *"My producer has finalized, so the classifier may
start"* is refused; so is *"my producer sits at position 3 in the sequence file's recorded linear extension,
so the other two must already be done"* — that extension is one of exactly **six** and orders none of the
three sources against each other.

## the producer is invoked HERE, exactly once

`DEVELOPMENT_DRAFT_SCHEMA` has **in-degree 0** — fed only by the composite's boundary input, which is not an
edge — and this caller dispatches it at fan-out **F0**, opening **Lane 3**.

Its second out-edge, **E6** (`DEV → TRANSCRIPT_DERIVED_MINUTES_DRAFT`), is held by
[sync_edge_devschema_to_draft_invocation_skill](../sync_edge_devschema_to_draft_invocation_skill/SKILL.md),
which **does not re-invoke the producer**. One invocation, two reads, two distinct payloads: a **gate
verdict** here, a **form** there.

## Lane 3 does NOT close here

**Lane 3 is consumed TWICE** — here at J1 (gate verdict) and again at **J2** (E6, the twelve-field form).
The lane is a single member, so nothing else makes the second consumption visible. **A lane does not close
at the first join it feeds. Lane 3 closes at J2.** Modelling it as ending here would silently drop E6 and
the twelve-field menu with it.

## why finalize-then-read is load-bearing here rather than bookkeeping

Identical in form to E2 and stated by the same clause in the consumer — the confirm test *"has to be run
against the **destination**"* — but the decisive content is this producer's own: an implied requirement
*"is never written into `requirements` as stated"*. **That is a property of the kind which the consumer's
confidence comparison cannot express, so if it is not read here it is not represented at all.**

The blocks that may fire are facts about the material, available before selection and required by it:
*"requirements are mostly implied rather than stated"* (L157), conflicting decisions (L158), and *"the
output would look like a final technical spec without enough evidence"* (L159).

## Procedure (sync: finalize_then_read_before_proceed; join-feeding, cross-lane)

1. **Invoke the producer exactly once**, UNCHANGED:
   [DEVELOPMENT_DRAFT_SCHEMA](../../../DEVELOPMENT_DRAFT_SCHEMA/SKILL.md). This is its single invocation in
   the composite.
2. **Confirm the producer's output is FINALIZED**, then **READ** it. The exact payload:
   - the **choose/block gate verdict** for the `development_draft` kind, **with the clause that fired**;
   - the **twelve required fields as a MENU** — `title`, `problem_statement`, `goals`, `non_goals`,
     `requirements`, `proposed_approach`, `api_data_model_notes`, `ui_ux_notes`, `risks`, `open_questions`,
     `acceptance_criteria`, `evidence_map`;
   - the **STATED-vs-IMPLIED boundary**, as a condition on whether this kind is routable for this material
     at all.
3. **Fill slot `J1.c`** in the J1 ledger, carrying the payload just read.
4. **Evaluate the whole ledger.** If `J1.a` or `J1.b` is outstanding, **STOP here.**
5. **Only if this caller completes the ledger**, invoke
   [OUTPUT_PURPOSE_CLASSIFICATION](../../../OUTPUT_PURPOSE_CLASSIFICATION/SKILL.md) **exactly once**,
   UNCHANGED, passing all three payloads together.
6. **Keep Lane 3 OPEN.** Register with
   [async_edge_join_j2_invocation_skill](../async_edge_join_j2_invocation_skill/SKILL.md) that this lane
   still owes E6 — the twelve-field **form** — to slot `J2.c`.
7. **Nothing is owed back.** `OUTPUT_PURPOSE_CLASSIFICATION -> DEVELOPMENT_DRAFT_SCHEMA` was **refused**
   (R3): the selected purpose is bound in the Purpose-Specific Generation Contract and consumed at 통합 5.
   Inside this composite the payload runs the other way.
8. **No sibling relay.** `DEVELOPMENT_DRAFT_SCHEMA ↔ EDUCATION_MATERIAL_SCHEMA` is refused in **both**
   directions (R7, *parallel siblings*). This caller never routes its payload through the sibling schema and
   never reads the sibling's — which is also why E3 and E2 are two slots and not one.

## Guarantee

`finalize_then_read_before_proceed` — **cross-lane, and ordinary.** The producer finalizes its gate verdict
with the clause that fired, its twelve-field menu and the STATED-vs-IMPLIED boundary; this caller reads them
finalized; the consumer proceeds only afterwards. **Discharging this read entitles this caller to fill one
slot, not to start the consumer, and not to close its lane.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> judge_transcript_purpose_invocation.md
- reads -> judge_transcript_purpose_edge.md (payload E3), judge_transcript_purpose_sync.md (guarantee E3), judge_transcript_purpose_async.md (J1, Lane 3), judge_transcript_purpose_mode.md
- edge -> E3 DEVELOPMENT_DRAFT_SCHEMA -> OUTPUT_PURPOSE_CLASSIFICATION (sync, CROSS-LANE L3 -> L1; in the transitive reduction)
- producerSkill -> [DEVELOPMENT_DRAFT_SCHEMA](../../../DEVELOPMENT_DRAFT_SCHEMA/SKILL.md)
- consumerSkill -> [OUTPUT_PURPOSE_CLASSIFICATION](../../../OUTPUT_PURPOSE_CLASSIFICATION/SKILL.md)
- producerInvokedHere -> true (in-degree 0; Lane 3 opener at fan-out F0)
- consumerInvokedHere -> only if this caller COMPLETES the J1 ledger; never on its own arrival
- feedsJoin -> J1, slot J1.c
- barrierOwner -> [async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md)
- siblingSlotCallers -> [sync_edge_record_to_classifier_invocation_skill](../sync_edge_record_to_classifier_invocation_skill/SKILL.md), [sync_edge_eduschema_to_classifier_invocation_skill](../sync_edge_eduschema_to_classifier_invocation_skill/SKILL.md)
- sameProducerOtherEdge -> [sync_edge_devschema_to_draft_invocation_skill](../sync_edge_devschema_to_draft_invocation_skill/SKILL.md) (E6; second consumption of Lane 3, at J2)
- laneClosesHere -> false (Lane 3 closes at J2)
- atomicSkillsUnchanged -> true
