---
name: async_edge_fanout_f0_join_j1_invocation_skill
description: "Async fan-out/join caller for F0 -> J1. At composite entry it dispatches all THREE lanes INDEPENDENTLY — record-standard-and-trunk, education-form, development-form — and it OWNS the J1 wait-for-all barrier ledger at OUTPUT_PURPOSE_CLASSIFICATION over {MEETING_MINUTES_RECORD (E1), EDUCATION_MATERIAL_SCHEMA (E2), DEVELOPMENT_DRAFT_SCHEMA (E3)}. All three producer pairs are incomparable — the producer set IS the composite's maximum antichain — so arrival order is genuinely undetermined and the consumer is invoked by whichever feeding caller finds the ledger COMPLETE, never by a caller on its own arrival. Lanes 2 and 3 do NOT close here: each is consumed again at J2. Calls the atomic skills unchanged; adds no async parameter to them."
---

# async_edge_fanout_f0_join_j1_invocation_skill

Caller skill owning **fan-out F0** — the composite's only fan-out point — and **join J1**, the first of its
two wait-for-all barriers. It does not modify any atomic skill: it dispatches three independent lanes and it
holds the barrier those lanes first reconverge at.

**Guarantee: `independent_dispatch_then_join`.**

## What F0 dispatches, and why the three dispatches are independent

F0 is a fan-out **by absence**: it has no producer. Three members have in-degree 0 — each fed only by the
composite's boundary input, the sealed transcript artifact with its stated evidentiary ceiling — so nothing
ever ordered them against each other.

| lane opened | member | dispatched through |
|---|---|---|
| **Lane 1 — `record-standard-and-trunk`** | [MEETING_MINUTES_RECORD](../../../MEETING_MINUTES_RECORD/SKILL.md) | [sync_edge_record_to_classifier_invocation_skill](../sync_edge_record_to_classifier_invocation_skill/SKILL.md) |
| **Lane 2 — `education-form`** | [EDUCATION_MATERIAL_SCHEMA](../../../EDUCATION_MATERIAL_SCHEMA/SKILL.md) | [sync_edge_eduschema_to_classifier_invocation_skill](../sync_edge_eduschema_to_classifier_invocation_skill/SKILL.md) |
| **Lane 3 — `development-form`** | [DEVELOPMENT_DRAFT_SCHEMA](../../../DEVELOPMENT_DRAFT_SCHEMA/SKILL.md) | [sync_edge_devschema_to_classifier_invocation_skill](../sync_edge_devschema_to_classifier_invocation_skill/SKILL.md) |

Independence was verified pair by pair, not assumed. The three pairs `MMR ∥ EDU`, `MMR ∥ DEV`, `EDU ∥ DEV`
are **the composite's entire incomparability set** — 3 of 21 member pairs — and each is a relation the edge
file examined and **refused on stated grounds** (R12 twice; R7 in both directions, *parallel siblings*, each
member naming the other and each saying the relation is not an edge). None of the three is an unexamined
absence.

**This is the ONLY fan-out in the composite, and that was checked rather than assumed.** Four members have
out-degree ≥ 2 — `MEETING_MINUTES_RECORD` (E1, E4), `EDUCATION_MATERIAL_SCHEMA` (E2, E5),
`DEVELOPMENT_DRAFT_SCHEMA` (E3, E6), `TRANSCRIPT_DERIVED_MINUTES_DRAFT` (E8, E9) — and **all four send both
out-edges into Lane 1**. No member opens a lane after entry. Every lane that will ever exist already exists
at F0, and the concurrency profile is **`3 → 1 → 1`**.

**Width 3 is a CEILING, not an instruction.** Anything in flight together is an antichain, and the maximum
antichain here is provably 3 (exhaustive case split, cross-checked by Dilworth: minimum chain cover = 3).
**No caller may ever dispatch a fourth concurrent member.** Equally, width 3 is *permitted, not forced* — a
schedule that runs the three sources one after another violates nothing, because none of the three owes
anything to the others. This caller neither forces nor forbids overlap; it only forbids the consumer
starting early.

## J1 — the wait-for-all barrier this caller OWNS

**Consumer: [OUTPUT_PURPOSE_CLASSIFICATION](../../../OUTPUT_PURPOSE_CLASSIFICATION/SKILL.md).
Producers: 3. Slots: 3.**

