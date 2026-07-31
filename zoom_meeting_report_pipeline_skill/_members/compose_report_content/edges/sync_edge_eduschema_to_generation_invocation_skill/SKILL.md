---
name: sync_edge_eduschema_to_generation_invocation_skill
description: "Edge invocation caller for the sync edge E1 EDUCATION_MATERIAL_SCHEMA -> ZOOM_REPORT_GENERATION (CROSS-LANE, Lane 2 education-form -> Lane 1; feeds the composite's only barrier J1 as slot J1.a, and it is DELAY-BEARING). It invokes EDUCATION_MATERIAL_SCHEMA once as the Lane 2 opener at fan-out F0, reads its FINALIZED ten-field shape with the Evidence Link Shape, the unsupported_claims exclusion act, the STRUCTURE/CONTENT split and the version literal, fills its J1 slot, and STOPS unless the four-slot ledger is complete. Lane 2 closes here — its single consumption is at the composite's terminal member, never at an interior point. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_eduschema_to_generation_invocation_skill

Caller skill owning the sync calling behaviour of edge **E1** — a **cross-lane** handoff from Lane 2
(`education-form`) into Lane 1 (`minutes-and-generation`), and **slot J1.a** of this composite's single
wait-for-all barrier. It does not modify the atomic skills; it sequences them and preserves
`finalize_then_read_before_proceed`.

## a cross-lane edge is NOT a weaker edge

Concurrency in this composite lives in the gaps **between** lanes, never on a handoff. **E1 is sync exactly
like the other four.** Lane 2 and Lane 1 being independent means only that `EDUCATION_MATERIAL_SCHEMA` may be
in flight while `MEETING_MINUTES_RECORD` or `TRANSCRIPT_DERIVED_MINUTES_DRAFT` is — it changes nothing about
what the consumer must have in hand before it proceeds.

## Lane 2 opens at F0 and CLOSES HERE — at the composite's LAST member

`EDUCATION_MATERIAL_SCHEMA` has in-degree 0. It is fed only by the composite's boundary inputs — the sealed
transcript artifact with its stated ceiling, and the judgment document 통합 4 emitted — and nothing orders it
against Lane 1 or Lane 3.

**It is consumed exactly ONCE, and that consumption is at the terminal member.** There is **no interior join
in this composite**: the only in-degree-≥2 node is `ZOOM_REPORT_GENERATION`, the sink. So Lane 2 stays open
across the entire prefix and **must not be modelled as closing early**. A reader that closed it at any
earlier point would have closed a lane that is still open and still owes a payload.

This is what the composite's **second maximum antichain** `{EDU, DEV, TDMD}` means operationally: width 3 is
reached at entry and reached **again** after `MEETING_MINUTES_RECORD` finalizes, precisely because this lane
is not consumed anywhere in between.

## this IS a join-feeding caller — it does not invoke its consumer on arrival

`ZOOM_REPORT_GENERATION` has **in-degree 4**, and **5 of its 6 producer pairs are incomparable**. The barrier
is real: **this edge is DELAY-BEARING**, because `EDUCATION_MATERIAL_SCHEMA` is an ancestor of nothing but the
consumer — waiting on E2, E4 or E5 entails **nothing whatsoever** about this producer.

**What stops this caller invoking on its own arrival.** After discharging its read it marks slot `J1.a` in the
ledger owned by
[async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md)
and **evaluates the whole ledger**. If `J1.b` (E2), `J1.c` (E4) or `J1.d` (E5) is outstanding, **it stops**.
It invokes **only if it is the caller that completes the ledger**.

Two bad inferences are refused by name:

- *"my producer has finalized, so the consumer may start"* — refused. **Arrival is not the trigger.
  Completeness is.**
- *"the sequence file places `EDUCATION_MATERIAL_SCHEMA` at position 1, so by the time I discharge, the others
  must be done"* — refused. That linear extension is **one of exactly 12**, and the structure orders `EDU`,
  `DEV` and `TDMD` against each other by **nothing at all**.

## the route table does not shrink this caller's obligation

The runtime **delivery** fan-in at `ZOOM_REPORT_GENERATION` is 1, 1 or 2 by route, never 4. On the minutes
route this producer delivers nothing the generator fills from. **That does not release this slot.**
Finalize-then-read is a **FINALIZATION** requirement, not a **DELIVERY** requirement: a producer whose route
was not selected **still finalizes** — its shape is fixed; it simply is not the shape being filled. The
barrier clears on four finalizations. Flattening *finalized with nothing to deliver* into *did not finalize*
is a two-states-for-three error, the same one this composite already refused one level up when it required
validation #3 to be *not-applicable* rather than *skipped* on the minutes route.

## Procedure (sync: finalize_then_read_before_proceed; join-feeding, cross-lane, delay-bearing)

