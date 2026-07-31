---
name: sync_edge_gate_to_dispatch_invocation_skill
description: "Edge invocation caller for the sync edge E1 HUMAN_REVIEW_APPROVAL_GATE -> MEETING_OUTPUT_DELIVERY_DISPATCH (B30, sealed backbone). It invokes HUMAN_REVIEW_APPROVAL_GATE once as the composite's in-degree-0 opener, reads its FINALIZED approved artifact envelope carried WHOLE, the auditable approval record written BEFORE the outcome was routed, and the approve/edit routing, then invokes MEETING_OUTPUT_DELIVERY_DISPATCH DIRECTLY — no ledger, no slot, no wait — because the consumer is join-SHAPED only and a wait-for-all at its entry would DEADLOCK. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_gate_to_dispatch_invocation_skill

Caller skill owning the sync calling behaviour of edge **E1**, the composite's entry handoff and the sealed
backbone relation **B30**. It does not modify the atomic skills; it sequences them and preserves
`finalize_then_read_before_proceed`.

**Both members of this edge are invoked by this caller** — the producer as the composite's only in-degree-0
member, the consumer directly on the strength of the read. It is the composite's first caller.

## the consumer is JOIN-SHAPED and NOT JOIN-BEHAVED, and a barrier here would DEADLOCK

