---
name: sync_edge_draft_to_generation_invocation_skill
description: "Edge invocation caller for the sync edge E4 TRANSCRIPT_DERIVED_MINUTES_DRAFT -> ZOOM_REPORT_GENERATION (INTRA-LANE Lane 1, adjacent; feeds the composite's only barrier J1 as slot J1.c, and it is DELAY-BEARING). It does NOT re-invoke the producer — that member was invoked by the E3 caller — it reads the FINALIZED object level and name, the per-entry standing-on requirement with its lifting test, the four absences at THREE states not two, the step-6 ungroundable marks, the standing declaration, and the ABSENCE of a version literal stated AS an absence (validation #3 not-applicable, a third state). It fills its J1 slot and STOPS unless the four-slot ledger is complete. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_draft_to_generation_invocation_skill

Caller skill owning the sync calling behaviour of edge **E4** — an **intra-lane, adjacent** handoff inside
Lane 1 (`minutes-and-generation`), and **slot J1.c** of this composite's single wait-for-all barrier. It does
not modify the atomic skills; it sequences them and preserves `finalize_then_read_before_proceed`.

## intra-lane and adjacent, and still a barrier slot

Lane 1 is internally a directed path — E3 then E4 — and internally totally ordered. E4 crosses **no lane
boundary**. It nonetheless feeds **J1**, because the barrier is a property of the **consumer's fan-in**, not of
the edge's lane membership: `ZOOM_REPORT_GENERATION` has **in-degree 4** and **5 of its 6 producer pairs are
incomparable**, so its producers cannot be covered by fewer than three chains in **any** decomposition.

**This edge is DELAY-BEARING.** `TRANSCRIPT_DERIVED_MINUTES_DRAFT` is an ancestor of nothing but the consumer:
waiting on E1, E2 or E5 entails **nothing** about it. Together with E1 and E2, this slot forms the barrier's
delay content `{E1, E2, E4}` — which is exactly maximum antichain **A₂**.

## the producer is NOT invoked here

`TRANSCRIPT_DERIVED_MINUTES_DRAFT` was invoked exactly once, as a **consumer**, by
[sync_edge_record_to_draft_invocation_skill](../sync_edge_record_to_draft_invocation_skill/SKILL.md) (E3),
which had no barrier to wait at. This caller confirms that member's output is **FINALIZED** and reads it. It
does not restart it.

## the clock, which is what makes this handoff non-negotiable

The producer's step 6 states it: *"This step cannot be moved later. After emission an invented value and a
derived value are **the same string** … The only moment the question is answerable is before the field is
filled."* **The consumer IS the emission.** And the downstream repair is closed by the producer's own refusal
of the substitute: *"review reads the emitted form, so whatever the form could not represent is already
gone."* **Everything on this edge must be finalized before a single section is assembled.**

## the three-states-not-two obligations this caller must not flatten

Two of them, and both are payload, not ceremony.

1. **The four absences.** *No decision was recorded* ≠ *no decision section was produced* · *this action item
   has no identified owner* ≠ omitting the item · *this speaker could not be identified* ≠ a named speaker ·
   *attendance is not derivable from the audio* ≠ an attendance list. **Two of the four are permanently live in
   this deployment** (pairs 3 and 4 — the capture is a single mixed loopback stream with no speaker
   attribution). The consumer must **say** them, not blank them.
2. **The absent version literal, carried AS an absence.** This edge carries **no** version literal, and the
   absence is part of the payload. From it the consumer's pre-report **validation #3 is *not-applicable*** — a
   **third state**, distinct from both *passed* and *skipped*. A composition that reports it as *skipped* has
   collapsed three states into two, which is the exact failure the producer's own pair test exists to catch.

## this IS a join-feeding caller — it does not invoke its consumer on arrival

**What stops this caller invoking on its own arrival.** After discharging its read it marks slot `J1.c` in the
ledger owned by
[async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md)
and **evaluates the whole ledger**. If `J1.a` (E1), `J1.b` (E2) or `J1.d` (E5) is outstanding, **it stops**.
It invokes **only if it is the caller that completes the ledger**.

Three bad inferences are refused by name:

- *"my producer has finalized, so the consumer may start"* — refused. **Arrival is not the trigger.
  Completeness is.**
- *"I am the last member of Lane 1 before the sink, so the other lanes must be done"* — refused. Lane 2 and
  Lane 3 are consumed **at no interior node**; they are still open here and still owe their payloads.
- *"my slot subsumes `J1.d`, because `MEETING_MINUTES_RECORD` is my own producer and must already have
  finalized"* — **refused, and this is the most tempting error in this composite.** It is true that E4
  *entails* MMR finalized — that is precisely why E5 is coverage-only rather than delay-bearing. But **payload
  is not entailed by reachability**: this member refuses to transport E5's payload **by name** (*"The
  prohibition list is not re-derived here"*; *"Not a schema. No field list, no ordering, no file format"*).
  Narrowing the barrier to three slots is a **payload inference**, and a barrier over three edges is a
  failure, not a simplification.

