---
name: async_edge_join_j2_invocation_skill
description: "Async join caller for J2 — the composite's second and final wait-for-all barrier, at TRANSCRIPT_DERIVED_MINUTES_DRAFT over FOUR producers {MEETING_MINUTES_RECORD (E4), EDUCATION_MATERIAL_SCHEMA (E5), DEVELOPMENT_DRAFT_SCHEMA (E6), OUTPUT_PURPOSE_CLASSIFICATION (E7)}. It owns no fan-out: no lane opens after F0. Its barrier is about COVERAGE, not delay — the temporal wait is already subsumed by J1 plus E7, but the four payloads (three menus plus the decision) are distinct and non-substitutable, so the ledger may NEVER be narrowed to E7. Lanes 2 and 3 close HERE, at their SECOND consumption, not at J1. The consumer is invoked by whichever feeding caller finds the ledger COMPLETE, never by a caller on its own arrival. Calls the atomic skills unchanged; adds no async parameter to them."
---

# async_edge_join_j2_invocation_skill

Caller skill owning **join J2** — the composite's second and last wait-for-all barrier, and the point at
which Lanes 2 and 3 finally close. It does not modify any atomic skill: it holds a barrier and releases it.

**Guarantee: `independent_dispatch_then_join`** — the join half. **This caller owns NO fan-out**, and that
absence is structural rather than an omission: the composite has exactly **one** fan-out point (F0, at
entry), held by
[async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md).
All four out-degree-≥2 members send **both** out-edges into Lane 1, so **no member opens a lane after
entry**. There is nothing here for a fan-out to dispatch.

## J2 — the wait-for-all barrier this caller OWNS

**Consumer: [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../../../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md).
Producers: 4 — the highest in-degree in the graph. Slots: 4.**

| slot | edge | producer | filled by | payload finalized, then read |
|---|---|---|---|---|
| **J2.a** | E4 | [MEETING_MINUTES_RECORD](../../../MEETING_MINUTES_RECORD/SKILL.md) (Lane 1) | [sync_edge_record_to_draft_invocation_skill](../sync_edge_record_to_draft_invocation_skill/SKILL.md) | the **record standard** — the prescribed-acts inventory as the field set step 6 walks for the route with no schema destination; the **prohibition list welded to its ground**; the subject answer; the fixity fact *"no writer can produce approved minutes"* |
| **J2.b** | E5 | [EDUCATION_MATERIAL_SCHEMA](../../../EDUCATION_MATERIAL_SCHEMA/SKILL.md) (**Lane 2**, second consumption) | [sync_edge_eduschema_to_draft_invocation_skill](../sync_edge_eduschema_to_draft_invocation_skill/SKILL.md) | the **ten required fields as the FORM to be walked**, plus the grounding rule sending a claim with empty `evidence_unit_ids` to `unsupported_claims`, *"not warned"* |
| **J2.c** | E6 | [DEVELOPMENT_DRAFT_SCHEMA](../../../DEVELOPMENT_DRAFT_SCHEMA/SKILL.md) (**Lane 3**, second consumption) | [sync_edge_devschema_to_draft_invocation_skill](../sync_edge_devschema_to_draft_invocation_skill/SKILL.md) | the **twelve required fields as the FORM to be walked**, plus the `open_questions` routing rule marking in advance which fields may honestly stay unresolved |
| **J2.d** | E7 | [OUTPUT_PURPOSE_CLASSIFICATION](../../../OUTPUT_PURPOSE_CLASSIFICATION/SKILL.md) (Lane 1) | [sync_edge_classifier_to_draft_invocation_skill](../sync_edge_classifier_to_draft_invocation_skill/SKILL.md) | **the decision, and only the decision** — one selected purpose with its confidence and evidence list and, where its destination is `none`, its unroutable mark with a reason; or which of the four separately named declines fired |

### why this is a REAL barrier

Of the `C(4,2) = 6` producer pairs, **3 are comparable** (`MMR ↔ CLS` via E1, `EDU ↔ CLS` via E2,
`DEV ↔ CLS` via E3 — `OUTPUT_PURPOSE_CLASSIFICATION` is a descendant of all three sources) and **3 are
incomparable** (`MMR ∥ EDU`, `MMR ∥ DEV`, `EDU ∥ DEV`). Three mutually incomparable producers **cannot** be
covered by fewer than three chains under any decomposition, so the "different groups" clause is satisfied
unconditionally and independently of which minimum cover was written.

### this barrier is about COVERAGE, not delay — and that must not be smoothed over