`MEETING_OUTPUT_DELIVERY_DISPATCH` has **dependency in-degree 2** — this edge (E1, forward) and E3 (the
adapter's return, feedback). **Three in-degree counts are true of it at once and none is deleted: dependency
2, ordering 1, backbone 1.**

**No ledger is opened here, no slot is defined, and no wait-for-all is created.** Two independent grounds,
both binding:

1. **The producer pair is comparable.** Its two producers are `HUMAN_REVIEW_APPROVAL_GATE` and
   `OUTBOUND_CHANNEL_ADAPTER`, and `GATE` reaches `ADAPTER` (E1 then E2). Producers fall into different
   groups **if and only if** at least two of them are mutually incomparable; there is **no antichain of size
   2 anywhere in this composite's graph**, so the clause fails here unconditionally and in every
   decomposition.
2. **A wait-for-all at this node's entry would DEADLOCK — and this is the stronger ground.** E3's payload
   **does not exist** until the dispatch has itself run to its own §5 and invoked the adapter. A barrier over
   `{E1, E3}` at the consumer's entry would be waiting for a payload whose production it is itself blocking.
   **The node is join-SHAPED at dependency grain; it is not join-BEHAVED at any grain.**

**The two inbound edges are of DIFFERENT KINDS and must not be read as a two-source join.** E1 is a
**PRECONDITION**, read at the consumer's **§3, at span entry**. E3 is a **RETURN**, read at its **§6–7,
mid-span, into a span this caller has already opened**. A reader who converts this node into a barrier has
contradicted the mode file and has stopped the composite.

**Accounting, stated so no barrier is ever invented: `0 barriered + 6 unbarriered = 6`.** There is **no
barrier anywhere in this composite** — not here, and not at
`ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL`, whose three producers are a chain.

## the payload is TWO objects, and the second one is the load-bearing subtlety

The consumer **does not inherit** the gate's verdict. It **performs the gate check itself**, at its §3. So
the approval record must be **readable at dispatch time**, not merely **true earlier**. An edge that carried
only the artifact would satisfy the sentence and defeat the clause: the dispatch would have nothing to check
against and would fall back on **absence of rejection** — the default-open inversion the gate exists to
prevent.

**Two gates on one delivery, and this caller carries the operand of the second one.**

## the approval record is read TWICE, by two callers, and this caller does not carry the other read

The same finalized approval record is read again — for a **different payload, at a different moment, by a
different consumer** — by
[sync_edge_gate_to_trail_invocation_skill](../sync_edge_gate_to_trail_invocation_skill/SKILL.md) (E5), which
reads it as *who reviewed* and *what was released*.

**One invocation of the producer, two reads.** That caller does not restart the producer, and **this caller
does not carry E5's payload on its behalf**: the consumer of E1 refuses to transport it by name — it *"makes
no approval decision"* and its report-back target is a non-member. The record must therefore be **durable and
independently readable — written, read back after write, and surviving the context that wrote it** — or the
producer's own *record-before-route* guarantee is not enforceable. **It is a persisted object, not a message
copy.**

## Procedure (sync: finalize_then_read_before_proceed; span-entry read, no barrier)

1. **Invoke [HUMAN_REVIEW_APPROVAL_GATE](../../../HUMAN_REVIEW_APPROVAL_GATE/SKILL.md) exactly once,
   UNCHANGED**, as the composite's in-degree-0 opener. Pass no sync parameter. Its inputs arrive from the
   composite's boundary — the formatted draft artifact carrying its evidence links, its `unsupported_claims`
   and its `open_questions`; the identified reviewer and their one decision; the human-review posture — and
   **none of those is an edge, so none of them gets a caller.**
2. **Confirm its output is FINALIZED, then READ it.** The exact payload:
   - **(a) the approved (possibly edited) artifact envelope, carried WHOLE** — evidence links,
     `unsupported_claims` and `open_questions` intact, because the producer *"renders no content"* and hands
     on exactly what it was given plus the reviewer's recorded edits;
   - **(b) the auditable approval record** — *"reviewer identity, timestamp, decision, and any edits"* —
     written **BEFORE the outcome was routed**;
   - **(c) the routing decision itself**, restricted to the one forward sense: **approve / edit**.
3. **Read nothing in flight.** The record must be a **settled, persisted, independently readable** object at
   the moment the consumer checks it, not a value still being written.
4. **Invoke [MEETING_OUTPUT_DELIVERY_DISPATCH](../../../MEETING_OUTPUT_DELIVERY_DISPATCH/SKILL.md) exactly
   once, UNCHANGED**, passing all three payload parts. **Directly — no ledger is consulted, no slot is
   filled, and nothing is waited for.** The consumer then performs its **own** §3 gate-check against payload
   (b) before it selects any destination.
5. **Do NOT let the consumer proceed to destination selection on payload (a) alone.** A dispatch that
   selected destinations before reading a finalized approval record would have nothing to check against.
   *"There is no path from an unapproved artifact to any destination."*
6. **Do NOT close the consumer's span.** This caller **opens** it. The span stays open across the adapter's
   per-destination invocations and closes only after the consumer's own §7. Two further callers act inside
   the span this caller opened —
   [sync_edge_dispatch_to_adapter_invocation_skill](../sync_edge_dispatch_to_adapter_invocation_skill/SKILL.md)
   (E2, a **mid-span producer finalize**) and
   [sync_edge_adapter_to_dispatch_invocation_skill](../sync_edge_adapter_to_dispatch_invocation_skill/SKILL.md)
   (E3, a **mid-span consumer read into that still-open span**).
7. **The `reject` outcome does not cross this edge and no caller is written for it.** It is F3, targeting a
   non-member, and it **exits the composite**. The producer's own guard is carried verbatim: *"the decision's
   outcome count (3) is not the forward fan-out (1) — a count is not a sense."* **This caller must not be
   read as one of several forward routing destinations; it is the only one.**
8. **Do NOT draw a caller for the gate-to-adapter pair.** It was refused (R1) from both sides: the producer's
   ONE forward edge is this one, and the adapter consumes not *an approved artifact* but **a dispatched one —
   per channel, with a target id** — a unit of work that does not exist until the consumer of this edge
   creates it.

## Guarantee

`finalize_then_read_before_proceed` — **producer finalize WHOLE-SPAN, consumer read at SPAN ENTRY (§3),
unbarriered.** The gate finalizes the whole envelope, the approval record and the approve/edit routing; this
caller reads all three finalized; only then does the dispatch proceed to select any destination. Because the
consumer's second inbound edge is a **return** produced inside the span this caller opens, **discharging this
read entitles this caller to invoke the consumer** — and a barrier that waited for that return instead would
prevent it from ever being produced.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> approve_and_deliver_report_invocation.md
- reads -> approve_and_deliver_report_edge.md (payload E1), approve_and_deliver_report_sync.md (guarantee G1), approve_and_deliver_report_mode.md (join verdict at the consumer; barrier would deadlock), approve_and_deliver_report_sequence.md (position 1 forced by unique in-degree 0)
- noAsyncFileExists -> true — `asyncRequired` is FALSE; no lane, fan-out or barrier vocabulary applies to this caller
- edge -> E1 HUMAN_REVIEW_APPROVAL_GATE -> MEETING_OUTPUT_DELIVERY_DISPATCH (sync, B30 sealed backbone, adjacent, in the transitive reduction under both readings)
- transitivelyRedundant -> false
- producerSkill -> [HUMAN_REVIEW_APPROVAL_GATE](../../../HUMAN_REVIEW_APPROVAL_GATE/SKILL.md)
- consumerSkill -> [MEETING_OUTPUT_DELIVERY_DISPATCH](../../../MEETING_OUTPUT_DELIVERY_DISPATCH/SKILL.md)
- producerInvokedHere -> true (exactly once; the composite's only in-degree-0 member, position 1 forced)
- consumerInvokedHere -> true, directly and always (join-SHAPED only; a barrier at this consumer would deadlock)
- producerFinalizeGrain -> whole-span
- consumerReadGrain -> span entry, the consumer's §3
- feedsJoin -> none — there is no barrier in this composite; `0 barriered + 6 unbarriered = 6`
- secondReaderOfThisProducer -> [sync_edge_gate_to_trail_invocation_skill](../sync_edge_gate_to_trail_invocation_skill/SKILL.md) (E5, different payload, no re-invocation)
- callersActingInsideTheSpanThisCallerOpens -> [sync_edge_dispatch_to_adapter_invocation_skill](../sync_edge_dispatch_to_adapter_invocation_skill/SKILL.md) (E2), [sync_edge_adapter_to_dispatch_invocation_skill](../sync_edge_adapter_to_dispatch_invocation_skill/SKILL.md) (E3)
- atomicSkillsUnchanged -> true
