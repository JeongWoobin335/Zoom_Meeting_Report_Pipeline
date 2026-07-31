---
name: sync_edge_scheduling_to_invitation_invocation_skill
description: "Edge invocation caller for the sync CHORD ZOOM_MEETING_SCHEDULING -> MEETING_INVITATION_DISPATCH (1 -> 4, gap 3). Its guarantee is PERSISTENCE OF A FINALIZED OUTPUT ACROSS AN INTERVAL in which members 2 and 3 ran — not reading what the previous member just produced. It reads member 1's already-finalized output DIRECTLY (registration-enabled-at-creation, and the join URL and passcode as scheduling actually left them), never a relayed copy, and then invokes the consumer — it is the single invoking caller at member 4. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_scheduling_to_invitation_invocation_skill

Caller skill owning the sync calling behavior of the **CHORD** `edge_scheduling_to_invitation` (member 1 →
member 4, **gap 3**). It does not modify the atomic skills — it sequences them and preserves the
finalize-then-read guarantee `finalize_then_read_before_proceed`.

## THIS IS NOT "READ WHAT THE PREVIOUS MEMBER JUST PRODUCED"

**Members 2 and 3 ran in between.** The producer finalized at position **1**; the consumer reads at
position **4**. What this caller guarantees is therefore **persistence of a finalized output across an
interval in which other members ran**: member 1's finalized output must still be readable, unchanged, and
**directly**, at the moment member 4's steps 2 and 3 need it — after two other members have run against the
same run.

**Position after the producer is NOT satisfaction. Only the direct read is.** Member 4 being ordered fourth
guarantees that member 1 *ran*; it does not deliver what member 1 learned. *Ran* is not *was read*. A caller
that reasoned *"member 1 already ran, so the creation-time facts are available"* would have substituted an
**ordering fact** for a **data fact**. This caller therefore performs the read explicitly, against member
1's own finalized output, and never leans on sequence position.

**And the payload provably cannot travel `1→2→3→4`, so nothing but the direct read can discharge this.**
Each refusal is the intervening member's own:

| carrier | what it refuses |
|---|---|
| **member 2** (`MEETING_REPORT_PIPELINE_ORCHESTRATION`) | may not enrich, repair or fetch a missing field; may not hold run knowledge; *"your own forward reach stops at the job state"* |
| **member 3** (`MEETING_REPORT_JOB_STATE`) | gate 4's target-opening test bars any field that could not have been written without **opening the target** |

Both payload components are attributes **of the meeting resource**, learnable only by opening it — gate 4's
literal failure case. **One producer, one route, and the route is direct.**

## consumer-invocation: THIS CALLER INVOKES MEMBER 4, AND IT IS THE ONLY ONE THAT DOES

Member 4 has in-degree 2 — this chord and the spine `3→4`. A member must be invoked **exactly once**.

> **Decision: THIS caller invokes `MEETING_INVITATION_DISPATCH`.
> [sync_edge_jobstate_to_invitation_invocation_skill](../sync_edge_jobstate_to_invitation_invocation_skill/SKILL.md)
> discharges its guarantee and STOPS without invoking.**

**Reason.** The chord's guarantee is only demonstrable by reading **after** the interval: a chord caller
that read member 1's output early — before members 2 and 3 had run — would have performed an adjacent read
and tested nothing at all. So the chord caller must run **last** at this consumer, and the caller that runs
last is necessarily the caller that invokes. Placing the invocation here puts the direct read of member 1's
finalized output **immediately before** member 4 begins: nothing intervenes between the read and the use,
and no relayed copy can be substituted for it. The spine caller runs first and discharges the hard stop —
which is the right place for a halt, because halting before any caller has invoked anything costs nothing.

**This is not a wait-for-all join and imports no barrier.** Member 4's two-producer requirement is a
**precondition** satisfied by **two independent sync handoffs**, not a reconvergence of concurrent
branches. The two producers are mutually comparable (`1 → 2 → 3`, so `1 < 3`); `parallelGroups` is empty so
exactly one group exists; no two members are ever in flight at once. **The trap is named rather than
walked into:** member 3's finalization implies member 1 *ran*, and it is tempting to treat this guarantee as
discharged by that. It is not. **Both guarantees at this node are discharged separately, and the chord one
is never the redundant one.**

## Procedure (sync: finalize_then_read_before_proceed, across an interval)

