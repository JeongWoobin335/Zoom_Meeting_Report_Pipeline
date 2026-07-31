---
name: sync_edge_devschema_to_generation_invocation_skill
description: "Edge invocation caller for the sync edge E2 DEVELOPMENT_DRAFT_SCHEMA -> ZOOM_REPORT_GENERATION (CROSS-LANE, Lane 3 development-form -> Lane 1; feeds the composite's only barrier J1 as slot J1.b, and it is DELAY-BEARING). It invokes DEVELOPMENT_DRAFT_SCHEMA once as the Lane 3 opener at fan-out F0, reads its FINALIZED twelve-field shape with the STATED-vs-IMPLIED writing-time rule, the non-emptiable open_questions and the version literal, fills its J1 slot, and STOPS unless the four-slot ledger is complete. The modality rule binds at fill time or not at all. Lane 3 closes here — at the composite's terminal member, never at an interior point. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_devschema_to_generation_invocation_skill

Caller skill owning the sync calling behaviour of edge **E2** — a **cross-lane** handoff from Lane 3
(`development-form`) into Lane 1 (`minutes-and-generation`), and **slot J1.b** of this composite's single
wait-for-all barrier. It does not modify the atomic skills; it sequences them and preserves
`finalize_then_read_before_proceed`.

## the payload that can only bind by CROSSING into the consumer

This is the edge the suite marks as carrying the composite's most load-bearing **writing-time** refusal.

> *"unresolved items must be listed as open questions, not finalized decisions"*, and *"An implied requirement
> … is never written into `requirements` as stated."*

That is a constraint on **sentences the consumer writes**. The producer is a schema: it can fix the rule, it
cannot perform it. **A modality upgrade — writing the implied in the grammar of the stated — is refused at
fill time or not at all.** A rule read after the sentence is written has arrived too late to refuse it. This
is why the handoff must be finalize-then-read and not a data-availability note.

## a cross-lane edge is NOT a weaker edge

Concurrency in this composite lives in the gaps **between** lanes, never on a handoff. **E2 is sync exactly
like the other four.** That Lane 3 may be in flight alongside Lanes 1 and 2 changes nothing about what the
consumer must have in hand before it proceeds.

## Lane 3 opens at F0 and CLOSES HERE — at the composite's LAST member

`DEVELOPMENT_DRAFT_SCHEMA` has in-degree 0, fed only by the composite's boundary inputs. It is **consumed
exactly ONCE, at the terminal member**. There is **no interior join in this composite** — the only
in-degree-≥2 node is the sink — so Lane 3 stays open across the entire prefix and **must not be modelled as
closing early**.

The `EDU ∥ DEV` freedom is **not a mere absence**: the edge file refuses that relation **in both directions**
(R1, *parallel siblings* — each member names the other and each says the relation is not an edge, and each
records the mirror explicitly). That is why E1 and E2 are two edges rather than one routed through a sibling,
and why this caller never reaches for the education lane's payload.

## this IS a join-feeding caller — it does not invoke its consumer on arrival

`ZOOM_REPORT_GENERATION` has **in-degree 4**, and **5 of its 6 producer pairs are incomparable**. **This edge
is DELAY-BEARING**: `DEVELOPMENT_DRAFT_SCHEMA` is an ancestor of nothing but the consumer, so waiting on E1,
E4 or E5 entails **nothing** about this producer.

**What stops this caller invoking on its own arrival.** After discharging its read it marks slot `J1.b` in the
ledger owned by
[async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md)
and **evaluates the whole ledger**. If `J1.a` (E1), `J1.c` (E4) or `J1.d` (E5) is outstanding, **it stops**.
It invokes **only if it is the caller that completes the ledger**.

Refused by name: *"my producer has finalized, so the consumer may start"* — **arrival is not the trigger,
completeness is**; and *"the recorded linear extension puts me at position 2, so position 1 must be done and
positions 3–4 will be"* — that extension is **one of exactly 12**, and the structure orders `EDU`, `DEV` and
`TDMD` against each other by nothing at all.

## the route table does not shrink this caller's obligation

Runtime **delivery** fan-in at the generator is 1, 1 or 2 by route, never 4. On the education or minutes route
this producer delivers nothing the generator fills from. **That does not release this slot.**
Finalize-then-read is a **FINALIZATION** barrier, not a **DELIVERY** barrier — a producer whose route was not
selected **still finalizes**. The route governs payload applicability, not barrier satisfiability.

