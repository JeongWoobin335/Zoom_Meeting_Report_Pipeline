---
name: sync_edge_adapter_to_trail_invocation_skill
description: "Edge invocation caller for the sync edge E4 OUTBOUND_CHANNEL_ADAPTER -> ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL (B32, the sealed tail relation). It reads the adapter's FINALIZED per-send result as EVIDENCE — delivered/failed plus the PROVIDER MESSAGE ID, the external system's own name for what it accepted — which no other edge in this composite can carry, and then STOPS without invoking the consumer: the trail is invoked once, by the E6 caller, whose finalize is provably last. COVERAGE-ONLY at the fan-in, and coverage is not nothing. No ledger, no slot, no barrier — the trail's three producers are a CHAIN. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_adapter_to_trail_invocation_skill

Caller skill owning the sync calling behaviour of edge **E4**, the sealed backbone relation **B32** and the
audit trail's one real incoming backbone edge. It does not modify the atomic skills; it sequences them and
preserves `finalize_then_read_before_proceed`.

**This caller invokes neither member.** The producer was invoked by
[sync_edge_dispatch_to_adapter_invocation_skill](../sync_edge_dispatch_to_adapter_invocation_skill/SKILL.md)
(E2), once per target channel. The consumer is invoked by
[sync_edge_dispatch_to_trail_invocation_skill](../sync_edge_dispatch_to_trail_invocation_skill/SKILL.md)
(E6). See `§ who invokes the trail`.

## the consumer is JOIN-SHAPED and NOT JOIN-BEHAVED — no ledger, no slot, no barrier

`ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL` has **in-degree 3** — E5 from the gate, E6 from the dispatch, E4 here.
**It is join-SHAPED. It is NOT join-BEHAVED, and no wait-for-all exists at it.**

All **3 of 3** producer pairs are **comparable**: `GATE < DISP` (E1), `GATE < ADPT` (E1 then E2),
`DISP < ADPT` (E2). **The producer set is a CHAIN.** Producers fall into different groups **if and only if**
at least two of them are mutually incomparable, and **there is no antichain of size 2 anywhere in this
composite's graph** — so the clause fails unconditionally, in every decomposition, not merely in the one
lane this composite happens to have.

**Its fan-in is three sequential reads of three separately persisted upstream artifacts — three points along
one line, not three arms arriving together.** A fan-in can span the whole height of an order and still be a
chain, and **a chain is not a barrier.**

**No ledger is opened here and none may be created.** `0 barriered + 6 unbarriered = 6` — the edge file's
row count. A reader who opens a ledger at this node has miscounted the barriers, broken that sum and
contradicted the mode file.

## who invokes the trail — designated STATICALLY, and why that is sound here

> **Decision: [sync_edge_dispatch_to_trail_invocation_skill](../sync_edge_dispatch_to_trail_invocation_skill/SKILL.md)
> (E6) invokes `ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL`. THIS caller discharges its guarantee and STOPS without
> invoking. So does the E5 caller.**

**The designation is decidable in advance precisely because the producers are a chain**, and it is the same
reasoning `meeting_open_and_invite` applied at its own shared consumer. The **ledger/undetermined-arrival**
model of `compose_report_content` — where 5 of 6 producer pairs were incomparable and no invoker could be
named ahead of time — **is NOT imported here and must not be.**

**And the last finalize is E6, not this one — the natural guess is wrong.** By **START** order the last
producer before the trail is the adapter; **by END order — the order that governs finalization — it is the
dispatch**, because the dispatch's span **encloses** the adapter's and its §7 audit is written **from** what
the adapter returned. Waiting on E6 entails that every adapter invocation has returned, hence that every
payload of this caller exists; waiting on this caller entails nothing about E6.

**This caller is therefore COVERAGE-ONLY: `1 delay-bearing (E6) + 2 coverage-only (E5, E4) = 3`.** ✓

## coverage is NOT nothing — domination is not absorption

**The provider message id travels on no other path.** The dispatch's vocabulary is
`queued` / `sent` / `failed` — **a state**. A provider message id **is not a state**; it is the external
system's own name for what it accepted, and the dispatch has **no name for it at all**. So E6 cannot relay
it, however much later it finalizes.

The composite's inherited delivery-claim ceiling turns on exactly that distinction: the claim's subject is an
**ADDRESS**, the strong `delivered` is **unrepresentable**, and what the trail can point at is the provider's
acceptance and its identifier — nothing further. **A trail that could only say `sent` would be recording the
pipeline's own opinion of itself.**

**Dropping this caller is one of the named merges that FAIL the guard.** Under the as-drawn reading it looks
redundant via `E3 → E6` — but **E4 and E6 are jointly non-removable even there** (each is justified by a path
through the other, and deleting both destroys reachability into the trail from two of its three producers),
and **under the accepted reading it is irredundant outright**. The sealed tail relation B32 was never
actually at risk from a reduction.

## ONE producer finalize, TWO guarantees — and this is the second reading of it

The producer finalizes **once** (its §6, the returned per-send result), and that single finalize is read by
**two consumers under two different descriptions**:

| caller | reads the same finalize as | for |
|---|---|---|
| [sync_edge_adapter_to_dispatch_invocation_skill](../sync_edge_adapter_to_dispatch_invocation_skill/SKILL.md) (E3) | a **STATE OPERAND** | the dispatch's §6 `queued → sent` / `failed → retried`, and its §7 audit |
| **this caller (E4)** | **EVIDENCE** | the trail's seventh question, *what was delivered* |

**Co-finalized is NOT merged.** Collapsing this caller into E3's would drop the only evidential object the
inherited ceiling leaves available.