1. **Invoke [EDUCATION_MATERIAL_SCHEMA](../../../EDUCATION_MATERIAL_SCHEMA/SKILL.md) exactly once,
   UNCHANGED**, as the Lane 2 opener at fan-out **F0**. Pass no sync parameter — this caller owns the calling
   behaviour, the member does not.
2. **Confirm its output is FINALIZED, then READ it.** The exact payload:
   - the **ten required fields as ONE welded shape** — `title`, `target_audience`, `learning_objectives`,
     `prerequisite_knowledge`, `modules`, `key_concepts`, `examples`, `practice_questions`,
     `source_evidence_map`, `uncertainty_review_notes` (eight teaching · one grounding · one candour);
   - the **Evidence Link Shape** — `claim_id`, `section_id`, `evidence_unit_ids`, `support_type`,
     `confidence` — the per-claim binding the consumer's link-preservation duty operates over;
   - the **exclusion rule as an ACT** — a claim whose `evidence_unit_ids` is empty is **moved** to
     `unsupported_claims` and excluded from `sections`, *not warned*;
   - the **STRUCTURE/CONTENT split** — teaching structure may be generated, factual content must be grounded
     — with its block clause;
   - **the schema's version literal**, the operand the consumer's pre-report validation #3 is run against.
     **On this edge validation #3 APPLIES and RUNS.**
   The inherited external-release review requirement (L280) is carried and **not exercised here**.
3. **A shape read while still open is not a shape.** Validation #3 is unanswerable against a version literal
   that is not yet fixed, and the exclusion act cannot be performed against a field set that might still gain
   a field. Read nothing in flight.
4. **Fill slot `J1.a`** in the J1 ledger, carrying the payload just read.
5. **Evaluate the whole ledger.** If `J1.b`, `J1.c` or `J1.d` is outstanding, **STOP here.**
6. **Only if this caller completes the ledger**, invoke
   [ZOOM_REPORT_GENERATION](../../../ZOOM_REPORT_GENERATION/SKILL.md) **exactly once**, UNCHANGED, passing
   **all four** payloads together.
7. **Close Lane 2.** Its single consumption is discharged and it owes nothing further. Nothing is owed back —
   the consumer FILLS and this member FIXES (R2, refused in both directions) — and nothing routes through the
   sibling schema (R1: `EDU ↔ DEV` refused in **both** directions as *parallel siblings*, which is exactly why
   E1 and E2 are two edges rather than one).
8. **Handing over a shape is not filling it.** This caller transports a form and a version literal; it fills
   no field and makes no assertion about this material.

## Guarantee

`finalize_then_read_before_proceed` — **cross-lane, in the transitive reduction, delay-bearing.** The producer
finalizes the ten-field shape, the Evidence Link Shape, the exclusion act, the STRUCTURE/CONTENT split and the
version literal; this caller reads all of it finalized; the consumer proceeds only afterwards. Discharging
this read entitles this caller to fill **one slot**, not to start the consumer.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> compose_report_content_invocation.md
- reads -> compose_report_content_edge.md (payload E1), compose_report_content_sync.md (guarantee G1), compose_report_content_async.md (F0, J1, Lane 2), compose_report_content_mode.md, compose_report_content_sequence.md
- edge -> E1 EDUCATION_MATERIAL_SCHEMA -> ZOOM_REPORT_GENERATION (sync, CROSS-LANE L2 -> L1; in the transitive reduction {E1,E2,E3,E4})
- transitivelyRedundant -> false
- producerSkill -> [EDUCATION_MATERIAL_SCHEMA](../../../EDUCATION_MATERIAL_SCHEMA/SKILL.md)
- consumerSkill -> [ZOOM_REPORT_GENERATION](../../../ZOOM_REPORT_GENERATION/SKILL.md)
- producerInvokedHere -> true (exactly once, Lane 2 opener at F0)
- consumerInvokedHere -> only if this caller COMPLETES the J1 ledger; never on its own arrival
- feedsJoin -> J1, slot J1.a, DELAY-BEARING
- barrierOwner -> [async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md)
- siblingSlotCallers -> [sync_edge_devschema_to_generation_invocation_skill](../sync_edge_devschema_to_generation_invocation_skill/SKILL.md), [sync_edge_draft_to_generation_invocation_skill](../sync_edge_draft_to_generation_invocation_skill/SKILL.md), [sync_edge_record_to_generation_invocation_skill](../sync_edge_record_to_generation_invocation_skill/SKILL.md)
- laneOpensHere -> true (Lane 2, education-form, at F0)
- laneClosesHere -> true (Lane 2, at J1 — the composite's TERMINAL member; no interior join exists)
- validationThree -> APPLIES and RUNS (this edge carries a version literal)
- atomicSkillsUnchanged -> true
