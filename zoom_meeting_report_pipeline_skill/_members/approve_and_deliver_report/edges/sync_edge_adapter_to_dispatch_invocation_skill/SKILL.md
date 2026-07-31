---
name: sync_edge_adapter_to_dispatch_invocation_skill
description: "Edge invocation caller for the sync edge E3 OUTBOUND_CHANNEL_ADAPTER -> MEETING_OUTPUT_DELIVERY_DISPATCH (F4, DRAWN) — the RETURNING half of ONE fused invocation and the composite's ONLY MID-SPAN CONSUMER READ. It reads the adapter's FINALIZED per-send result (delivered/failed + provider message id) as the operand of a STATE transition, into a dispatch span that is still open, and invokes NEITHER member: both are already running. Its ordering force was neutralized; its payload obligation was not — without it the dispatch's steps 6-7 are unperformable. A wait-for-all at this consumer would DEADLOCK. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_adapter_to_dispatch_invocation_skill

Caller skill owning the sync calling behaviour of edge **E3** — the **F4 feedback relation, DRAWN**, and the
**RETURNING half of ONE fused invocation**. It does not modify the atomic skills; it sequences them and
preserves `finalize_then_read_before_proceed`.

**This caller invokes NEITHER member.** The producer was invoked by
[sync_edge_dispatch_to_adapter_invocation_skill](../sync_edge_dispatch_to_adapter_invocation_skill/SKILL.md)
(E2), once per target channel; the consumer was invoked by
[sync_edge_gate_to_dispatch_invocation_skill](../sync_edge_gate_to_dispatch_invocation_skill/SKILL.md) (E1)
and **its span is still open**. This caller owns a **read that lands inside a running member**, and that is
the whole of its job.

## why this caller exists at all — a classification is not an absence

Both members classify F4 as **not** a backbone relation: *"do not read an inbound feedback edge as a second
incoming edge"*, *"an edge that departs toward a predecessor is not a forward backbone relation."* **Every
one of those sentences is a claim about the sealed BACKBONE classification. None of them is a claim that no
data flows.**

The consumer's own **Bind table** lists *"the returned send-result | a per-destination outcome fed back |
**OUTBOUND_CHANNEL_ADAPTER (30) via F4 (feedback)**"* as a bound **INPUT** with the producer named as
**owner** — which is exactly the edge test, answered by the consumer itself.

**Its ORDERING FORCE was neutralized. Its PAYLOAD OBLIGATION was not touched.** Without this payload the
consumer's **§6** (*drive each destination through `queued → sent`, or `failed → retried`*) and **§7**
(*record a delivery audit … report results*) are **unperformable** — *"there is nothing to move the state
with and nothing to audit."* The consumer's own failure test names the absence: *"a destination's outcome was
lost so no audit exists."*

**Dropping this caller because "E3 is only E2's return" is the first of the four named merges that FAIL.
Five callers is a failure, not a simplification.**

## the MID-SPAN consumer read — the composite's only one

**What is read here lands BETWEEN the consumer's own steps.** Its §5 delegated; its §6–7 consume. The
consumer is **entered ONCE and exits ONCE**, and this read happens **inside that single still-open span**.

Of the six edges, exactly **one** has a mid-span consumer read and it is this one. Together with E2's
mid-span producer finalize they are the **two halves of the one fused invocation, and the only two**.

**This caller therefore makes NO claim of the form "the consumer has been re-entered", and none of the form
"the producer's position finished before the consumer's position started."** The second phrasing is false in
this composite: **the consumer's span ENCLOSES the producer's**. Enclosure is **nesting, not concurrency** —
at most two members are live at once and they are never parallel.

## how this caller and the OUTGOING half avoid contradicting each other

