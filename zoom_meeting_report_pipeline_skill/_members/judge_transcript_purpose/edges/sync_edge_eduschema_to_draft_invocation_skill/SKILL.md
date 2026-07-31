---
name: sync_edge_eduschema_to_draft_invocation_skill
description: "Edge invocation caller for the sync edge E5 EDUCATION_MATERIAL_SCHEMA -> TRANSCRIPT_DERIVED_MINUTES_DRAFT (CROSS-LANE, Lane 2 -> Lane 1; SECOND consumption of Lane 2, which closes here; feeds barrier J2 as slot J2.b). E5 is TRANSITIVELY REDUNDANT for reachability — E5 = E2 composed with E7 — and NOT collapsible: the classifier holds the ten-field menu only as the thing its confirm test ran AGAINST, and it emits a decision, so it can never forward the form. It does not re-invoke the producer, reads the FINALIZED form directly, fills its J2 slot, and STOPS unless the four-slot ledger is complete. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_eduschema_to_draft_invocation_skill

Caller skill owning the sync calling behavior of edge **E5** — a **cross-lane** handoff from Lane 2
(`education-form`) into Lane 1, **Lane 2's SECOND consumption**, and **slot J2.b** of the composite's second
wait-for-all barrier. It does not modify the atomic skills; it sequences them and preserves
`finalize_then_read_before_proceed`.

## E5 IS TRANSITIVELY REDUNDANT, AND IT IS NOT COLLAPSIBLE

`E5 = E2∘E7`. The transitive reduction is `{E1, E2, E3, E7, E8, E10}`; E5 is not in it. **A caller
generated from the ordering skeleton would not exist. It would be wrong.**

**The ground, in this route's own terms.** The classifier holds the ten-field menu only as the thing its
confirm test ran **against**, and what it emits is *"the decision, and only the decision"* — *a node that
emits a decision cannot forward a payload it never held*. Compose E2 with E7 and what reaches the consumer
is a **purpose name**, never a form.

**What is lost if this edge is folded away.** The consumer's step 6 walks *"**the form's** required fields
against what the capture actually carries"* — **a form must be in hand for the walk to be performable at
all** — and the consumer is explicitly *not* a schema (*"No field list, no ordering, no file format"*), so
it can never supply its own. Where the selected kind is `education_material`, **this producer is the only
member that declares that form.** Folding this edge into the decision would leave the walk with a purpose
name and nothing to walk.

**Position is not satisfaction.** Being ordered after `EDUCATION_MATERIAL_SCHEMA` guarantees only that it
*ran*. *Ran* is not *was read*.

## a cross-lane edge is NOT a weaker edge

Concurrency lives in the gaps **between** lanes, never on a handoff. **E5 is sync exactly like the other
nine.** Having become runnable at a different moment, from a different entry point, changes nothing about
what the consumer must have in hand before it proceeds.

## Lane 2 CLOSES HERE — at its second consumption, not at its first

Lane 2 was consumed once already, at **J1**, where its choose/block gate verdict was compared as a
destination (E2). **It did not close there.** Here it hands over its **ten required fields as the form to be
walked** — a different payload, at a different barrier.

The lane is a **single member**, so nothing in the structure makes the second consumption visible; that is
why both this caller and the E2 caller state it. **A lane does not close at the first join it feeds.** A
reader that modelled Lane 2 as ending at J1 would have silently dropped this edge, and the ten-field menu
with it.

## this IS a join-feeding caller — it does not invoke its consumer on arrival

`TRANSCRIPT_DERIVED_MINUTES_DRAFT` has **in-degree 4**; 3 of its 6 producer pairs are incomparable. The
barrier is real and its content is **coverage, not delay**.

**What stops this caller invoking on its own arrival.** After discharging its read it marks slot `J2.b` in
the ledger owned by [async_edge_join_j2_invocation_skill](../async_edge_join_j2_invocation_skill/SKILL.md)
and **evaluates the whole ledger**. If `J2.a` (E4), `J2.c` (E6) or `J2.d` (E7) is outstanding, **it stops**.
It invokes **only if it is the caller that completes the ledger**. And *"E7 already forces the ordering, so
my slot is implied"* is **refused** — that is a payload inference, and it is provably false here.

## the producer is NOT re-invoked here

