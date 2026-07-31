---
name: sync_edge_devschema_to_draft_invocation_skill
description: "Edge invocation caller for the sync edge E6 DEVELOPMENT_DRAFT_SCHEMA -> TRANSCRIPT_DERIVED_MINUTES_DRAFT (CROSS-LANE, Lane 3 -> Lane 1; SECOND consumption of Lane 3, which closes here; feeds barrier J2 as slot J2.c). E6 is TRANSITIVELY REDUNDANT for reachability — E6 = E3 composed with E7 — and NOT collapsible: the composition carries a decision, not a form. It is also a THIRD guarantee rather than a variant of E5, because the two schemas are parallel siblings and neither form routes through the other. It does not re-invoke the producer, reads the FINALIZED form directly, fills its J2 slot, and STOPS unless the four-slot ledger is complete. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_devschema_to_draft_invocation_skill

Caller skill owning the sync calling behavior of edge **E6** — a **cross-lane** handoff from Lane 3
(`development-form`) into Lane 1, **Lane 3's SECOND consumption**, and **slot J2.c** of the composite's
second wait-for-all barrier. It does not modify the atomic skills; it sequences them and preserves
`finalize_then_read_before_proceed`.

## E6 IS TRANSITIVELY REDUNDANT, AND IT IS NOT COLLAPSIBLE

`E6 = E3∘E7`. The transitive reduction is `{E1, E2, E3, E7, E8, E10}`; E6 is not in it. **A caller
generated from the ordering skeleton would not exist. It would be wrong.**

**The ground.** The composition `E3∘E7` carries **a decision, not a form** — *a node that emits a decision
cannot forward a payload it never held*. The consumer's step 6 walk needs a form in hand, and the consumer
is explicitly *not* a schema, so it can never supply its own. Fold this edge away and the walk has a purpose
name and nothing to walk.

## and it is a THIRD guarantee, not a variant of E5

The two schemas are **parallel siblings**: the edge file refuses the relation between them **in both
directions** (R7 — each names the other and each says the relation is not an edge;
*"Do not read the linear neighbour 26 as an edge"*). **Neither form routes through the other**, so there is
no single "the schema form" handoff to be had — there are two, and each must be finalized and read on its
own. This caller never reads the sibling schema's menu and never routes its own through it.

## a cross-lane edge is NOT a weaker edge

Concurrency lives in the gaps **between** lanes, never on a handoff. **E6 is sync exactly like the other
nine.** **Position is not satisfaction:** being ordered after `DEVELOPMENT_DRAFT_SCHEMA` guarantees only
that it *ran*, and *ran* is not *was read*.

## Lane 3 CLOSES HERE — at its second consumption, not at its first

Lane 3 was consumed once already, at **J1** (E3, the gate verdict). **It did not close there.** Here it
hands over its **twelve required fields as the form to be walked**. The lane is a single member, so nothing
in the structure makes the second consumption visible — which is exactly why it is written down. **A lane
does not close at the first join it feeds.**

## this IS a join-feeding caller — it does not invoke its consumer on arrival

`TRANSCRIPT_DERIVED_MINUTES_DRAFT` has **in-degree 4**; 3 of its 6 producer pairs are incomparable. The
barrier is real and its content is **coverage, not delay**.

**What stops this caller invoking on its own arrival.** After discharging its read it marks slot `J2.c` in
the ledger owned by [async_edge_join_j2_invocation_skill](../async_edge_join_j2_invocation_skill/SKILL.md)
and **evaluates the whole ledger**. If `J2.a` (E4), `J2.b` (E5) or `J2.d` (E7) is outstanding, **it stops**.
It invokes **only if it is the caller that completes the ledger**. *"E7 already forces the ordering, so my
slot is implied"* is **refused** — a payload inference, and provably false here.

## the producer is NOT re-invoked here

`DEVELOPMENT_DRAFT_SCHEMA` was invoked exactly once, by
[sync_edge_devschema_to_classifier_invocation_skill](../sync_edge_devschema_to_classifier_invocation_skill/SKILL.md)
(E3), at fan-out F0. This caller reads the **same member's finalized output** for a **different payload**: a
gate verdict there, a **form** here. One invocation, two reads.

