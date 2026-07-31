---
name: sync_edge_acceptance_to_reachability_invocation_skill
description: "Edge invocation caller for the sync edge MAIL_ACCEPTANCE_COMMITMENT -> RECIPIENT_REACHABILITY_CLAIM (5 -> 6, spine, gap 1). Lets the producer finalize the acceptance per named recipient — with its grammatical subject bound as a value and its second branch explicitly open as of time T — reads it to be CITED and explicitly NOT re-derived, and then DISCHARGES AND STOPS WITHOUT INVOKING the consumer: member 6 has two incoming edges and is invoked by the chord caller sync_edge_jobstate_to_reachability_invocation_skill, which runs last. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_acceptance_to_reachability_invocation_skill

Caller skill owning the sync calling behavior of edge `edge_acceptance_to_reachability` (member 5 → member
6). It does not modify the atomic skills — it sequences them and preserves the finalize-then-read guarantee
`finalize_then_read_before_proceed`.

The producer is the **same single invocation** of `MAIL_ACCEPTANCE_COMMITMENT` that
[sync_edge_jobstate_to_acceptance_invocation_skill](../sync_edge_jobstate_to_acceptance_invocation_skill/SKILL.md)
started. It is not restarted here.

## consumer-invocation: THIS CALLER DOES NOT INVOKE MEMBER 6

**Member 6 has in-degree 2** — this spine edge `5→6` and the chord `3→6`. A member must be invoked
**exactly once**, so exactly one of the two callers may invoke it.

> **Decision: `sync_edge_jobstate_to_reachability_invocation_skill` (the chord `3→6`) invokes
> `RECIPIENT_REACHABILITY_CLAIM`. THIS caller discharges its guarantee and STOPS.**

**Reason.** The chord's guarantee is *persistence of a finalized output across an interval in which other
members ran* — here past **two** intervening writers into the very record being handed on — and persistence
is only demonstrable by reading **after** the interval. A chord caller that read member 3's record before
members 4 and 5 ran would have performed an adjacent read and tested nothing. So the chord caller must run
**last** at this consumer, and the caller that runs last is necessarily the caller that invokes. This is
additionally the right result for member 6's timing: the claim's shape is fixed *"at the moment the claim is
composed, not afterwards"*, and the chord caller's read is the act immediately before that moment.

**This is not a wait-for-all join and no barrier is created.** Member 6's two-producer requirement is a
**data precondition** satisfied by **two independent sync handoffs**. The producers are mutually comparable
(`3 → 4 → 5`, so `3 < 5`); `parallelGroups` is empty so exactly one group exists; no two members are ever
in flight at once. The two callers run in a fixed order and only the second invokes.

**Discharge-and-stop does not weaken this guarantee.** Its content is that member 5's acceptance was
finalized and read before member 6 composes its first clause. That is fully accomplished here, and nothing
runs between this read and the chord caller's invocation.

## why citation makes this the cleanest finalize-then-read in the composite

The consumer takes this payload as *"the first clause of the honest sentence, **cited and not
re-derived**"*, and its own boundary says *"this file **re-derives none of it**."* **Citation of a finalized
output is the cleanest possible finalize-then-read** — the consumer's compliance with Stage-3 `R1` (cite,
never restate) is exactly what makes the read **direct** rather than reconstructive. `R1` forbids restating
the commitment; it does not forbid citing it, and inside this composite the acceptance has **exactly one
route** to member 6, because `DELIVERY_FAILURE_RETURN_PATH` is not a member.

## Procedure (sync: finalize_then_read_before_proceed)

1. Continue the single invocation of the producer
   [MAIL_ACCEPTANCE_COMMITMENT](../../../MAIL_ACCEPTANCE_COMMITMENT/SKILL.md) begun by
   `sync_edge_jobstate_to_acceptance_invocation_skill` — unchanged, not restarted — and let it **finalize**
   the acceptance. Finalized means all four components below are settled, per named recipient, with the
   second branch handed forward **as open** and the upgrade already unrepresentable in its shape.
2. Read that finalized acceptance, **to cite it and not to re-derive it**. The exact payload:
   - **the acceptance value itself, per recipient**, with the protocol's per-recipient granularity
     preserved — *positive at `RCPT` for a named recipient = the receiver took on the obligation for that
     recipient; refusal = it did not*;
   - **its GRAMMATICAL SUBJECT, bound as a value** — *the receiving server that answered* — written as a
     value and not as something inferable from context, because *"discarding a subject is one-way: nothing
     below can re-attach it, only guess"*;
   - **the second branch, explicitly OPEN as of time T** — handed forward *as open*, which is why the
     honest sentence is bounded by a time;
   - **the fact that the upgrade is already unrepresentable upstream** — no field whose name asserts
     arrival, no boolean whose `true` reads as *it got there*.
3. **Discharge and STOP without invoking the consumer.** Record that guarantee `5→6` is discharged, and
   hand control to
   [sync_edge_jobstate_to_reachability_invocation_skill](../sync_edge_jobstate_to_reachability_invocation_skill/SKILL.md),
   which performs the chord's direct read of member 3's finalized record and then invokes
   [RECIPIENT_REACHABILITY_CLAIM](../../../RECIPIENT_REACHABILITY_CLAIM/SKILL.md) **once**, passing this
   cited acceptance alongside its own payload.
4. **What crosses the composite boundary here is not an internal edge.** Member 5's step 8 hands the open
   commitment forward *as open*, recording to whom the second branch is owed — owed to
   `DELIVERY_FAILURE_RETURN_PATH`, which is **not a member** of this composite. That hand-off is the
   composite's produced enrolment material for a sibling act on a different clock. No edge is manufactured
   to or from a non-member, and the corresponding **inbound** coverage-qualified report member 6 needs
   likewise enters as an **interface input**, not as a missing edge.

## Guarantee

`finalize_then_read_before_proceed` — the consumer proceeds only after the producer's output is finalized
and read. Payload: the acceptance per named recipient, with its grammatical subject bound **as a value** and
its second branch explicitly **open as of time T** — cited as the honest sentence's first clause and
explicitly **not re-derived**. Adjacent pair, gap 1. **Consumer not invoked here** — member 6 is invoked
exactly once, by the chord caller.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> meeting_open_and_invite_invocation.md
- edge -> edge_acceptance_to_reachability (5 -> 6, spine, gap 1, adjacent)
- producerSkill -> [MAIL_ACCEPTANCE_COMMITMENT](../../../MAIL_ACCEPTANCE_COMMITMENT/SKILL.md)
- consumerSkill -> [RECIPIENT_REACHABILITY_CLAIM](../../../RECIPIENT_REACHABILITY_CLAIM/SKILL.md)
- producerInvokedHere -> false (same single invocation continued, not restarted)
- consumerInvokedHere -> false (discharge-and-stop; member 6 is invoked by the chord caller)
- consumerInvokedBy -> [sync_edge_jobstate_to_reachability_invocation_skill](../sync_edge_jobstate_to_reachability_invocation_skill/SKILL.md)
- pairedCallerAtThisConsumer -> [sync_edge_jobstate_to_reachability_invocation_skill](../sync_edge_jobstate_to_reachability_invocation_skill/SKILL.md)
- producerInvokedBy -> [sync_edge_jobstate_to_acceptance_invocation_skill](../sync_edge_jobstate_to_acceptance_invocation_skill/SKILL.md)
- atomicSkillsUnchanged -> true
