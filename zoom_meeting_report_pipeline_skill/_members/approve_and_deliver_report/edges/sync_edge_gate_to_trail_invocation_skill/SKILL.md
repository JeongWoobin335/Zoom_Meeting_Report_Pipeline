---
name: sync_edge_gate_to_trail_invocation_skill
description: "Edge invocation caller for the sync edge E5 HUMAN_REVIEW_APPROVAL_GATE -> ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL — a derived edge that SKIPS TWO members. It re-reads the gate's FINALIZED approval record DIRECTLY as who reviewed, what was released, and the timestamped REVIEW half of the delivery precondition, because the delivery path carries NONE of it and because a witness that learned its ordering along the path it witnesses would be attesting on the word of one of the things ordered. It then STOPS without invoking the consumer: the trail is invoked once, by the E6 caller. COVERAGE-ONLY, no ledger, no barrier. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_gate_to_trail_invocation_skill

Caller skill owning the sync calling behaviour of edge **E5** — **derived from the consumer's own text, and
it SKIPS TWO members**. It does not modify the atomic skills; it sequences them and preserves
`finalize_then_read_before_proceed`.

**This caller invokes neither member.** The producer was invoked by
[sync_edge_gate_to_dispatch_invocation_skill](../sync_edge_gate_to_dispatch_invocation_skill/SKILL.md) (E1);
the consumer is invoked by
[sync_edge_dispatch_to_trail_invocation_skill](../sync_edge_dispatch_to_trail_invocation_skill/SKILL.md)
(E6). This caller owns a **second, direct read of one persisted object**, and that is the whole of its job.

## POSITION IS NOT SATISFACTION — and here the path carries NONE of the payload

The producer is at the head of the order and the consumer at its tail, so a reader may assume the payload
arrives along the chain. **It does not. The two intervening members refuse to carry it, BY NAME, on their own
boundaries:**

- `MEETING_OUTPUT_DELIVERY_DISPATCH` — *"**not the approval gate** … this node **enforces the precondition
  but makes no decision**"*, and its named report-back target is `MEETING_REPORT_JOB_STATE`, **a non-member**.
- `OUTBOUND_CHANNEL_ADAPTER` — *"**does not decide whether an artifact is approved**"*, and the only thing it
  emits is *delivered/failed + provider message id*. **A reviewer's name cannot be inside a provider message
  id.**

**This is not the weak case of a shortcut that duplicates a path. The path does not carry the payload at
all.** *Ran* is not *was read*, and an ordering position delivers nothing.

## the SECOND, independent ground the transitive question cannot reach: WITNESS INDEPENDENCE

The consumer's **§4** attests **that review preceded delivery**. If it learned that review happened only by
being told so **along the delivery path**, it would be attesting an ordering **on the word of one of the
things ordered**.

Its own discipline: *"Record. **Perform nothing you record.**"* And its consequence: *a witness that performed
what it witnesses is worthless as a witness.* **The same principle that forbids any edge OUT of the consumer
requires this edge IN, sourced from the producer DIRECTLY.**

**So even if some intermediary could be made to relay the record, this caller would still have to read it
from the producer.** Independence of the witness is a property of **where the read comes from**, not only of
what the consumer refrains from doing.

## ONE PERSISTED OBJECT, read TWICE — not two copies of a message

The **same** approval record is read by
[sync_edge_gate_to_dispatch_invocation_skill](../sync_edge_gate_to_dispatch_invocation_skill/SKILL.md) (E1),
as the operand of the dispatch's **own** §3 gate-check, and by **this caller**, as *who reviewed* and *what
was released*. **Two different members read the same artifact at two different moments, and neither read is
the other.**

Therefore the record must be **durable and independently readable — written, read back after write, and
surviving the context that wrote it** — *"or member 1's record-before-route is not enforceable."* **A model of
this caller as a message handed along at release time would defeat the producer's own record-before-route
guarantee and would break witness independence in the same stroke.**

**One invocation of the producer, two reads. This caller does not restart it**, and the E1 caller does not
carry this payload on its behalf.

## COVERAGE-ONLY at a join-SHAPED fan-in — and coverage is not nothing

`ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL` has **in-degree 3**, and **all 3 of 3 producer pairs are comparable** —
`GATE < DISP` (E1), `GATE < ADPT` (E1 then E2), `DISP < ADPT` (E2). **The producer set is a CHAIN. The node is
join-SHAPED and NOT join-BEHAVED.** There is **no antichain of size 2 anywhere in this graph**, so the
*different groups* clause fails unconditionally and in every decomposition.

**No ledger is opened here and none may be created. No barrier exists at this node or anywhere in this
composite: `0 barriered + 6 unbarriered = 6`.**

**By the END order the delay collapses onto E6** — waiting on E6 entails that this producer has finalized,
since `GATE < DISP` by E1. **So this caller is COVERAGE-ONLY: `1 delay (E6) + 2 coverage (E5, E4) = 3`.** ✓

**But domination is not absorption.** E6 finalizes strictly later and still **cannot carry a reviewer
identity, a timestamp or an edit list**, and cannot supply witness independence at all. **Coverage is owed its
own guarantee, and dropping this caller is one of the four named merges that FAIL the guard.**

## Procedure (sync: finalize_then_read_before_proceed; direct re-read, coverage-only, invokes neither member)

1. **Do NOT invoke the producer.** `HUMAN_REVIEW_APPROVAL_GATE` is invoked **exactly once**, by the E1
   caller, as the composite's in-degree-0 opener. This caller re-reads its **same finalized output**, for a
   different consumer and a different payload.
