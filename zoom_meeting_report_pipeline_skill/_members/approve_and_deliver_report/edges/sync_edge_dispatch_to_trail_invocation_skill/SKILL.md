---
name: sync_edge_dispatch_to_trail_invocation_skill
description: "Edge invocation caller for the sync edge E6 MEETING_OUTPUT_DELIVERY_DISPATCH -> ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL — derived, skips ONE member, and it carries the COMPOSITE'S LAST FINALIZE. It reads the dispatch's FINALIZED delivery audit, the selected destination SET with each destination's independent state, the DELIVERY-CONTROL half of the precondition, and THE DESTINATIONS NEVER ATTEMPTED — the one payload an adapter is structurally incapable of producing — and then invokes ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL exactly once, as the single invoking caller at the trail. Delay-bearing but NOT a barrier: the trail's three producers are a CHAIN. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_dispatch_to_trail_invocation_skill

Caller skill owning the sync calling behaviour of edge **E6** — **derived from the consumer's own text, and
it SKIPS ONE member**. It does not modify the atomic skills; it sequences them and preserves
`finalize_then_read_before_proceed`. **It is the composite's last caller.**

**This caller invokes the consumer only.** The producer was invoked by
[sync_edge_gate_to_dispatch_invocation_skill](../sync_edge_gate_to_dispatch_invocation_skill/SKILL.md) (E1)
and finalizes this payload at its own §7, after the adapter's per-destination invocations have all returned.

## THIS caller carries the composite's LAST FINALIZE — and the START order is the wrong instrument

Positions order invocation **STARTS**: `GATE < DISP < ADPT < TRAIL`. **They do not order invocation ENDS.**
Because the producer's span **ENCLOSES** the adapter's — the adapter is *"invoked … once per target channel"*
inside it, and the producer's §7 audit is written **FROM** what the adapter returned — the **END** order is:

> **`GATE` ends · then `ADAPTER` ends · then `DISPATCH` ends · then `TRAIL`.**

**Two different orders over the same four members, differing on exactly one pair.** So the last producer to
finalize before the trail is **this caller's producer, not the adapter** — the opposite of what the start
order suggests.

**Enclosure is NESTING, not concurrency.** At most two members are live at once and they are **never
parallel**; the largest antichain is **1**, `asyncRequired` is **FALSE**, and this composite contains no lane,
no fan-out point and no barrier.

**No caller in this composite — this one included — is phrased as *"position k finishes before position k+1
starts."*** That phrasing is false on the enclosed pair, contradicts E3, and would make the producer's own §6
state transitions and §7 delivery audit unperformable. **Every guarantee here names what is FINALIZED and
what is READ, never a span boundary.**

## who invokes the trail — THIS caller, designated statically, and why that is sound

> **Decision: THIS caller invokes `ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL`, exactly once.
> [sync_edge_gate_to_trail_invocation_skill](../sync_edge_gate_to_trail_invocation_skill/SKILL.md) (E5) and
> [sync_edge_adapter_to_trail_invocation_skill](../sync_edge_adapter_to_trail_invocation_skill/SKILL.md) (E4)
> each discharge their guarantee and STOP without invoking.**

