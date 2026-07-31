---
name: sync_edge_dispatch_to_adapter_invocation_skill
description: "Edge invocation caller for the sync edge E2 MEETING_OUTPUT_DELIVERY_DISPATCH -> OUTBOUND_CHANNEL_ADAPTER (B31, sealed backbone) — the OUTGOING half of ONE fused invocation and the composite's ONLY MID-SPAN PRODUCER FINALIZE. It reads the per-destination dispatched unit FINALIZED at the dispatch's own steps 4-5, inside a span another caller opened and which stays open, and invokes OUTBOUND_CHANNEL_ADAPTER once per target channel. It claims nothing about the dispatch's whole invocation and nothing about the returning half's span. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_dispatch_to_adapter_invocation_skill

Caller skill owning the sync calling behaviour of edge **E2**, the sealed backbone relation **B31** and the
**OUTGOING half of ONE fused invocation**. It does not modify the atomic skills; it sequences them and
preserves `finalize_then_read_before_proceed`.

**This caller invokes the consumer only.** The producer is already running: it was invoked once by
[sync_edge_gate_to_dispatch_invocation_skill](../sync_edge_gate_to_dispatch_invocation_skill/SKILL.md) (E1),
and **its span is still open** while this caller acts.

## the MID-SPAN producer finalize — the composite's only one

**What is finalized here is the PER-DESTINATION DISPATCHED UNIT, not the producer's whole invocation.**
The producer finalizes this payload at its own **§4–5** — *"create one unit of work per destination"*,
*"invoke the adapter (30) to shape and authenticate per channel"* — and then **keeps going**: its §6 drives
each destination's state and its §7 writes the delivery audit.

**Finalize-then-read is PER-PAYLOAD, not PER-SPAN, and this caller is the reason the distinction exists.**
Of the six edges in this composite, exactly **one** has a mid-span producer finalize and it is this one.

**This caller therefore makes NO claim of the form "the producer has finished."** It claims only that **the
one per-destination unit the consumer is about to read is settled and will not change under the consumer.**
Anything stronger would be false, would contradict E3, and would make the producer's own §6–7 unperformable.

## how this caller and the RETURNING half avoid contradicting each other

[sync_edge_adapter_to_dispatch_invocation_skill](../sync_edge_adapter_to_dispatch_invocation_skill/SKILL.md)
(E3) is the **returning half of this same single invocation**. The two callers are compatible because **each
speaks only about its own payload and neither says anything about the other's span**:

