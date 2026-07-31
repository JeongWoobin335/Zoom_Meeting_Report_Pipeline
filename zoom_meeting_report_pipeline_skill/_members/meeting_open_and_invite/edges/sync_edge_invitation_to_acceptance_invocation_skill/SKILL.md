---
name: sync_edge_invitation_to_acceptance_invocation_skill
description: "Edge invocation caller for the sync edge MEETING_INVITATION_DISPATCH -> MAIL_ACCEPTANCE_COMMITMENT (4 -> 5, spine, gap 1). Lets the producer finalize its attribution material — the outbound transport hand-off as an event with a time, this send attempt's per-invitee idempotent key, and these envelope recipients — reads it, and then DISCHARGES AND STOPS WITHOUT INVOKING the consumer: member 5 has two incoming edges and is invoked by the chord caller sync_edge_jobstate_to_acceptance_invocation_skill, which runs last. The transport's reply does not travel this edge. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_invitation_to_acceptance_invocation_skill

Caller skill owning the sync calling behavior of edge `edge_invitation_to_acceptance` (member 4 → member
5). It does not modify the atomic skills — it sequences them and preserves the finalize-then-read guarantee
`finalize_then_read_before_proceed`.

The producer is the **same single invocation** of `MEETING_INVITATION_DISPATCH` that
[sync_edge_scheduling_to_invitation_invocation_skill](../sync_edge_scheduling_to_invitation_invocation_skill/SKILL.md)
started. It is not restarted here.

## consumer-invocation: THIS CALLER DOES NOT INVOKE MEMBER 5

**Member 5 has in-degree 2** — this spine edge `4→5` and the chord `3→5`. A member must be invoked
**exactly once**, so exactly one of the two callers may invoke it.

> **Decision: `sync_edge_jobstate_to_acceptance_invocation_skill` (the chord `3→5`) invokes
> `MAIL_ACCEPTANCE_COMMITMENT`. THIS caller discharges its guarantee and STOPS.**

**Reason.** The chord's guarantee is *persistence of a finalized output across an interval in which other
members ran*, and persistence is only demonstrable by reading **after** the interval — a chord caller that
read member 3's record before member 4 ran would have performed an adjacent read and tested nothing. So the
chord caller must run **last** at this consumer, and the caller that runs last is necessarily the caller
that invokes. This caller runs **first**, immediately after member 4's hand-off, which is where its own
payload has to be read anyway: the consumer's use point is *"immediately after any outbound transport
hand-off, **before any consumer reads the result**"*, and member 4's own step 8 outcome slot is the first
such reader. Reading here and stopping is what keeps that ordering true.

**This is not a wait-for-all join and no barrier is created.** Member 5's two-producer requirement is a
**data precondition** satisfied by **two independent sync handoffs**, each discharged on its own terms. The
producers are mutually comparable (`3 → 4`, so `3 < 4`); `parallelGroups` is empty so exactly one group
exists; there are no concurrent branches to wait for. Nothing here waits — the two callers run in a fixed
order and only the second invokes.

**Discharge-and-stop does not weaken this guarantee.** Its content is that member 4's attribution was
finalized and read **before** member 5 draws anything from a reply. That is fully accomplished by reading
it here; nothing runs between this read and the chord caller's invocation.

## what does NOT travel this edge

**The reply's bytes are the transport's.** Neither member operates a transport or holds its credential —
member 4's boundary explicitly disclaims *"the transport (SMTP or otherwise) and its credential"*, and
member 5 holds none either. The reply arrives from outside the composite. **What is guaranteed here is the
attribution without which the reply is unusable**, and the consumer's step 2 makes it a precondition of all
six steps after it: *"Bind the reply to **this** send attempt and **these** envelope recipients before
drawing anything from it. A misattributed acknowledgement is worse than a missing one."* Without it the
remaining steps *"would be precise statements about an unknown message."*

## Procedure (sync: finalize_then_read_before_proceed)