| slot | edge | producer | filled by | payload finalized, then read |
|---|---|---|---|---|
| **J1.a** | E1 | [MEETING_MINUTES_RECORD](../../../MEETING_MINUTES_RECORD/SKILL.md) (Lane 1) | [sync_edge_record_to_classifier_invocation_skill](../sync_edge_record_to_classifier_invocation_skill/SKILL.md) | the **subject answer** — a record of the body's *acts* or of what was *said* — as a **merits-based block on the `meeting_minutes` candidate**; the **prescribed-acts inventory** as the standard-side field set for the row whose destination is `none`; the **named non-derivable elements** (the *maker* of a main motion, and *attendance*) |
| **J1.b** | E2 | [EDUCATION_MATERIAL_SCHEMA](../../../EDUCATION_MATERIAL_SCHEMA/SKILL.md) (**Lane 2**) | [sync_edge_eduschema_to_classifier_invocation_skill](../sync_edge_eduschema_to_classifier_invocation_skill/SKILL.md) | the **choose/block gate verdict** for the `education_material` kind against this material, **naming which clause fired**; and the **ten required fields as a MENU** |
| **J1.c** | E3 | [DEVELOPMENT_DRAFT_SCHEMA](../../../DEVELOPMENT_DRAFT_SCHEMA/SKILL.md) (**Lane 3**) | [sync_edge_devschema_to_classifier_invocation_skill](../sync_edge_devschema_to_classifier_invocation_skill/SKILL.md) | the **choose/block gate verdict** for the `development_draft` kind with the clause that fired; the **twelve required fields as a MENU**; and the **STATED-vs-IMPLIED boundary** as a condition on routability |

### why this is a REAL barrier and not an ordinary precondition

In-degree 3 alone would not make a barrier. Three producers sitting one after another on a single chain
satisfy in-degree 3 for free — the last finalizing already implies the first two did, and the "wait" is a
precondition discharged at no cost.

**That is emphatically not the case here.** All `C(3,2) = 3` producer pairs are **incomparable**, so
**0 of 3 producer pairs are comparable**. No two of the three can share a chain in *any* minimum cover, so
this is a cross-lane reconvergence under every decomposition, not only the one written in the async file.
**No producer's finalization tells you anything whatsoever about any other's.** The producer set **is** the
composite's unique maximum antichain and is exactly Kahn level 0 — **this is the strongest form the
"different groups" clause can take.**

### what the barrier is FOR, substantively

The classifier's confirm test *"has to be run against the **destination**"*, and it has three destinations.
They arrive along three genuinely concurrent paths. **The concrete failure the wait prevents:** running the
comparison against two of three settled destinations would let a purpose be selected against a destination
whose own gate had not yet fired — a plausible misclassification, which is indistinguishable from a correct
one.

### the barrier rule, binding on all three feeding callers

1. A feeding caller discharges its own `finalize_then_read_before_proceed` guarantee: the producer's output
   must be **FINALIZED**, and the caller must **READ** it. Nothing else fills a slot.
2. The caller marks its slot **discharged**, carrying the payload it read.
3. The caller then **evaluates the whole ledger**.
   - **If any slot is outstanding → the caller STOPS.** It does not invoke
     `OUTPUT_PURPOSE_CLASSIFICATION`. It does not partially start it. It does not hand its payload to
     another lane to carry.
   - **If and only if ALL THREE slots are discharged → this caller invokes the consumer exactly once**,
     passing all three payloads together.
4. Fill-mark, ledger-evaluate and invoke are **one indivisible step** per caller, so exactly one caller can
   observe the transition to complete, and the consumer is invoked exactly once.

**Arrival is not the trigger. Completeness is.** Three bad inferences are named and refused:

- *"my producer has finalized, so the consumer may start"* — refused at all three feeding callers;
- *"I am the only source whose payload is a standard rather than a schema, so I lead"* — refused at E1;
- *"I sit later in the sequence file's recorded linear extension, so the others must already be done"* —
  refused everywhere. That extension places the three sources at positions 1, 2, 3 and the classifier at 4,
  but it is **one of exactly six** valid linearizations and a property of that arbitrary choice, not of the
  structure. **The structure orders none of the three against each other.** It is not used here.

**The static-designation pattern is NOT imported here.** `meeting_open_and_invite` designated in advance
which of two callers would invoke a shared consumer while the other discharged-and-stopped. That was sound
there because its producers were **mutually comparable**, so arrival order was known. It is unsound at J1,
where 0 of 3 producer pairs are comparable. (It *is* used in this composite, correctly, at the one node
whose producers are comparable — see
[sync_edge_policy_to_judgmentset_invocation_skill](../sync_edge_policy_to_judgmentset_invocation_skill/SKILL.md).)

## Lanes 2 and 3 do NOT close at J1

**This is the trap this composite sets, and it is stated here because nothing else in the structure says
it.** Lane 2 and Lane 3 are each a **single member**, so there is no internal progression to make a second
consumption visible.

Each is consumed **twice**: at **J1** its choose/block gate verdict is compared as a destination (E2, E3),
and at **J2** its required-field menu is handed over as the form to be walked (E5, E6). Two consumptions,
two distinct payloads, two different barriers.

**A lane does not close at the first join it feeds. Group 2 closes at J2. Group 3 closes at J2.** Any reader
that models a lane as ending at its first join would silently drop E5 and E6 — and with them the two menus,
which is the one thing E7 provably cannot supply, because *a node that emits a decision cannot forward a
payload it never held*. The second consumption is held by
[async_edge_join_j2_invocation_skill](../async_edge_join_j2_invocation_skill/SKILL.md).

## Procedure