| | **this caller (E2, outgoing)** | **the E3 caller (returning)** |
|---|---|---|
| what is finalized | the **per-destination dispatched unit** + channel/target id | the **per-send result** — *delivered/failed + provider message id* |
| who finalizes it | `MEETING_OUTPUT_DELIVERY_DISPATCH`, at its **§4–5** | `OUTBOUND_CHANNEL_ADAPTER`, at its own §6 |
| who reads it | `OUTBOUND_CHANNEL_ADAPTER`, at its entry, **once per target channel** | `MEETING_OUTPUT_DELIVERY_DISPATCH`, at its **§6–7** |
| finalize grain | **MID-SPAN** — the dispatch's span stays open | whole-span (the adapter's) |
| read grain | span entry (the adapter's) | **MID-SPAN, into a still-open dispatch span** |
| what it claims about the other's span | **nothing** | **nothing** |

**Two different payloads, two different moments, two different finalizing members, one invocation.** The
dispatch is **entered ONCE and exits ONCE**; what is refused is not *two edge-endpoint moments* but *two
entries*. Because neither guarantee is a statement about the other's span, **neither can refute the other.**

## the phrasing that is FORBIDDEN in this caller, and why

**"Position 2 finishes before position 3 starts" is FALSE and appears nowhere in this file.** It contradicts
E3 and would make the producer's §6 state transitions and §7 delivery audit unperformable — *"there is
nothing to move the state with and nothing to audit."*

The consumer's span lies **INSIDE** the producer's. **Enclosure is nesting, not concurrency**: at most two
members are live at once and they are **nested, never parallel**. Nothing in this composite runs in parallel;
the largest antichain is **1**, `asyncRequired` is **FALSE**, and no lane, fan-out or barrier vocabulary
applies to any caller here.

## N invocations of ONE member — not N edges, N positions or N guarantees

The consumer is *"invoked by `MEETING_OUTPUT_DELIVERY_DISPATCH` **once per target channel**."* The producer's
own fan-out rule governs: *"a single artifact may fan out to multiple destinations, **each with independent
status**"*; *"**no single shared result stands in for all of them**."*

**This is intra-member iteration inside the producer's own span — `a composite is not a loop`.** It is **not**
a parallel group, **not** a member-grain fan-out point, and it **never becomes a second position**. This one
caller carries **one guarantee that holds per destination**, across however many invocations there are.

## Procedure (sync: finalize_then_read_before_proceed; MID-SPAN finalize, per destination, no barrier)

1. **Do NOT invoke the producer.** `MEETING_OUTPUT_DELIVERY_DISPATCH` is invoked **exactly once**, by the E1
   caller, and it is **already running** when this caller acts. A second entry would be a loop at member
   grain.
2. **For each target destination the producer selected: confirm the per-destination unit is FINALIZED, then
   READ it.** The exact payload:
   - **(a) the dispatched, approved artifact for ONE channel, handed WHOLE** — so the consumer's split/attach
     decision is made over the **entire** document, **including the two candour sections at its back**
     (`unsupported_claims`, `open_questions`);
   - **(b) the destination reference** — *"channel + target id"* — the only thing that tells the consumer
     **which** channel's message model it is shaping to;
   - **(c) the invocation itself as ONE unit of work per destination**, with independent status.
3. **Claim nothing about the producer's span.** The read is of a settled per-destination unit; the producer's
   §6 and §7 have **not** run and must not be assumed to have run.
4. **Invoke [OUTBOUND_CHANNEL_ADAPTER](../../../OUTBOUND_CHANNEL_ADAPTER/SKILL.md), UNCHANGED, once per
   target channel**, passing that destination's payload. **Directly — no ledger is consulted, no slot is
   filled, and nothing is waited for.** The consumer has **in-degree 1**: it is **not even join-shaped**, so
   there is no second producer whose finalization could be waited for.
5. **Do NOT fold the credential into this payload.** Both members resolve it **independently**, from
   `INTEGRATION_SECRET_MANAGEMENT`, at their own send time and call time, **holding nothing**. It is a
   **shared boundary input reaching two members separately**, not an edge and not one edge relayed. Folding
   it in would convert configuration flow into a member-to-member dependency, which this composite's
   constraint forbids.
6. **Do NOT fold the channel's published limits into this payload either.** The message model and its size
   figures come **with the channel**, from the channel provider, not from the producer. This edge carries the
   channel **identity** and the target id and **nothing about size**. The consumer's own arithmetic —
   **split or attach, NEVER truncate** — is performed against limits it obtains itself.
7. **Do NOT carry the retry policy or any authority to decide whether or what to send.** The consumer's own
   fence: *"Select no destination, set no retry policy, make no approval decision, and retain no
   credential."* **This caller delegates an ACT, not a JUDGMENT.**
8. **Do NOT close the producer's span, and do NOT treat the consumer's return as this caller's business.**
   The return is E3's, owned by
   [sync_edge_adapter_to_dispatch_invocation_skill](../sync_edge_adapter_to_dispatch_invocation_skill/SKILL.md).
   The same finalized send result is **also** read, as **evidence rather than as state**, by
   [sync_edge_adapter_to_trail_invocation_skill](../sync_edge_adapter_to_trail_invocation_skill/SKILL.md)
   (E4). **One adapter finalize, two guarantees; co-finalized is not merged.**
9. **Destinations that are never attempted produce nothing here.** When a channel's token is absent, **no
   invocation of the consumer happens for that destination**, so this caller carries nothing for it and E4
   carries nothing for it. Only the producer knows it was selected and never reached `sent`, and that fact
   travels on E6. **This caller must not invent a substitute record for an invocation that did not occur.**

## Guarantee

`finalize_then_read_before_proceed` — **producer finalize MID-SPAN (the dispatch's §4–5), consumer read at
span entry, ONE guarantee holding PER DESTINATION across N invocations, unbarriered.** The producer finalizes
the per-destination dispatched unit and the destination reference; this caller reads that unit finalized; only
then does the consumer shape, authenticate and send. **The subject of *finalizes* is the payload, never the
producing member's whole invocation** — and this caller asserts nothing whatever about the returning half's
span.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> approve_and_deliver_report_invocation.md
- reads -> approve_and_deliver_report_edge.md (payload E2), approve_and_deliver_report_sync.md (guarantee G2, mid-span finalize), approve_and_deliver_report_mode.md (the fused caller; per-payload not per-span), approve_and_deliver_report_sequence.md (positions 2 and 3 forced by E2)
- noAsyncFileExists -> true — the per-destination fan-out is intra-member iteration, not a parallel group; no lane, fan-out point or barrier exists
- edge -> E2 MEETING_OUTPUT_DELIVERY_DISPATCH -> OUTBOUND_CHANNEL_ADAPTER (sync, B31 sealed backbone, adjacent, in the transitive reduction under both readings; OUTGOING half of the fused invocation)
- transitivelyRedundant -> false
- producerSkill -> [MEETING_OUTPUT_DELIVERY_DISPATCH](../../../MEETING_OUTPUT_DELIVERY_DISPATCH/SKILL.md)
- consumerSkill -> [OUTBOUND_CHANNEL_ADAPTER](../../../OUTBOUND_CHANNEL_ADAPTER/SKILL.md)
- producerInvokedHere -> false (invoked once, by the gate -> dispatch caller; its span is still open here)
- producerInvokedBy -> [sync_edge_gate_to_dispatch_invocation_skill](../sync_edge_gate_to_dispatch_invocation_skill/SKILL.md)
- consumerInvokedHere -> true — once per target channel, inside the producer's still-open span
- producerFinalizeGrain -> **MID-SPAN**, the dispatch's §4–5 — the composite's only mid-span producer finalize
- consumerReadGrain -> span entry, once per target channel
- returningHalfOfThisInvocation -> [sync_edge_adapter_to_dispatch_invocation_skill](../sync_edge_adapter_to_dispatch_invocation_skill/SKILL.md) (E3 — a separate caller, a separate payload, and it claims nothing about this caller's span)
- secondReaderOfThisConsumersFinalize -> [sync_edge_adapter_to_trail_invocation_skill](../sync_edge_adapter_to_trail_invocation_skill/SKILL.md) (E4, evidence rather than state)
- feedsJoin -> none — there is no barrier in this composite; `0 barriered + 6 unbarriered = 6`
- claimsAboutOtherSpans -> none
- atomicSkillsUnchanged -> true