| | **the E2 caller (outgoing)** | **this caller (E3, returning)** |
|---|---|---|
| what is finalized | the **per-destination dispatched unit** + channel/target id | the **per-send result** — *delivered/failed + provider message id*, one per send |
| who finalizes it | `MEETING_OUTPUT_DELIVERY_DISPATCH` at its §4–5 | `OUTBOUND_CHANNEL_ADAPTER` at its own §6 |
| who reads it | `OUTBOUND_CHANNEL_ADAPTER` at its entry, per channel | `MEETING_OUTPUT_DELIVERY_DISPATCH` at its **§6–7** |
| finalize grain | **MID-SPAN** | whole-span (the adapter's) |
| read grain | span entry | **MID-SPAN, into a still-open span** |
| what it claims about the other's span | **nothing** | **nothing** |

**Two different payloads, finalized at two different moments by two different members, inside one
invocation.** Because **neither guarantee is a statement about the other's span**, neither can refute the
other. That symmetry is the entire reason both halves can be written as separate callers without
contradiction.

## a wait-for-all at this consumer would DEADLOCK — stated here so it is never "fixed" into a barrier

`MEETING_OUTPUT_DELIVERY_DISPATCH` has **dependency in-degree 2** (E1 forward, E3 here). It is **JOIN-SHAPED
and NOT JOIN-BEHAVED**, on two independent grounds:

1. **Its producer pair is comparable** — `GATE` reaches `ADAPTER` by E1 then E2 — and **there is no antichain
   of size 2 anywhere in this graph**, so the *different groups* clause fails unconditionally, in every
   decomposition.
2. **THE PAYLOAD OF THIS VERY EDGE DOES NOT EXIST UNTIL THE CONSUMER HAS ITSELF RUN TO ITS §5.** A
   wait-for-all at the consumer's entry over `{E1, E3}` would block the production of the thing it waits for.
   **It is not a vacuous barrier; it is a deadlock.**

**No ledger is opened here, no slot is defined, and no barrier is created — not at this node and not
anywhere.** `0 barriered + 6 unbarriered = 6`. **The two inbound edges are of different KINDS**: E1 is a
**precondition** read at span entry; this one is a **RETURN** read mid-span. A reader who converts this node
into a barrier has contradicted the mode file and has stopped the composite.

## Procedure (sync: finalize_then_read_before_proceed; MID-SPAN read, invokes neither member)

1. **Do NOT invoke the producer.** `OUTBOUND_CHANNEL_ADAPTER` is invoked by the E2 caller, once per target
   channel, and this caller reads what those invocations returned.
2. **Do NOT invoke the consumer.** `MEETING_OUTPUT_DELIVERY_DISPATCH` was invoked once by the E1 caller and
   **is still running**. A second entry would be a **loop at member grain** — the one shape this vault's
   composite vocabulary forbids outright, and the reason the as-drawn reading is uninstantiable as a mode.
3. **For each send: confirm the producer's per-send result is FINALIZED, then READ it.** The exact payload:
   **the concrete per-send result — *delivered/failed + provider message id* — one per send, per
   destination.** The producer states its own boundary: *"The dispatcher records the outcome from this
   result; **this node does not own the outcome**."*
4. **Deliver it to the consumer's §6–7, inside the consumer's still-open span**, as **the operand of a STATE
   transition** — what moves each destination through `queued → sent`, or `failed → retried` under the
   consumer's own idempotent send key, and what its §7 audits.
5. **Read nothing in flight, and per send.** *"No single shared result stands in for all of them"* — one
   destination's result may not be substituted for another's, and no aggregate stands in for the set.
6. **Do NOT let the consumer move a destination's state or write its audit before this read is
   discharged.** That is the third part of the guarantee and it is the load-bearing part here.
7. **Do NOT also carry this payload to the audit trail.** The **same** finalized result is read a second
   time, **under a different description**, by
   [sync_edge_adapter_to_trail_invocation_skill](../sync_edge_adapter_to_trail_invocation_skill/SKILL.md)
   (E4): **this caller reads a STATE OPERAND; that caller reads EVIDENCE — the provider's own identifier for
   its own acceptance.** **One producer finalize, two guarantees. Co-finalized is NOT merged.** Merging E4
   into this caller is the second of the four named failing merges: the consumer's vocabulary is
   `queued`/`sent`/`failed` — **a state** — and a provider message id **is not a state**; there is no name
   for it in that vocabulary at all.
8. **Do NOT read this edge as a second `follows` of the consumer, and do NOT draw the reverse pair.**
   `ADAPTER → GATE` was refused (R3): the producer *"does not decide whether an artifact is approved"* and
   its result has exactly two consumers named in its own text — **the dispatcher (here) and the continuity
   record (E4)**.
9. **The bound on what this payload can mean is carried, not repaired.** What a send call can know is the
   provider's acceptance and its identifier. **No member here can learn that a delivery failed after the
   fact** — a DSN arrives later, to a mailbox held by a non-member on a different clock. **This caller cannot
   raise that ceiling and does not.**

## Guarantee

`finalize_then_read_before_proceed` — **producer finalize WHOLE-SPAN (the adapter's), consumer read MID-SPAN
into a still-open dispatch span, per send, unbarriered.** The adapter finalizes the per-send result; this
caller reads it finalized; only then does the dispatch move that destination's state or write its audit.
**The ordering force of this edge is neutralized and its payload obligation is intact** — and this caller
asserts nothing whatever about the outgoing half's span.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> approve_and_deliver_report_invocation.md
- reads -> approve_and_deliver_report_edge.md (payload E3, drawn on the consumer's own Bind table), approve_and_deliver_report_sync.md (guarantee G3, mid-span read), approve_and_deliver_report_mode.md (fused caller; barrier at this consumer would deadlock), approve_and_deliver_report_sequence.md (E3's ordering force neutralized, payload obligation untouched)
- noAsyncFileExists -> true — no lane, fan-out point or barrier exists anywhere in this composite
- edge -> E3 OUTBOUND_CHANNEL_ADAPTER -> MEETING_OUTPUT_DELIVERY_DISPATCH (sync, F4 feedback DRAWN, RETURNING half of the fused invocation; irredundant under the as-drawn reading, carries no ordering force under the accepted one)
- transitivelyRedundant -> false
- producerSkill -> [OUTBOUND_CHANNEL_ADAPTER](../../../OUTBOUND_CHANNEL_ADAPTER/SKILL.md)
- consumerSkill -> [MEETING_OUTPUT_DELIVERY_DISPATCH](../../../MEETING_OUTPUT_DELIVERY_DISPATCH/SKILL.md)
- producerInvokedHere -> false (invoked once per target channel by the dispatch -> adapter caller)
- producerInvokedBy -> [sync_edge_dispatch_to_adapter_invocation_skill](../sync_edge_dispatch_to_adapter_invocation_skill/SKILL.md)
- consumerInvokedHere -> false (already running; this read lands inside its still-open span — a second entry would be a loop at member grain)
- consumerInvokedBy -> [sync_edge_gate_to_dispatch_invocation_skill](../sync_edge_gate_to_dispatch_invocation_skill/SKILL.md)
- producerFinalizeGrain -> whole-span (the adapter's), per send
- consumerReadGrain -> **MID-SPAN**, the dispatch's §6–7 — the composite's only mid-span consumer read
- outgoingHalfOfThisInvocation -> [sync_edge_dispatch_to_adapter_invocation_skill](../sync_edge_dispatch_to_adapter_invocation_skill/SKILL.md) (E2 — a separate caller, a separate payload, and it claims nothing about this caller's span)
- secondReaderOfThisProducersFinalize -> [sync_edge_adapter_to_trail_invocation_skill](../sync_edge_adapter_to_trail_invocation_skill/SKILL.md) (E4 — evidence, not state; co-finalized is not merged)
- feedsJoin -> none — the consumer is join-SHAPED only, and a wait-for-all here would DEADLOCK; `0 barriered + 6 unbarriered = 6`
- claimsAboutOtherSpans -> none
- atomicSkillsUnchanged -> true