1. Continue the single invocation of the producer
   [MEETING_INVITATION_DISPATCH](../../../MEETING_INVITATION_DISPATCH/SKILL.md) begun by
   `sync_edge_scheduling_to_invitation_invocation_skill` — unchanged, not restarted — and let it
   **finalize** its attribution material. Finalized means all three components below are settled: the
   step-7 outbound hand-off has occurred and is timed, the step-4 per-invitee idempotent keys are minted
   into the durable record and read back, and the step-5 envelope recipient set is settled.
2. Read that finalized attribution. The exact payload:
   - **the outbound transport hand-off itself, as an event with a time** — producer step 7, *"Send each
     invitee the access, one key at a time"*, the act the consumer's use point is defined relative to;
   - **this send attempt's per-invitee idempotent key** — producer step 4, minted into the durable record
     and read back before the first send, which is what makes *"**this** send attempt"* a nameable thing;
   - **these envelope recipients** — producer step 5's settled set, named people with reachable addresses,
     and the reason the consumer's step-3 per-recipient granularity is populated at all (*"free here and
     unrecoverable later"*).

   **Not** the transport's reply.
3. **Discharge and STOP without invoking the consumer.** Record that guarantee `4→5` is discharged, and
   hand control to
   [sync_edge_jobstate_to_acceptance_invocation_skill](../sync_edge_jobstate_to_acceptance_invocation_skill/SKILL.md),
   which performs the chord's direct read of member 3's finalized record capacity and then invokes
   [MAIL_ACCEPTANCE_COMMITMENT](../../../MAIL_ACCEPTANCE_COMMITMENT/SKILL.md) **once**, passing this edge's
   attribution alongside its own payload.
4. **The attachment point is intra-member and settled.** That the consumer's record must be made *before
   any consumer reads the result*, and that member 4's step 8 is the first such reader, is a fact about
   where inside member 4's ladder this edge attaches. It grants **no overlap, no interleaving and no split
   of member 4 into schedulable halves**; the sequence step ruled this and the mode step honoured it, and
   it is honoured here and not reopened.
5. **The known `ACC`/`INV` tense divergence is carried, not repaired.** Member 4's terminal vocabulary
   (`sent / failed / bounced / refused`) is what member 5 exists to say is dishonest, and `ACC → INV` was
   tested and found to be **no edge**: member 4 is invoked UNCHANGED and member 5 repairs nothing. It stays
   an open feedback item.

## Guarantee

`finalize_then_read_before_proceed` — the consumer proceeds only after the producer's output is finalized
and read. Payload: the attribution — the outbound transport hand-off **as an event with a time**, *this*
send attempt's per-invitee idempotent key, and *these* envelope recipients. **Not** the transport's reply.
Adjacent pair, gap 1. **Consumer not invoked here** — member 5 is invoked exactly once, by the chord caller.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> meeting_open_and_invite_invocation.md
- edge -> edge_invitation_to_acceptance (4 -> 5, spine, gap 1, adjacent)
- producerSkill -> [MEETING_INVITATION_DISPATCH](../../../MEETING_INVITATION_DISPATCH/SKILL.md)
- consumerSkill -> [MAIL_ACCEPTANCE_COMMITMENT](../../../MAIL_ACCEPTANCE_COMMITMENT/SKILL.md)
- producerInvokedHere -> false (same single invocation continued, not restarted)
- consumerInvokedHere -> false (discharge-and-stop; member 5 is invoked by the chord caller)
- consumerInvokedBy -> [sync_edge_jobstate_to_acceptance_invocation_skill](../sync_edge_jobstate_to_acceptance_invocation_skill/SKILL.md)
- pairedCallerAtThisConsumer -> [sync_edge_jobstate_to_acceptance_invocation_skill](../sync_edge_jobstate_to_acceptance_invocation_skill/SKILL.md)
- producerInvokedBy -> [sync_edge_scheduling_to_invitation_invocation_skill](../sync_edge_scheduling_to_invitation_invocation_skill/SKILL.md)
- atomicSkillsUnchanged -> true