2. **Confirm the producer's output is FINALIZED, then READ it DIRECTLY.** The exact payload:
   - **(a) the approval record** — reviewer identity, timestamp, decision, edits — the operand of the
     consumer's **fifth question, *who reviewed***;
   - **(b) the routing outcome** — what the approve/edit decision released over the forward edge — the
     operand of the consumer's **sixth question, *what was released***;
   - **(c) the REVIEW half of the delivery precondition, carried WITH ITS TIMESTAMP**, which is what makes
     the consumer's §4 ordering witness performable at all.
3. **Read from the producer's own finalized record, never relayed.** Reading it along the delivery path would
   destroy the witness independence the consumer's §4 depends on, and the path provably carries none of it in
   any case.
4. **Treat the record as a PERSISTED OBJECT.** It must still be readable at this moment, independently of the
   context that produced it — the same object the E1 caller read earlier, not a copy forwarded at release
   time.
5. **STOP. Do NOT invoke the consumer.** The trail is invoked **exactly once**, by the E6 caller. Do not
   partially start it, do not hand this payload to another caller to carry as its own, and **do not open a
   ledger** — there is nothing to reconverge.
6. **Hand the read payload to the trail's single invocation as a precondition of it**, so that when the
   consumer runs, questions five and six have real upstream artifacts to resolve to and its §4 has the
   **review half** in hand — to be witnessed **alongside**, and never in place of, the **delivery-control
   half** that arrives on E6. *"Review **and delivery control** pass"* is **ONE ordering claim with TWO
   preconditions on the same side of one send**, and **neither producer can supply the other's half**,
   because each is one of the things being ordered.
7. **Do NOT convert this read into a claim about the reject path.** *Reject* never crosses any edge in this
   composite: it is F3, targeting a non-member, and it **exits**. The producer's guard is carried verbatim —
   *"the decision's outcome count (3) is not the forward fan-out (1) — a count is not a sense."*
8. **Do NOT phrase anything here as a whole-span ordering between members.** The dispatch's span **encloses**
   the adapter's, so the END order is not the START order; **enclosure is nesting, not concurrency**, and no
   caller in this composite may be written as *"position k finishes before position k+1 starts."*
9. **Do NOT draw any edge out of the consumer.** Terminus `precedes` = `none` is a **VALUE**; F5 leaves the
   composite; R4/R5/R6 refused every reverse pair. **No caller exists for any of them.**

## Guarantee

`finalize_then_read_before_proceed` — **producer finalize WHOLE-SPAN, consumer read at SPAN ENTRY (§3 and
§4), a DIRECT second read of ONE persisted object, COVERAGE-ONLY, unbarriered.** The gate finalizes the
approval record, the routing outcome and the timestamped review half; this caller reads all three finalized,
**directly from the producer**; only then may the trail answer *who reviewed* and *what was released* or
perform its §4 witness. **Discharging this read does NOT entitle this caller to invoke the consumer.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> approve_and_deliver_report_invocation.md
- reads -> approve_and_deliver_report_edge.md (payload E5, derived and skipping two members), approve_and_deliver_report_sync.md (guarantee G5, two reads of one persisted record), approve_and_deliver_report_mode.md (trail join-SHAPED only; coverage-only yet irreducible), approve_and_deliver_report_sequence.md (E5 skips two positions; gap 3)
- noAsyncFileExists -> true — no lane, fan-out point or barrier exists anywhere in this composite
- edge -> E5 HUMAN_REVIEW_APPROVAL_GATE -> ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL (sync, derived from the consumer's own Bind table and §3/§4; skips TWO members)
- transitivelyRedundant -> true under both readings, and NOT removable — the path carries none of the payload, plus witness independence, which the transitive question cannot reach
- producerSkill -> [HUMAN_REVIEW_APPROVAL_GATE](../../../HUMAN_REVIEW_APPROVAL_GATE/SKILL.md)
- consumerSkill -> [ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL](../../../ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL/SKILL.md)
- producerInvokedHere -> false (invoked once, by the gate -> dispatch caller)
- producerInvokedBy -> [sync_edge_gate_to_dispatch_invocation_skill](../sync_edge_gate_to_dispatch_invocation_skill/SKILL.md)
- consumerInvokedHere -> false — this caller discharges its read and STOPS
- consumerInvokedBy -> [sync_edge_dispatch_to_trail_invocation_skill](../sync_edge_dispatch_to_trail_invocation_skill/SKILL.md) (E6, the composite's LAST finalize by the END order)
- producerFinalizeGrain -> whole-span
- consumerReadGrain -> span entry, the trail's §3 and §4
- fanInRole -> COVERAGE-ONLY (reviewer identity, timestamp, edit list, and witness independence — none transportable by any intermediary); `1 delay (E6) + 2 coverage (E5, E4) = 3`
- feedsJoin -> none — the consumer is join-SHAPED, NOT join-BEHAVED; its producers are a chain; `0 barriered + 6 unbarriered = 6`
- sameProducerObjectReadBy -> [sync_edge_gate_to_dispatch_invocation_skill](../sync_edge_gate_to_dispatch_invocation_skill/SKILL.md) (E1 — one persisted approval record, two reads, no re-invocation)
- pairedPreconditionHalfAt -> [sync_edge_dispatch_to_trail_invocation_skill](../sync_edge_dispatch_to_trail_invocation_skill/SKILL.md) (E6 carries the DELIVERY-CONTROL half; neither half substitutes for the other)
- claimsAboutOtherSpans -> none
- atomicSkillsUnchanged -> true