**Reason.** The consumer's three producers are **mutually comparable — a CHAIN**, so the last finalize is
**determinable in advance**, and it is this caller's: waiting on it entails that the gate has finalized
(`GATE < DISP` by E1) **and** that every adapter invocation has returned (the producer's §6–7 consumed them),
hence that every E4 payload exists. Waiting on E4 entails nothing about E6.

**This is the static designation `meeting_open_and_invite` used at its own shared consumer — the caller that
runs last is the caller that invokes.** The **undetermined-arrival ledger** model of `compose_report_content`
is **NOT imported**: there, 5 of 6 producer pairs were incomparable and no invoker could be named ahead of
time. **Here nothing is undetermined, so nothing needs a ledger.**

## delay-bearing is NOT barriered — no ledger, no slot, no wait-for-all

`ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL` has **in-degree 3** and is **JOIN-SHAPED. It is NOT JOIN-BEHAVED.** All
**3 of 3** producer pairs are comparable, so the producer set is a chain coverable by one lane in **every**
decomposition; and **there is no antichain of size 2 anywhere in this graph**, so the *different groups*
clause fails unconditionally rather than merely for want of a second group.

**Its fan-in is three sequential reads of three separately persisted upstream artifacts — three points along
one line, not three arms arriving together.** A fan-in can span the whole height of an order and still be a
chain, **and a chain is not a barrier.**

**No ledger is opened here and none may be created.** `0 barriered + 6 unbarriered = 6` — the edge file's row
count. **`1 delay-bearing (E6) + 2 coverage-only (E5, E4) = 3`**, and **domination is not absorption**: E5
carries a reviewer identity, a timestamp, an edit list and witness independence that no intermediary can
transport, and E4 the provider message id this producer's vocabulary has no name for. **Three reads, three
payloads, three guarantees.**

## payload (d) is what makes this caller unmergeable — the destination NEVER ATTEMPTED

When a channel's token is absent, **no adapter call ever happens**, so **no per-send result exists**, so E4
carries **nothing at all** for that destination. **An adapter is structurally incapable of reporting a call
that never occurred.**

And this producer's own vocabulary cannot name it either: `queued` / `sent` / `failed` are **delivery
states**, and *a destination never attempted for want of a credential is a continuity rupture, not a delivery
state.* **The consumer is the only member with vocabulary for it** — *"missing, broken, ambiguous, duplicated,
orphaned, boundary, ownership, or terminal"*, where *"a break is **named**, never silently tolerated."*

**This caller is what turns the constraint *reported and not blocking* from a hope into an act.** Dropping it
on the ground that *"E2 then E4 covers it"* is one of the four named merges that FAIL the guard.

## standing, recorded honestly

**This is not a sealed backbone edge, and the producer does not state it from its own side** — the producer's
named report-back target is `MEETING_REPORT_JOB_STATE`, a non-member, and it never names the consumer.

**The edge is derived from the CONSUMER's own text**: its Bind table names *dispatch* and *adapter*
**separately** among the owners of the records it links; its §3 requires all seven questions to resolve; its
§4 needs two preconditions from two owners; and its §5 classifier needs an operand only this producer holds.
**A consumer that binds an input names its producer, and that is sufficient.**

## Procedure (sync: finalize_then_read_before_proceed; the LAST finalize, single invoking caller, no barrier)

1. **Do NOT invoke the producer.** `MEETING_OUTPUT_DELIVERY_DISPATCH` is invoked **exactly once**, by the E1
   caller. This caller reads what it finalizes at its **§7**, after its §6 has moved every destination's
   state from the returns E3 delivered.
2. **Confirm the producer's output is FINALIZED, then READ it.** The exact payload:
   - **(a) the delivery audit**, *"preserving access class and retention class"*;
   - **(b) the SELECTED DESTINATION SET and each destination's independent `queued`/`sent`/`failed` state** —
     the fan-out as a whole, **which no single send result describes**;
   - **(c) the DELIVERY-CONTROL half of the delivery precondition** — the producer's own gate-check, its
     idempotent send key, its per-destination state;
   - **(d) the destinations that were NEVER ATTEMPTED.**
3. **Confirm the two coverage reads have been discharged by their own callers** — E5's approval record,
   routing outcome and timestamped review half, read **directly from the gate**; E4's per-send results and
   provider message ids, read **directly from the adapter**. **Confirming is not re-reading and not
   relaying**: each caller performs its own read from its own producer, and this caller carries none of their
   payloads on their behalf. **This is a precondition check, not a ledger, and it is decidable in advance
   because the producers are a chain.**
4. **Invoke [ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL](../../../ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL/SKILL.md)
   exactly once, UNCHANGED**, with all three finalized inbound payloads in hand. **No slot is filled and
   nothing is waited for.**
5. **Let the consumer resolve its seven questions.** Four of the seven — *which meeting*, *which transcript*,
   *which AI run*, *which report version* — resolve at the **composite's boundary and get no caller at all**.
   The remaining three are created inside this composite by three different members: *who reviewed* and
   *what was released* (E5), *what was delivered* (this caller **and** E4, together).
6. **Let its §4 witness BOTH halves.** *"Review **and delivery control** pass"* is **ONE ordering claim with
   TWO preconditions on the same side of one send.** The review half is E5's and the delivery-control half is
   this caller's; **neither member can supply the other's half**, because each is one of the things being
   ordered. **Do not let this caller's half stand in for E5's.**
7. **Let its §5 classify the gaps, from payload (d).** A destination selected and never reached is named as a
   continuity break in the consumer's own vocabulary — **reported, and not blocking.**
8. **Do NOT invoke the consumer twice, and do NOT let any other caller invoke it.** A member is invoked
   exactly once. The E4 and E5 callers stop; this one invokes.
9. **Do NOT draw any edge out of the consumer.** Its `precedes` = `none` and `sequenceNext` = `none` are
   **terminus VALUES, not missing parts**; its one outbound relation (F5, to
   `MEETING_REPORT_PIPELINE_ORCHESTRATION`) **leaves the composite**; and R4/R5/R6 refused all three reverse
   pairs on the terminus, on *"Record. Perform nothing you record"*, and on the wrong clock — *a record
   answerable AFTER the run cannot be an input to an act performed inside it.* **No caller exists for any of
   them, and none may be created.**
10. **Carry the ceiling, do not repair it.** What this composite can say about a delivery is bounded by what
    the send call could know. **No member here can learn that a delivery failed after the fact** — a DSN
    arrives later, to a mailbox held by a non-member on a different clock. Where the ceiling bites, the
    consumer's `boundary` gap category is the vocabulary for saying so. **This caller cannot raise it and
    does not.**

## Guarantee

`finalize_then_read_before_proceed` — **producer finalize WHOLE-SPAN at its §7, the LAST FINALIZE IN THE
COMPOSITE by the END order; consumer read at SPAN ENTRY (§3, §4, §5); DELAY-BEARING but UNBARRIERED.** The
dispatch finalizes the delivery audit, the destination set with its per-destination states, the
delivery-control half and the never-attempted set; this caller reads all of it finalized; only then does the
trail close its seventh question, perform its §4 witness or classify a gap. **Because the consumer's three
producers are a chain and this producer finalizes last, discharging this read entitles this caller — and only
this caller — to invoke the consumer.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> approve_and_deliver_report_invocation.md
- reads -> approve_and_deliver_report_edge.md (payload E6, derived from the consumer's own text), approve_and_deliver_report_sync.md (guarantee G6, the last finalize), approve_and_deliver_report_mode.md (END order inversion; 1 delay + 2 coverage; join-SHAPED only), approve_and_deliver_report_sequence.md (E6 skips one position; gap 2)
- noAsyncFileExists -> true — no lane, fan-out point or barrier exists anywhere in this composite
- edge -> E6 MEETING_OUTPUT_DELIVERY_DISPATCH -> ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL (sync, derived, skips ONE member; the fan-in's only delay-bearing arrival)
- transitivelyRedundant -> true under both readings, and NOT removable — the adapter cannot report a call that never occurred, and E4/E6 are jointly non-removable under the as-drawn reading
- producerSkill -> [MEETING_OUTPUT_DELIVERY_DISPATCH](../../../MEETING_OUTPUT_DELIVERY_DISPATCH/SKILL.md)
- consumerSkill -> [ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL](../../../ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL/SKILL.md)
- producerInvokedHere -> false (invoked once, by the gate -> dispatch caller)
- producerInvokedBy -> [sync_edge_gate_to_dispatch_invocation_skill](../sync_edge_gate_to_dispatch_invocation_skill/SKILL.md)
- consumerInvokedHere -> true — the single invoking caller at the trail; the composite's last caller
- pairedCallersAtThisConsumer -> [sync_edge_adapter_to_trail_invocation_skill](../sync_edge_adapter_to_trail_invocation_skill/SKILL.md) (E4), [sync_edge_gate_to_trail_invocation_skill](../sync_edge_gate_to_trail_invocation_skill/SKILL.md) (E5) — both discharge and STOP
- producerFinalizeGrain -> whole-span, the dispatch's §7 — **the LAST finalize in the composite by the END order**
- consumerReadGrain -> span entry, the trail's §3, §4 and §5
- fanInRole -> DELAY-BEARING; `1 delay (E6) + 2 coverage (E5, E4) = 3`
- feedsJoin -> none — the consumer is join-SHAPED, NOT join-BEHAVED; its producers are a chain; `0 barriered + 6 unbarriered = 6`
- pairedPreconditionHalfAt -> [sync_edge_gate_to_trail_invocation_skill](../sync_edge_gate_to_trail_invocation_skill/SKILL.md) (E5 carries the REVIEW half; neither half substitutes for the other)
- claimsAboutOtherSpans -> none
- atomicSkillsUnchanged -> true