1. **Do not invoke the producer.** [ZOOM_MEETING_SCHEDULING](../../../ZOOM_MEETING_SCHEDULING/SKILL.md) was
   invoked exactly once, by
   [sync_edge_scheduling_to_orchestration_invocation_skill](../sync_edge_scheduling_to_orchestration_invocation_skill/SKILL.md),
   and its gate 5 is *"once and outbound — then stop."* Re-running it would create a second meeting.
   Confirm instead that its gate-5 hand-off is **finalized** and that the finalized output is **still
   readable in place**, unchanged, now that members 2 and 3 have run against the same run. **That survival
   is the guarantee.**
2. **Read member 1's finalized output DIRECTLY** — not a copy carried by member 2, not a field cached by
   member 3, not a value reconstructed from what was requested. The exact payload, both components named by
   the consumer in its own steps:
   - **(a) whether registration was enabled AT MEETING CREATION.** Consumer step 2: the registrant path
     *"requires registration to have been enabled **at meeting creation** and cannot be enabled from
     here."* **The negative case is the one that matters** — the meeting created *without* registration is
     unavailable and unfixable from here, and *"this check is the reason there is still a fallback —
     discovering it at send time would have left none."* So (a) must arrive **while an alternative
     mechanism is still choosable**.
   - **(b) the access detail AS SCHEDULING ACTUALLY LEFT IT — the join URL and the passcode.** Consumer
     step 3: *"the **recoverable** reference — as scheduling actually left it, **not as it was
     requested**."* The as-left / as-requested distinction is the producer's own (*"if the run cannot read
     what was chosen, it was not decided"*), and nobody else in the suite holds it.
3. Confirm that
   [sync_edge_jobstate_to_invitation_invocation_skill](../sync_edge_jobstate_to_invitation_invocation_skill/SKILL.md)
   has already discharged guarantee `3→4` — the durable record is finalized-open, writable and
   run-id-addressable — and has stopped without invoking. If it halted, this caller is never reached and
   nothing is sent.
4. Only then invoke the consumer
   [MEETING_INVITATION_DISPATCH](../../../MEETING_INVITATION_DISPATCH/SKILL.md) **exactly once**,
   unchanged, passing **both** payloads: (a) and (b) from this direct read, and the durable writable record
   discharged by the spine caller. The consumer proceeds through its step 1 posture, its steps 2–3 (where
   this chord's payload lands), its step 4 keys and its step 7 sends — this composite's only irreversible
   external act — only on the strength of both.
5. **The attachment point is intra-member and settled.** That this payload lands at member 4's steps 2 and
   3 rather than its step 1 is a fact about **where inside member 4's ladder** it is used. It is **not** a
   scheduling licence, **not** a fork, and **not** permission to split the member: member 4 is invoked
   UNCHANGED and whole, per the sequence step's settled no-overlap ruling, which is honoured here and not
   reopened.

## Guarantee

`finalize_then_read_before_proceed` — **across an interval, gap 3.** Payload: what the creation act settled
and cannot be re-decided — (a) whether registration was enabled *at meeting creation*; (b) the join URL and
passcode *as scheduling actually left them, not as they were requested* — read **directly** from member 1's
finalized output at the moment member 4's steps 2–3 need them, after members 2 and 3 have run and with both
of them **forbidden** to carry the payload. **Position after member 1 is not satisfaction; only the direct
read is.** This caller invokes member 4; the paired spine caller does not.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> meeting_open_and_invite_invocation.md
- edge -> edge_scheduling_to_invitation (1 -> 4, CHORD, gap 3, persistence across an interval)
- producerSkill -> [ZOOM_MEETING_SCHEDULING](../../../ZOOM_MEETING_SCHEDULING/SKILL.md)
- consumerSkill -> [MEETING_INVITATION_DISPATCH](../../../MEETING_INVITATION_DISPATCH/SKILL.md)
- producerInvokedHere -> false (member 1 is invoked once, by the scheduling -> orchestration caller; re-running gate 5 would create a second meeting)
- consumerInvokedHere -> true (this is the single invoking caller at member 4)
- pairedCallerAtThisConsumer -> [sync_edge_jobstate_to_invitation_invocation_skill](../sync_edge_jobstate_to_invitation_invocation_skill/SKILL.md)
- producerInvokedBy -> [sync_edge_scheduling_to_orchestration_invocation_skill](../sync_edge_scheduling_to_orchestration_invocation_skill/SKILL.md)
- atomicSkillsUnchanged -> true