**The temporal content of J2 is already subsumed by J1 plus E7.** Because
`OUTPUT_PURPOSE_CLASSIFICATION` is a descendant of all three sources, waiting on E7 alone already entails
that `MEETING_MINUTES_RECORD`, `EDUCATION_MATERIAL_SCHEMA` and `DEVELOPMENT_DRAFT_SCHEMA` have finalized.
**J2 therefore does not delay execution beyond what E7 already forces** — which is exactly the sense in
which E4, E5 and E6 are reachability-redundant (`E4 = E1∘E7`, `E5 = E2∘E7`, `E6 = E3∘E7`; the transitive
reduction of this DAG is the six edges `{E1, E2, E3, E7, E8, E10}`).

**It is nonetheless a wait-for-all over FOUR edges, and the ledger may never be narrowed to E7.** What the
barrier holds is **coverage**: four distinct, non-substitutable payloads must be in hand before the walk
begins — the record standard's inventory, the ten-field form, the twelve-field form, and the decision saying
**which** of them is being walked or that there is none to walk.

**Narrowing J2 to E7 alone would be a payload inference, and payload is not a caller's to infer.** The
grounds are on the record and are not a preference: *"a node that emits a decision cannot forward a payload
it never held"* — `OUTPUT_PURPOSE_CLASSIFICATION` *"is the only node whose output is a decision rather than
a payload"*, and it held the three menus only as the thing its confirm test ran **against**, never as
something to pass on. A ledger that dropped J2.a, J2.b or J2.c as "implied" would be asserting that the
classifier hands on a menu it never received. It does not. **Reachability-redundant is not
payload-redundant.**

**This is not the barrier weakened to "it happens to be ordered anyway."** The opposite: the temporal
subsumption is stated *and* the barrier is recorded at full width, because a barrier whose content is
coverage is still a barrier over everything it covers. **Four slots. Not one. Not three.**

### what the barrier is FOR, substantively