## Procedure (sync: finalize_then_read_before_proceed; join-feeding, cross-lane, delay-bearing)

1. **Invoke [DEVELOPMENT_DRAFT_SCHEMA](../../../DEVELOPMENT_DRAFT_SCHEMA/SKILL.md) exactly once, UNCHANGED**,
   as the Lane 3 opener at fan-out **F0**. Pass no sync parameter.
2. **Confirm its output is FINALIZED, then READ it.** The exact payload:
   - the **twelve required fields as ONE welded shape** — `title`, `problem_statement`, `goals`, `non_goals`,
     `requirements`, `proposed_approach`, `api_data_model_notes`, `ui_ux_notes`, `risks`, `open_questions`,
     `acceptance_criteria`, `evidence_map`;
   - the **Evidence Link Shape** and the same empty-`evidence_unit_ids` **exclusion act** — moved to
     `unsupported_claims`, not warned;
   - the **STATED-vs-IMPLIED separation as a writing-time rule**, which binds the sentences the consumer
     writes;
   - the **non-emptiable candour field** — an instance that empties its `open_questions` by promoting them to
     decisions *is not an instance of this schema*;
   - **the schema's version literal** for the consumer's pre-report validation #3. **On this edge validation
     #3 APPLIES and RUNS.**
   The inherited promotion-to-spec review requirement (L281) is carried and **not exercised here**.
3. **Read nothing in flight.** A shape that might still gain a field cannot have the exclusion act performed
   against it, and validation #3 is unanswerable against an unfixed version literal.
4. **Fill slot `J1.b`** in the J1 ledger, carrying the payload just read.
5. **Evaluate the whole ledger.** If `J1.a`, `J1.c` or `J1.d` is outstanding, **STOP here.**
6. **Only if this caller completes the ledger**, invoke
   [ZOOM_REPORT_GENERATION](../../../ZOOM_REPORT_GENERATION/SKILL.md) **exactly once**, UNCHANGED, passing
   **all four** payloads together.
7. **Close Lane 3.** Its single consumption is discharged; it owes nothing further. Nothing is owed back
   (R2 — the schemas FIX, the generator FILLS), and nothing routes through the sibling schema (R1).
8. **Handing over a rule is not applying it.** This caller transports the modality rule; the refusal it
   licenses is performed by the consumer, at fill time.

## Guarantee

`finalize_then_read_before_proceed` — **cross-lane, in the transitive reduction, delay-bearing.** The producer
finalizes the twelve-field shape, the STATED-vs-IMPLIED rule, the non-emptiable `open_questions` and the
version literal; this caller reads all of it finalized; the consumer proceeds only afterwards. Discharging
this read entitles this caller to fill **one slot**, not to start the consumer.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> compose_report_content_invocation.md
- reads -> compose_report_content_edge.md (payload E2), compose_report_content_sync.md (guarantee G2), compose_report_content_async.md (F0, J1, Lane 3), compose_report_content_mode.md, compose_report_content_sequence.md
- edge -> E2 DEVELOPMENT_DRAFT_SCHEMA -> ZOOM_REPORT_GENERATION (sync, CROSS-LANE L3 -> L1; in the transitive reduction {E1,E2,E3,E4})
- transitivelyRedundant -> false
- producerSkill -> [DEVELOPMENT_DRAFT_SCHEMA](../../../DEVELOPMENT_DRAFT_SCHEMA/SKILL.md)
- consumerSkill -> [ZOOM_REPORT_GENERATION](../../../ZOOM_REPORT_GENERATION/SKILL.md)
- producerInvokedHere -> true (exactly once, Lane 3 opener at F0)
- consumerInvokedHere -> only if this caller COMPLETES the J1 ledger; never on its own arrival
- feedsJoin -> J1, slot J1.b, DELAY-BEARING
- barrierOwner -> [async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md)
- siblingSlotCallers -> [sync_edge_eduschema_to_generation_invocation_skill](../sync_edge_eduschema_to_generation_invocation_skill/SKILL.md), [sync_edge_draft_to_generation_invocation_skill](../sync_edge_draft_to_generation_invocation_skill/SKILL.md), [sync_edge_record_to_generation_invocation_skill](../sync_edge_record_to_generation_invocation_skill/SKILL.md)
- laneOpensHere -> true (Lane 3, development-form, at F0)
- laneClosesHere -> true (Lane 3, at J1 — the composite's TERMINAL member; no interior join exists)
- validationThree -> APPLIES and RUNS (this edge carries a version literal)
- atomicSkillsUnchanged -> true