`EDUCATION_MATERIAL_SCHEMA` was invoked exactly once, by
[sync_edge_eduschema_to_classifier_invocation_skill](../sync_edge_eduschema_to_classifier_invocation_skill/SKILL.md)
(E2), at fan-out F0. This caller reads the **same member's finalized output** for a **different payload**: a
gate verdict there, a **form** here. One invocation, two reads.

## Procedure (sync: finalize_then_read_before_proceed; join-feeding, cross-lane, redundant-but-distinct)

1. **Do not invoke the producer.**
   [EDUCATION_MATERIAL_SCHEMA](../../../EDUCATION_MATERIAL_SCHEMA/SKILL.md) was invoked once already, by the
   E2 caller. Confirm instead that its output is **FINALIZED**.
2. **READ that finalized output DIRECTLY** — not the classifier's decision. The exact payload:
   - the **ten required fields as the FORM to be walked** — `title`, `target_audience`,
     `learning_objectives`, `prerequisite_knowledge`, `modules`, `key_concepts`, `examples`,
     `practice_questions`, `source_evidence_map`, `uncertainty_review_notes`;
   - the producer's own **grounding rule** — a claim with empty `evidence_unit_ids` goes to
     `unsupported_claims`, *"not warned"* — which fixes which of the ten are claim-bearing and therefore
     groundable-or-not.
3. **Fill slot `J2.b`** in the J2 ledger, carrying the payload just read.
4. **Evaluate the whole ledger.** If `J2.a`, `J2.c` or `J2.d` is outstanding, **STOP here.**
5. **Only if this caller completes the ledger**, invoke
   [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../../../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md) **exactly once**,
   UNCHANGED, passing **all four** payloads together.
6. **Close Lane 2.** Its two consumptions are discharged; it owes nothing further. Nothing is owed back
   (R3 — the selected purpose is consumed at 통합 5, not here), and nothing routes through the sibling
   schema (R7 — refused in both directions, which is why E5 and E6 are two edges rather than one).
7. **Reading the menu is not filling it.** This caller hands over a form; it fills no field, and it makes no
   assertion about this material. The assertions appear only when the menu is walked against what the
   capture carries, which is the consumer's act and E8's payload.

## Guarantee

`finalize_then_read_before_proceed` — **cross-lane, transitively redundant for reachability,
payload-distinct, and its own guarantee.** The producer finalizes the ten-field form and its grounding rule;
this caller reads it **directly**, not through the classifier; the consumer proceeds only afterwards.
**NOT discharged by `E2 + E7`.** Discharging this read entitles this caller to fill one slot, not to start
the consumer.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> judge_transcript_purpose_invocation.md
- reads -> judge_transcript_purpose_edge.md (payload E5), judge_transcript_purpose_sync.md (guarantee E5), judge_transcript_purpose_async.md (J2, Lane 2 second consumption), judge_transcript_purpose_mode.md
- edge -> E5 EDUCATION_MATERIAL_SCHEMA -> TRANSCRIPT_DERIVED_MINUTES_DRAFT (sync, CROSS-LANE L2 -> L1; transitively redundant, payload-distinct; NOT in the transitive reduction)
- transitivelyRedundant -> true (E5 = E2 o E7) — and NOT collapsible; the classifier held the menu only as the thing its confirm test ran against
- producerSkill -> [EDUCATION_MATERIAL_SCHEMA](../../../EDUCATION_MATERIAL_SCHEMA/SKILL.md)
- consumerSkill -> [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../../../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_eduschema_to_classifier_invocation_skill](../sync_edge_eduschema_to_classifier_invocation_skill/SKILL.md)
- consumerInvokedHere -> only if this caller COMPLETES the J2 ledger; never on its own arrival
- feedsJoin -> J2, slot J2.b
- barrierOwner -> [async_edge_join_j2_invocation_skill](../async_edge_join_j2_invocation_skill/SKILL.md)
- siblingSlotCallers -> [sync_edge_record_to_draft_invocation_skill](../sync_edge_record_to_draft_invocation_skill/SKILL.md), [sync_edge_devschema_to_draft_invocation_skill](../sync_edge_devschema_to_draft_invocation_skill/SKILL.md), [sync_edge_classifier_to_draft_invocation_skill](../sync_edge_classifier_to_draft_invocation_skill/SKILL.md)
- laneClosesHere -> true (Lane 2, at its SECOND consumption)
- atomicSkillsUnchanged -> true