1. **Dispatch F0.** Start Lane 1 through
   [sync_edge_record_to_classifier_invocation_skill](../sync_edge_record_to_classifier_invocation_skill/SKILL.md),
   Lane 2 through
   [sync_edge_eduschema_to_classifier_invocation_skill](../sync_edge_eduschema_to_classifier_invocation_skill/SKILL.md),
   and Lane 3 through
   [sync_edge_devschema_to_classifier_invocation_skill](../sync_edge_devschema_to_classifier_invocation_skill/SKILL.md).
   Dispatch them **independently**: no dispatch consumes another's output and none waits on another. Each of
   the three members is invoked UNCHANGED and **exactly once**, by the caller named above.
2. **Open the J1 ledger** with all three slots outstanding: `J1.a` (E1), `J1.b` (E2), `J1.c` (E3).
3. **Accept slot fills** only from the three named callers, and only on a finalized-and-read discharge.
4. **Hold the barrier.** `OUTPUT_PURPOSE_CLASSIFICATION` may not begin while any slot is outstanding —
   regardless of which lane arrived first, how late another lane is, or where any producer sits in any
   reading order.
5. **Release exactly once.** The caller that completes the ledger invokes
   [OUTPUT_PURPOSE_CLASSIFICATION](../../../OUTPUT_PURPOSE_CLASSIFICATION/SKILL.md) UNCHANGED, passing all
   three payloads together. The consumer proceeds to its step 7 — *"the only step that produces a fact"* —
   only on the strength of all three.
6. **Do NOT close Lane 2 or Lane 3.** They have reconverged into Lane 1 for the gate verdicts only. Each
   still owes its **form** to J2 (E5, E6). Register both lanes as still open with
   [async_edge_join_j2_invocation_skill](../async_edge_join_j2_invocation_skill/SKILL.md).
7. Hand the consumer's finalized decision to
   [sync_edge_classifier_to_draft_invocation_skill](../sync_edge_classifier_to_draft_invocation_skill/SKILL.md)
   (E7), which registers at J2. This caller does not invoke that caller as a new branch — **no lane opens
   after F0.**

## what this caller does NOT do

- **It does not weaken any of the ten edges.** Every edge in this composite, including the cross-lane ones
  (E2, E3, E5, E6), remains a **sync finalize-then-read handoff**. Concurrency lives in the gaps *between*
  lanes, never on a handoff. **No edge here is "async instead of sync".**
- **It does not invent parallelism.** Concurrency is claimed for exactly the 3 incomparable pairs and for
  nothing else. All ten edges remain dependencies and remain ordered.
- **It does not own a second fan-out.** There is none — checked against all four out-degree-≥2 members.
- **It does not invent a third barrier.** `AI_MEETING_JUDGMENT_SET_SCHEMA` is **join-SHAPED ONLY**. There is
  no J3.
- **It does not add an async parameter to any member.** `MEETING_MINUTES_RECORD`,
  `EDUCATION_MATERIAL_SCHEMA`, `DEVELOPMENT_DRAFT_SCHEMA` and `OUTPUT_PURPOSE_CLASSIFICATION` are invoked
  UNCHANGED. The barrier lives here, in the caller.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> judge_transcript_purpose_invocation.md
- reads -> judge_transcript_purpose_async.md, judge_transcript_purpose_sync.md, judge_transcript_purpose_edge.md, judge_transcript_purpose_mode.md
- fanOutPoint -> F0 (composite entry, fan-out by absence; opens Lanes 1, 2 and 3 — the composite's ONLY fan-out)
- join -> J1 (wait-for-all over 3 producers; 0 of 3 producer pairs comparable; the producer set IS the maximum antichain)
- barrierSlots -> J1.a (E1) · J1.b (E2) · J1.c (E3)
- consumerSkill -> [OUTPUT_PURPOSE_CLASSIFICATION](../../../OUTPUT_PURPOSE_CLASSIFICATION/SKILL.md)
- laneOpeners -> [MEETING_MINUTES_RECORD](../../../MEETING_MINUTES_RECORD/SKILL.md), [EDUCATION_MATERIAL_SCHEMA](../../../EDUCATION_MATERIAL_SCHEMA/SKILL.md), [DEVELOPMENT_DRAFT_SCHEMA](../../../DEVELOPMENT_DRAFT_SCHEMA/SKILL.md)
- feedingCallers -> [sync_edge_record_to_classifier_invocation_skill](../sync_edge_record_to_classifier_invocation_skill/SKILL.md), [sync_edge_eduschema_to_classifier_invocation_skill](../sync_edge_eduschema_to_classifier_invocation_skill/SKILL.md), [sync_edge_devschema_to_classifier_invocation_skill](../sync_edge_devschema_to_classifier_invocation_skill/SKILL.md)
- consumerInvokedHere -> by the caller that COMPLETES the ledger, never on a caller's own arrival
- lanesClosedHere -> none (Lanes 2 and 3 are consumed here but close at J2)
- nextCaller -> [async_edge_join_j2_invocation_skill](../async_edge_join_j2_invocation_skill/SKILL.md)
- atomicSkillsUnchanged -> true
