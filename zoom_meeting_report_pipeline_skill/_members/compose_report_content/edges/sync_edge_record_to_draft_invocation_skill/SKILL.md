---
name: sync_edge_record_to_draft_invocation_skill
description: "Edge invocation caller for the sync edge E3 MEETING_MINUTES_RECORD -> TRANSCRIPT_DERIVED_MINUTES_DRAFT — the composite's ONLY BARRIER-FREE edge. It invokes MEETING_MINUTES_RECORD once as the Lane 1 opener at fan-out F0, reads its FINALIZED settled subject, prescribed-acts inventory, three authorities kept apart, standing-and-fixity fact and two measured non-derivables, and then invokes TRANSCRIPT_DERIVED_MINUTES_DRAFT DIRECTLY — no ledger, no slot, no wait — because the consumer has in-degree 1 and is not even join-shaped. This is an intra-lane sequential handoff that crosses no lane boundary. Unbarriered is not lighter: without this inventory the consumer's step-6 walk has nothing to walk. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_record_to_draft_invocation_skill

Caller skill owning the sync calling behaviour of edge **E3** — an **intra-lane, adjacent** handoff inside
Lane 1 (`minutes-and-generation`), and the composite's **only unbarriered edge**. It does not modify the
atomic skills; it sequences them and preserves `finalize_then_read_before_proceed`.

## this caller has NO ledger, NO slot, and NO wait — and that is structural, not a shortcut

`TRANSCRIPT_DERIVED_MINUTES_DRAFT` has **in-degree 1**. It is therefore **not even join-shaped**: there is no
second producer whose finalization could be waited for, and nothing to reconverge. E3 crosses **no lane
boundary** — both endpoints sit on Lane 1, which is internally a directed path (E3 then E4) and internally
**totally ordered**.

**No barrier is to be invented at this node.** The composite has exactly **one** in-degree-≥2 member, and it
is the sink. The accounting locks it: `{E1, E2, E4, E5}` at **J1** plus `{E3}` unbarriered = **4 + 1 = 5**,
the edge file's row count. A reader that opens a ledger here has miscounted the barriers and broken that sum.

## how this caller differs from the four barrier-feeding ones

| | this caller (E3) | the four J1-feeding callers (E1, E2, E4, E5) |
|---|---|---|
| consumer's in-degree | **1** | **4** |
| consumer's producer pairs | none to compare | **5 of 6 incomparable** |
| ledger | **none exists, and none may be created** | **yes — the four-slot J1 ledger** |
| on discharging its read | **invoke the consumer directly** | **fill a slot, evaluate, STOP unless complete** |
| who invokes the consumer | **this caller, always** | **whichever caller completes the ledger — not decidable in advance** |
| why that is sound | a single producer is an ordinary precondition, not a reconvergence | arrival order is genuinely undetermined across three lanes |
| lane boundary crossed | **none** — intra-lane, adjacent | E1 and E2 cross one; E4 and E5 do not, but all four feed the barrier |

**Unbarriered is not lighter.** E3 carries the settled subject, the prescribed-acts inventory the consumer's
step-6 walk actually walks, the three authorities kept apart, the standing-and-fixity fact and the two
measured non-derivables. It is unbarriered because Lane 1 is internally totally ordered, **not** because it
carries less.

## Lane 1 opens here, at F0, and does NOT close here

`MEETING_MINUTES_RECORD` has in-degree 0 and is the Lane 1 opener at fan-out **F0**. It is also the
composite's **only out-degree-2 member — and it opens no lane**: both of its out-edges (E3 here, E5 the
forward skip) land inside Lane 1. **No member opens a lane after entry.**

Lane 1 continues past this handoff to `ZOOM_REPORT_GENERATION`, where the composite's single barrier sits.

## the producer is invoked here, ONCE — and read twice

`MEETING_MINUTES_RECORD` is invoked **exactly once, by this caller**. Its finalized output is read a **second**
time, for a **different payload**, by
[sync_edge_record_to_generation_invocation_skill](../sync_edge_record_to_generation_invocation_skill/SKILL.md)
(E5). **One invocation, two reads.** That caller does not restart the producer, and this caller does not
carry E5's payload on its behalf — the consumer of E3 refuses to transport it, by name.

## Procedure (sync: finalize_then_read_before_proceed; intra-lane, adjacent, BARRIER-FREE)

1. **Invoke [MEETING_MINUTES_RECORD](../../../MEETING_MINUTES_RECORD/SKILL.md) exactly once, UNCHANGED**, as
   the Lane 1 opener at fan-out **F0**. Pass no sync parameter.
