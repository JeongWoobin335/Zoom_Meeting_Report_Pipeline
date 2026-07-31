---
name: sync_edge_jobstate_to_invitation_invocation_skill
description: "Edge invocation caller for the sync edge MEETING_REPORT_JOB_STATE -> MEETING_INVITATION_DISPATCH (3 -> 4, spine, gap 1, HARD STOP). Continues the single invocation of the producer, lets it finalize a durable run-id-addressable record that is open, writable and read-back-capable BEFORE the first send, reads it, and then DISCHARGES AND STOPS WITHOUT INVOKING the consumer — member 4 has two incoming edges and is invoked by the chord caller sync_edge_scheduling_to_invitation_invocation_skill, which runs last. If the record is not finalized-open this caller HALTS the composite before any send. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_jobstate_to_invitation_invocation_skill

Caller skill owning the sync calling behavior of edge `edge_jobstate_to_invitation` (member 3 → member 4).
It does not modify the atomic skills — it sequences them and preserves the finalize-then-read guarantee
`finalize_then_read_before_proceed`.

The producer is the **same single invocation** of `MEETING_REPORT_JOB_STATE` that
`sync_edge_orchestration_to_jobstate_invocation_skill` started. It is not restarted here, nor by either of
the two chord callers that also read it.

## consumer-invocation: THIS CALLER DOES NOT INVOKE MEMBER 4

**Member 4 has in-degree 2** — this spine edge `3→4` and the chord `1→4`. A member must be invoked
**exactly once**, so exactly one of the two callers may invoke it.

> **Decision: `sync_edge_scheduling_to_invitation_invocation_skill` (the chord `1→4`) invokes
> `MEETING_INVITATION_DISPATCH`. THIS caller discharges its guarantee and STOPS.**

**Reason, and it is a reason about the chord, not about this edge's importance.** The chord's guarantee is
*persistence of a finalized output across an interval in which other members ran*. That guarantee is only
**demonstrable by reading after the interval** — a chord caller that read member 1's output early, before
members 2 and 3 had run, would have performed an adjacent read and tested nothing. So the chord caller must
run **last** at this consumer, immediately before member 4 begins, with nothing between its direct read and
the consumer's use of what it read. The caller that runs last is necessarily the caller that invokes.

**This is not a wait-for-all join and no barrier is created.** Member 4's two-producer requirement is a
**data precondition** satisfied by two independent sync handoffs, each discharged on its own terms. The two
producers are mutually comparable (`1 → 2 → 3`, so `1 < 3`), there is exactly one group, there are no
concurrent branches, and nothing here waits on anything. The callers simply run in a fixed order — this one
first, the chord second — and only the second one invokes.

**Discharging and stopping is not weakening the guarantee — for this edge it is the guarantee.** The whole
content of `3→4` is that the record was **finalized-open before the consumer began at all**. A caller that
verifies exactly that and then hands control on has discharged it completely.

## why this edge is a HARD STOP, and what stopping means here

The consumer's step 1 turns the precondition into a halt rather than a preference:

> *"No durable place to key a send → **stop before sending**; a restart would reach a real person twice."*

**This composite's only irreversible external act sits behind this guarantee.** So this caller has two
distinct stopping behaviours and they must not be confused:

- **discharge-and-stop (the normal path)** — the record is finalized-open; this caller records the
  discharge and hands control to the chord caller, which invokes member 4.
- **HALT (the failure path)** — the record is **not** open, not writable, or not run-id-addressable. Then
  this caller **halts the composite**. It does not invoke member 4, and the chord caller is never reached.
  Nothing is sent. This is the point at which the halt is cheap; after member 4's step 7 it is not.

## Procedure (sync: finalize_then_read_before_proceed)

1. Continue the single invocation of the producer
   [MEETING_REPORT_JOB_STATE](../../../MEETING_REPORT_JOB_STATE/SKILL.md) begun by
   `sync_edge_orchestration_to_jobstate_invocation_skill` — unchanged, not restarted — and let it
   **finalize** the durable record at its gate 1. Finalized means all four of: the record is **open**,
   **writable**, **run-id-addressable**, and **read-back-capable**, and it is all four *before the run's
   first external act*. A record that will be opened later is not finalized.
2. Read that finalized record. The exact payload:
   - **a durable, run-id-addressable place to key a send**, open and writable and read-back-capable
     **before the first send** — carrying the run id and the run-id-to-meeting-reference binding member 3
     received on edge `2→3`. What travels is not a value but a **provisioned place**, consulted first:
     *"read before acting it is a guard; read after failing it is a diagnostic. Same bytes."*
3. **If the read fails, HALT the composite.** Do not invoke member 4. Do not proceed to the chord caller.
4. If the read succeeds, **discharge and STOP without invoking the consumer.** Record that guarantee `3→4`
   is discharged, and hand control to
   [sync_edge_scheduling_to_invitation_invocation_skill](../sync_edge_scheduling_to_invitation_invocation_skill/SKILL.md),
   which performs the chord's direct read and then invokes
   [MEETING_INVITATION_DISPATCH](../../../MEETING_INVITATION_DISPATCH/SKILL.md) **once**, passing this
   edge's payload alongside its own. Nothing else runs in between, so the record read here is not stale
   when member 4 begins.
5. **The consumer's own step-4 read-back is not this edge.** Member 4 mints its per-invitee idempotent key
   **into** the record and reads it back before the first send; that is a second, *intra-member* read. This
   edge's obligation is only that the record was finalized-open before the consumer began at all. Likewise
   member 4's later **writes into** the record are classified **feedback**, not a return edge, and get no
   guarantee.

## Guarantee

`finalize_then_read_before_proceed` — the consumer proceeds only after the producer's output is finalized
and read. Payload: a durable, run-id-addressable place to key a send — open, writable and read-back-capable
**before the first send**. Adjacent pair, gap 1. **Hard stop:** failure of this read halts the composite
before any send. **Consumer not invoked here** — member 4 is invoked exactly once, by the chord caller.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> meeting_open_and_invite_invocation.md
- edge -> edge_jobstate_to_invitation (3 -> 4, spine, gap 1, adjacent, HARD STOP)
- producerSkill -> [MEETING_REPORT_JOB_STATE](../../../MEETING_REPORT_JOB_STATE/SKILL.md)
- consumerSkill -> [MEETING_INVITATION_DISPATCH](../../../MEETING_INVITATION_DISPATCH/SKILL.md)
- producerInvokedHere -> false (same single invocation continued, not restarted)
- consumerInvokedHere -> false (discharge-and-stop; member 4 is invoked by the chord caller)
- consumerInvokedBy -> [sync_edge_scheduling_to_invitation_invocation_skill](../sync_edge_scheduling_to_invitation_invocation_skill/SKILL.md)
- pairedCallerAtThisConsumer -> [sync_edge_scheduling_to_invitation_invocation_skill](../sync_edge_scheduling_to_invitation_invocation_skill/SKILL.md)
- precedingCaller -> [sync_edge_orchestration_to_jobstate_invocation_skill](../sync_edge_orchestration_to_jobstate_invocation_skill/SKILL.md)
- atomicSkillsUnchanged -> true