The consumer's step 6 walks *"**the form's** required fields against what the capture actually carries"*,
and its walk is scoped to *the* form, **singular**. It is explicitly **not a schema** (*"No field list, no
ordering, no file format"*), so it can never supply its own form. Without J2.d it does not know which form
it is walking; without J2.a, J2.b or J2.c the form it was told to walk **is not in its hands**. Either
failure leaves the pre-emission ungroundable-field hunt with nothing to hunt over — and that hunt cannot be
moved later, because *"after emission an invented value and a derived value are the same string."*

### the barrier rule, binding on all four feeding callers

1. A feeding caller discharges its own `finalize_then_read_before_proceed` guarantee: the producer's output
   must be **FINALIZED**, and the caller must **READ** it. Nothing else fills a slot.
2. The caller marks its slot **discharged**, carrying the payload it read.
3. The caller then **evaluates the whole ledger**.
   - **If any slot is outstanding → the caller STOPS.** It does not invoke
     `TRANSCRIPT_DERIVED_MINUTES_DRAFT`, does not partially start it, and does not hand its payload to
     another caller to carry.
   - **If and only if ALL FOUR slots are discharged → this caller invokes the consumer exactly once**,
     passing all four payloads together.
4. Fill-mark, ledger-evaluate and invoke are **one indivisible step** per caller, so exactly one caller
   observes the transition to complete, and the consumer is invoked exactly once.

**Arrival is not the trigger. Completeness is.** Four bad inferences are named and refused:

- *"my producer has finalized, so the consumer may start"* — refused at all four feeding callers;
- *"the classifier finalizes last among the four producers, so the E7 caller is by construction the last
  arrival and may be designated the invoker in advance"* — **refused.** Producer *finalization* order is not
  caller *discharge* order: the three menu callers may read at any time after their producers finalize, and
  nothing compels them to read before the E7 caller does. Designating an invoker in advance would
  re-introduce arrival-triggered starting under another name and would make the other three reads
  inferable rather than actual. **The ledger is what makes the four reads actual.**
- *"my producer's payload is implied by the decision"* — refused; that is the payload inference above;
- *"I sit later in the sequence file's recorded linear extension"* — refused. That extension is one of
  exactly six, and a property of an arbitrary choice, not of the structure.

## Lanes 2 and 3 close HERE, at their SECOND consumption

**Group 2 and Group 3 were each consumed once already, at J1**, where their choose/block gate verdicts were
compared as destinations (E2, E3). **They did not close there.** Here they hand over their field menus as
the form to be walked (E5, E6) — a different payload, at a different barrier.

Each lane is a **single member**, so there is no internal progression to make the second consumption
visible; it is recorded here and at J1 because nothing else in the structure says it. **A lane does not
close at the first join it feeds.** Both close at J2, and after J2 the composite's width is 1 and stays 1
for the rest of its length.

## Procedure

1. **Do not dispatch anything.** No lane opens here. All three lanes opened at F0, held by
   [async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md).
   Confirm from that caller that Lanes 2 and 3 were registered as **still open** after J1.
2. **Do not invoke any producer.** Each of the four was invoked exactly once already —
   `MEETING_MINUTES_RECORD`, `EDUCATION_MATERIAL_SCHEMA` and `DEVELOPMENT_DRAFT_SCHEMA` by their respective
   E1/E2/E3 callers at F0, and `OUTPUT_PURPOSE_CLASSIFICATION` by whichever caller completed the J1 ledger.
3. **Open the J2 ledger** with all four slots outstanding: `J2.a` (E4), `J2.b` (E5), `J2.c` (E6), `J2.d`
   (E7).
4. **Accept slot fills** only from the four named callers, and only on a finalized-and-read discharge.
5. **Hold the barrier.** `TRANSCRIPT_DERIVED_MINUTES_DRAFT` may not begin while any slot is outstanding.
   **The ledger may not be reduced below four slots for any reason** — least of all the true observation
   that E7 alone already forces the temporal ordering.
6. **Release exactly once.** The caller that completes the ledger invokes
   [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../../../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md) UNCHANGED,
   passing all four payloads together.
7. **Close Lane 2 and Lane 3.** Both have now been consumed twice and owe nothing further. Nothing is owed
   back to either schema: the edge file refused `OUTPUT_PURPOSE_CLASSIFICATION -> EDUCATION_MATERIAL_SCHEMA`
   and `-> DEVELOPMENT_DRAFT_SCHEMA` (R3) — those are Generation-Contract edges consumed at 통합 5, not here.
8. Hand the consumer's two finalized outputs to its own out-edge callers —
   [sync_edge_draft_to_policy_invocation_skill](../sync_edge_draft_to_policy_invocation_skill/SKILL.md)
   (E8, the marked section walk) and
   [sync_edge_draft_to_judgmentset_invocation_skill](../sync_edge_draft_to_judgmentset_invocation_skill/SKILL.md)
   (E9, the expressive-power requirement). **Neither is a new branch**: both land on Lane 1, and the
   remaining three edges (E8, E9, E10) sit under **no barrier**.

## barrier accounting — every edge placed exactly once

| edge | barrier | note |
|---|---|---|
| E1, E2, E3 | **J1** | 3 edges |
| E4, E5, E6, E7 | **J2** — this caller | 4 edges |
| E8, E9, E10 | **none** | 3 edges — sequential handoffs internal to Lane 1, unbarriered because Lane 1 is internally totally ordered, not because they carry less |

**`3 + 4 + 3 = 10`.** Every one of the ten edges is accounted for exactly once by barrier membership.
**Two barriers, not three:** `AI_MEETING_JUDGMENT_SET_SCHEMA` is **join-SHAPED ONLY** and gets none. **There
is no J3.**

## what this caller does NOT do

- **It does not weaken any of the ten edges.** E5 and E6 cross a lane boundary and are **ordinary**
  finalize-then-read handoffs, exactly like the other eight. Concurrency lives between lanes, never on a
  handoff.
- **It does not narrow itself to the transitive reduction.** Four slots, and the reason is written above.
- **It does not own a fan-out**, because none exists after F0.
- **It does not invent a third barrier**, and it does not treat E9/E10 as a barrier pair.
- **It does not add an async parameter to any member.** All five members it touches are invoked UNCHANGED.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> judge_transcript_purpose_invocation.md
- reads -> judge_transcript_purpose_async.md, judge_transcript_purpose_sync.md, judge_transcript_purpose_edge.md, judge_transcript_purpose_mode.md
- fanOutPoint -> none (the composite's only fan-out is F0; no member opens a lane after entry)
- join -> J2 (wait-for-all over 4 producers; 3 of 6 producer pairs incomparable; COVERAGE, not delay)
- barrierSlots -> J2.a (E4) · J2.b (E5) · J2.c (E6) · J2.d (E7)
- consumerSkill -> [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../../../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md)
- feedingCallers -> [sync_edge_record_to_draft_invocation_skill](../sync_edge_record_to_draft_invocation_skill/SKILL.md), [sync_edge_eduschema_to_draft_invocation_skill](../sync_edge_eduschema_to_draft_invocation_skill/SKILL.md), [sync_edge_devschema_to_draft_invocation_skill](../sync_edge_devschema_to_draft_invocation_skill/SKILL.md), [sync_edge_classifier_to_draft_invocation_skill](../sync_edge_classifier_to_draft_invocation_skill/SKILL.md)
- consumerInvokedHere -> by the caller that COMPLETES the ledger, never on a caller's own arrival
- lanesClosedHere -> Lane 2 (education-form) and Lane 3 (development-form), at their SECOND consumption
- previousCaller -> [async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md)
- atomicSkillsUnchanged -> true