2. **Confirm its output is FINALIZED, then READ it.** The exact payload:
   - the **settled subject** — a record of the body's **ACTS**, not of what was said — carried as an
     already-answered, **one-way** fact, **not re-asked**;
   - the **prescribed-acts inventory**: kind of meeting · body, date, time, place · all main motions except
     normally those withdrawn · the **maker** of each main motion · vote counts when a count was ordered plus
     the full tellers' report on a ballot · points of order and appeals with disposition and the chair's
     stated reasons · disorderly words that got a member named;
   - the **three authorities kept apart** — deliberative-practice minimum · governance and evidentiary
     expectation · contemporary operational practice — so the walk is **not** run against a merged fourth list
     no authority states;
   - the **standing and fixity fact** — *"No writer can produce approved minutes"*, approval being the body's
     constitutive act;
   - the producer's own **measured non-derivables for this deployment** — the *maker* of a main motion, and
     *attendance*.
3. **Read nothing in flight.** The consumer's **step 6 has no inventory to walk** before this producer
   finalizes, and its **step 5 pair 4 has nothing to be an absence OF** without the two non-derivables. The
   producer's own clock makes it non-negotiable: *ask this late and the honest outcome is rebuild, not
   revise.*
4. **Invoke [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../../../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md) exactly
   once, UNCHANGED**, passing the payload read. **Directly — no ledger is consulted, no slot is filled, and
   nothing is waited for.** The read is unambiguous because the consumer waits on exactly one finalization.
5. **Do NOT close Lane 1.** The lane continues to `ZOOM_REPORT_GENERATION` and carries the composite's only
   barrier at its last member. The consumer's own onward handoff is
   [sync_edge_draft_to_generation_invocation_skill](../sync_edge_draft_to_generation_invocation_skill/SKILL.md)
   (E4).
6. **Do NOT carry E5's payload.** The consumer refuses both of it **by name** — *"The prohibition list is not
   re-derived here"* and *"Not a schema. No field list, no ordering, no file format."* Anything this caller
   forwarded on E5's behalf would be an invention. E5 is a **separate caller** with a separate read of the
   same finalized producer.
7. **The reverse relation is not this caller's to draw.** `TDMD → MMR` was hard-rejected upstream as a
   `DuplicateInverseEdge` and refused here from both members' own fences (R3). The subject question is stated
   **one-way**; nothing the specification produces re-enters the standard.

## Guarantee

`finalize_then_read_before_proceed` — **intra-lane, adjacent, in the transitive reduction, and unbarriered.**
The producer finalizes the subject, the inventory, the three authorities, the fixity fact and the two
non-derivables; this caller reads all of it finalized; the consumer then proceeds. Because the consumer has a
single producer, **discharging this read entitles this caller to invoke the consumer** — the only sync caller
in this composite of which that is true without a ledger.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> compose_report_content_invocation.md
- reads -> compose_report_content_edge.md (payload E3), compose_report_content_sync.md (guarantee G3), compose_report_content_async.md (F0, Lane 1, barrier accounting 4+1=5), compose_report_content_mode.md, compose_report_content_sequence.md
- edge -> E3 MEETING_MINUTES_RECORD -> TRANSCRIPT_DERIVED_MINUTES_DRAFT (sync, INTRA-LANE Lane 1, adjacent; in the transitive reduction {E1,E2,E3,E4})
- transitivelyRedundant -> false
- producerSkill -> [MEETING_MINUTES_RECORD](../../../MEETING_MINUTES_RECORD/SKILL.md)
- consumerSkill -> [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../../../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md)
- producerInvokedHere -> true (exactly once, Lane 1 opener at F0)
- consumerInvokedHere -> true, directly and always (consumer in-degree 1)
- feedsJoin -> none — BARRIER-FREE; the consumer has in-degree 1 and is not even join-shaped
- barrierAccounting -> {E1,E2,E4,E5} at J1 + {E3} unbarriered = 4 + 1 = 5
- secondReaderOfThisProducer -> [sync_edge_record_to_generation_invocation_skill](../sync_edge_record_to_generation_invocation_skill/SKILL.md) (E5, different payload, no re-invocation)
- nextCallerInLane -> [sync_edge_draft_to_generation_invocation_skill](../sync_edge_draft_to_generation_invocation_skill/SKILL.md)
- laneOpensHere -> true (Lane 1, minutes-and-generation, at F0)
- laneClosesHere -> false (Lane 1 runs to the composite's end)
- atomicSkillsUnchanged -> true