## Procedure (sync: finalize_then_read_before_proceed; join-feeding, cross-lane, redundant-but-distinct)

1. **Do not invoke the producer.**
   [DEVELOPMENT_DRAFT_SCHEMA](../../../DEVELOPMENT_DRAFT_SCHEMA/SKILL.md) was invoked once already, by the
   E3 caller. Confirm instead that its output is **FINALIZED**.
2. **READ that finalized output DIRECTLY** — not the classifier's decision, and not through the sibling
   schema. The exact payload:
   - the **twelve required fields as the FORM to be walked** — `title`, `problem_statement`, `goals`,
     `non_goals`, `requirements`, `proposed_approach`, `api_data_model_notes`, `ui_ux_notes`, `risks`,
     `open_questions`, `acceptance_criteria`, `evidence_map`;
   - the **`open_questions` routing rule** — *"a draft … that empties its `open_questions` by promoting them
     to decisions is not an instance of this schema"* — which marks **in advance** which fields may honestly
     stay unresolved.
3. **Fill slot `J2.c`** in the J2 ledger, carrying the payload just read.
4. **Evaluate the whole ledger.** If `J2.a`, `J2.b` or `J2.d` is outstanding, **STOP here.**
5. **Only if this caller completes the ledger**, invoke
   [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../../../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md) **exactly once**,
   UNCHANGED, passing **all four** payloads together.
6. **Close Lane 3.** Its two consumptions are discharged. Nothing is owed back (R3 — the selected purpose is
   consumed at 통합 5, not here).
7. **Reading the menu is not filling it.** This caller hands over a form; it fills no field and asserts
   nothing about this material.

## Guarantee

`finalize_then_read_before_proceed` — **cross-lane, transitively redundant for reachability,
payload-distinct, and its own THIRD guarantee.** The producer finalizes the twelve-field form and the
`open_questions` routing rule; this caller reads it **directly**; the consumer proceeds only afterwards.
**NOT discharged by `E3 + E7`, and not a variant of E5.** Discharging this read entitles this caller to fill
one slot, not to start the consumer.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> judge_transcript_purpose_invocation.md
- reads -> judge_transcript_purpose_edge.md (payload E6), judge_transcript_purpose_sync.md (guarantee E6), judge_transcript_purpose_async.md (J2, Lane 3 second consumption), judge_transcript_purpose_mode.md
- edge -> E6 DEVELOPMENT_DRAFT_SCHEMA -> TRANSCRIPT_DERIVED_MINUTES_DRAFT (sync, CROSS-LANE L3 -> L1; transitively redundant, payload-distinct; NOT in the transitive reduction)
- transitivelyRedundant -> true (E6 = E3 o E7) — and NOT collapsible; the composition carries a decision, not a form
- separateFromE5Because -> the two schemas are parallel siblings, refused in BOTH directions (R7); neither form routes through the other
- producerSkill -> [DEVELOPMENT_DRAFT_SCHEMA](../../../DEVELOPMENT_DRAFT_SCHEMA/SKILL.md)
- consumerSkill -> [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../../../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_devschema_to_classifier_invocation_skill](../sync_edge_devschema_to_classifier_invocation_skill/SKILL.md)
- consumerInvokedHere -> only if this caller COMPLETES the J2 ledger; never on its own arrival
- feedsJoin -> J2, slot J2.c
- barrierOwner -> [async_edge_join_j2_invocation_skill](../async_edge_join_j2_invocation_skill/SKILL.md)
- siblingSlotCallers -> [sync_edge_record_to_draft_invocation_skill](../sync_edge_record_to_draft_invocation_skill/SKILL.md), [sync_edge_eduschema_to_draft_invocation_skill](../sync_edge_eduschema_to_draft_invocation_skill/SKILL.md), [sync_edge_classifier_to_draft_invocation_skill](../sync_edge_classifier_to_draft_invocation_skill/SKILL.md)
- laneClosesHere -> true (Lane 3, at its SECOND consumption)
- atomicSkillsUnchanged -> true