## Procedure (sync: finalize_then_read_before_proceed; coverage-only, invokes neither member)

1. **Do NOT invoke the producer.** `OUTBOUND_CHANNEL_ADAPTER` is invoked by the E2 caller, once per target
   channel. This caller re-reads the **same finalized output**, for a different consumer and under a
   different description. **No caller restarts a producer another caller invoked.**
2. **Confirm the producer's per-send result is FINALIZED, then READ it.** The exact payload:
   - **(a) the per-send result read as EVIDENCE, not as state** — *delivered/failed* **plus the provider
     message id**, per send, *"the external system's own name for what it accepted"*;
   - **(b) the fact of the send having been ATTEMPTED at all**, per channel.
3. **Read it DIRECTLY from the producer's finalized output.** Do not accept it relayed. The dispatch could
   only offer a state, and a state is not this payload.
4. **STOP. Do NOT invoke the consumer.** The trail is invoked **exactly once**, by the E6 caller. Do not
   partially start it, do not hand this payload to another caller to carry as its own, and **do not open a
   ledger** — there is nothing to reconverge, because the producers are a chain.
5. **Hand the read payload to the trail's single invocation as a precondition of it.** When the consumer
   runs, this payload must be in hand, already finalized, answering the adapter's half of *what was
   delivered* in its §3 seven-question resolution. **Each of the seven questions must resolve to a real
   upstream artifact of the run**, and four of the seven resolve at the composite's boundary and get no
   caller at all.
6. **Do NOT claim a whole-span ordering between this producer and the E6 producer.** The adapter's span lies
   **inside** the dispatch's; **enclosure is nesting, not concurrency**, and no caller in this composite may
   be phrased as *"position k finishes before position k+1 starts."*
7. **Carry nothing about destinations that were never attempted.** When a channel's token is absent, **no
   invocation of this producer happened**, so **this caller carries nothing at all for that destination**.
   *An adapter is structurally incapable of reporting a call that never occurred.* That gap travels on E6,
   and it is the trail's `boundary` / `missing` vocabulary that names it. **This caller must not manufacture
   a substitute record.**
8. **Do NOT draw any edge out of the consumer.** Its `precedes` and `sequenceNext` are **terminus VALUES, not
   missing parts**, and its one outbound relation (F5, to `MEETING_REPORT_PIPELINE_ORCHESTRATION`) **leaves
   the composite**. *"Do not fabricate a forward successor to fill the terminus."* R4/R5/R6 refused all three
   reverse pairs; **no caller exists for any of them.**
9. **The ceiling is carried, not repaired.** No member here can learn that a delivery failed after the fact.
   **This caller cannot raise that ceiling and does not.**

## Guarantee

`finalize_then_read_before_proceed` — **producer finalize WHOLE-SPAN, consumer read at SPAN ENTRY (§3),
COVERAGE-ONLY at a join-SHAPED fan-in, unbarriered.** The adapter finalizes the send result as evidence; this
caller reads it finalized, directly; only then may the trail answer *what was delivered* from the adapter's
side. **Discharging this read does NOT entitle this caller to invoke the consumer** — the trail is invoked by
the E6 caller, whose finalize is provably last by the END order.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> approve_and_deliver_report_invocation.md
- reads -> approve_and_deliver_report_edge.md (payload E4), approve_and_deliver_report_sync.md (guarantee G4, one finalize two guarantees), approve_and_deliver_report_mode.md (trail join-SHAPED only; 1 delay + 2 coverage), approve_and_deliver_report_sequence.md (the trail's 3 of 3 producer pairs comparable)
- noAsyncFileExists -> true — no lane, fan-out point or barrier exists anywhere in this composite
- edge -> E4 OUTBOUND_CHANNEL_ADAPTER -> ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL (sync, B32 sealed backbone; redundant only under the as-drawn reading and jointly non-removable with E6 even there; IRREDUNDANT under the accepted reading)
- transitivelyRedundant -> reading-dependent — true under the as-drawn reading (via E3 then E6), FALSE under the accepted invocation-grain reading; removable under neither
- producerSkill -> [OUTBOUND_CHANNEL_ADAPTER](../../../OUTBOUND_CHANNEL_ADAPTER/SKILL.md)
- consumerSkill -> [ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL](../../../ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL/SKILL.md)
- producerInvokedHere -> false (invoked once per target channel by the dispatch -> adapter caller)
- producerInvokedBy -> [sync_edge_dispatch_to_adapter_invocation_skill](../sync_edge_dispatch_to_adapter_invocation_skill/SKILL.md)
- consumerInvokedHere -> false — this caller discharges its read and STOPS
- consumerInvokedBy -> [sync_edge_dispatch_to_trail_invocation_skill](../sync_edge_dispatch_to_trail_invocation_skill/SKILL.md) (E6, the composite's LAST finalize by the END order)
- producerFinalizeGrain -> whole-span, per send
- consumerReadGrain -> span entry, the trail's §3
- fanInRole -> COVERAGE-ONLY (the provider message id, which no other edge can carry); `1 delay (E6) + 2 coverage (E5, E4) = 3`
- feedsJoin -> none — the consumer is join-SHAPED, NOT join-BEHAVED; its producers are a chain; `0 barriered + 6 unbarriered = 6`
- siblingReaderOfTheSameFinalize -> [sync_edge_adapter_to_dispatch_invocation_skill](../sync_edge_adapter_to_dispatch_invocation_skill/SKILL.md) (E3 — state operand, not evidence)
- claimsAboutOtherSpans -> none
- atomicSkillsUnchanged -> true