## the route table does not shrink this caller's obligation

Runtime **delivery** fan-in at the generator is 1, 1 or 2 by route, never 4. This producer delivers only on the
minutes route. **That does not release this slot.** Finalize-then-read is a **FINALIZATION** barrier, not a
**DELIVERY** barrier: a producer on an unselected route still finalizes, so the four-slot wait cannot deadlock.

## Procedure (sync: finalize_then_read_before_proceed; join-feeding, intra-lane, delay-bearing)

1. **Do not invoke the producer.**
   [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../../../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md) was invoked once
   already, by the E3 caller. Confirm instead that its output is **FINALIZED**.
2. **READ that finalized output.** The exact payload:
   - the **object's level and name** — *a draft record of the acts this body **appears** to have taken, derived
     from a recognizer's hypothesis of what was said* — with the name **the minutes** refused, and **both**
     collapses refused (a summary of the transcript · the record of the meeting);
   - the **per-entry standing-on requirement with its test** — *lift one entry out of the document and read it
     alone*; a header or banner does **not** satisfy it;
   - the **four absences at three states, not two**, two of them permanently live in this deployment;
   - the **step-6 ungroundable-field marks** at the two identified manufacturing sites — fields to be left
     **unfilled**, not filled;
   - the **standing declaration** — *official of nothing*; the defeater is **standing, not accuracy**;
   - **the absence of a version literal, stated AS an absence.**
3. **Fill slot `J1.c`** in the J1 ledger, carrying the payload just read.
4. **Evaluate the whole ledger.** If `J1.a`, `J1.b` or `J1.d` is outstanding, **STOP here.**
5. **Only if this caller completes the ledger**, invoke
   [ZOOM_REPORT_GENERATION](../../../ZOOM_REPORT_GENERATION/SKILL.md) **exactly once**, UNCHANGED, passing
   **all four** payloads together. The consumer then:
   - enforces the standing-on requirement **at section grain** — *a section whose source link cannot be
     preserved is not assembled in* — which is the division the suite assigns (this producer states the
     **requirement** and is *"Not a schema"* so it cannot enforce it; the consumer **enforces**);
   - carries the standing as an explicit `draft` state, *set, not implied*;
   - treats validation #3 as ***not-applicable***, never as *skipped*.
6. **Lane 1 does not close here** — it closes when the consumer, its own last member, completes.

## Guarantee

`finalize_then_read_before_proceed` — **intra-lane, adjacent, in the transitive reduction, delay-bearing.**
The producer finalizes the object's level and name, the standing-on requirement, the four absences, the
step-6 marks, the standing declaration and the stated absence of a version literal; this caller reads all of
it finalized; the consumer proceeds only afterwards. Discharging this read entitles this caller to fill **one
slot**, not to start the consumer, **and not to narrow the barrier by one**.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> compose_report_content_invocation.md
- reads -> compose_report_content_edge.md (payload E4), compose_report_content_sync.md (guarantee G4), compose_report_content_async.md (J1, barrier decomposition), compose_report_content_mode.md, compose_report_content_sequence.md
- edge -> E4 TRANSCRIPT_DERIVED_MINUTES_DRAFT -> ZOOM_REPORT_GENERATION (sync, INTRA-LANE Lane 1, adjacent; in the transitive reduction {E1,E2,E3,E4})
- transitivelyRedundant -> false
- producerSkill -> [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../../../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md)
- consumerSkill -> [ZOOM_REPORT_GENERATION](../../../ZOOM_REPORT_GENERATION/SKILL.md)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_record_to_draft_invocation_skill](../sync_edge_record_to_draft_invocation_skill/SKILL.md)
- consumerInvokedHere -> only if this caller COMPLETES the J1 ledger; never on its own arrival
- feedsJoin -> J1, slot J1.c, DELAY-BEARING (with E1 and E2 it forms the delay subset = maximum antichain A2)
- barrierOwner -> [async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md)
- siblingSlotCallers -> [sync_edge_eduschema_to_generation_invocation_skill](../sync_edge_eduschema_to_generation_invocation_skill/SKILL.md), [sync_edge_devschema_to_generation_invocation_skill](../sync_edge_devschema_to_generation_invocation_skill/SKILL.md), [sync_edge_record_to_generation_invocation_skill](../sync_edge_record_to_generation_invocation_skill/SKILL.md)
- doesNotSubsume -> J1.d (E5): E4 entails MMR finalized, but entailment of ORDERING is not delivery of PAYLOAD
- laneClosesHere -> false (Lane 1 closes at its own last member, the consumer)
- validationThree -> NOT-APPLICABLE, a third state distinct from passed and skipped (this edge carries the ABSENCE of a version literal, as an absence)
- atomicSkillsUnchanged -> true
