---
name: sync_edge_orchestration_to_jobstate_invocation_skill
description: "Edge invocation caller for the sync edge MEETING_REPORT_PIPELINE_ORCHESTRATION -> MEETING_REPORT_JOB_STATE (2 -> 3, spine, gap 1). Continues the single invocation of the producer begun by the scheduling->orchestration caller, lets it finalize the three values of its step 2 — minted run id, run-id-to-meeting-reference binding, fixed step order — reads them, and only then invokes the consumer, which opens the run's memory before the run's first external act. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_orchestration_to_jobstate_invocation_skill

Caller skill owning the sync calling behavior of edge `edge_orchestration_to_jobstate` (member 2 → member
3). It does not modify the atomic skills — it sequences them and preserves the finalize-then-read guarantee
`finalize_then_read_before_proceed`.

The producer here is the **same single invocation** of `MEETING_REPORT_PIPELINE_ORCHESTRATION` that
`sync_edge_scheduling_to_orchestration_invocation_skill` ended with. This caller does **not** start a
second one. Member 3 has in-degree 1, so this caller invokes its consumer directly and normally; the
consumer-invocation contest exists only at members 4, 5 and 6.

## why the read is load-bearing

Both members state this edge as a finalize-then-read from their own side, and the two sentences are the
same sentence:

- producer, step 2 — *"write all three to the job state **before invoking the first step** … **The run does
  not exist until its state does.**"*
- consumer, gate 1 — *"Open the memory **before the run's first external act** … no later gate can repair
  its failure."*

This is also the producer's **entire** forward content: *"of the 32 forward-backbone edges it manufactured,
**exactly one leaves this identity**."* There is nothing else member 2 hands anyone, and in particular
member 2 has **no** forward edge to member 4 — its own step 7 forbids it (*"your own forward reach stops at
the job state"*). So this edge is the only way anything member 2 authored reaches the rest of the run.

**What this caller may not do on the producer's behalf.** Member 2 *"may not enrich, repair, or fetch a
missing field"* and may not hold run knowledge. This caller therefore relays **only** the three values
below. The creation-time facts member 4 will need travel on the chord `1→4` and are not smuggled into this
hand-off.

## Procedure (sync: finalize_then_read_before_proceed)

1. Continue the single invocation of the producer
   [MEETING_REPORT_PIPELINE_ORCHESTRATION](../../../MEETING_REPORT_PIPELINE_ORCHESTRATION/SKILL.md) begun
   by `sync_edge_scheduling_to_orchestration_invocation_skill` — unchanged, and not restarted — and let it
   **finalize** its step 2. Finalized means **all three** values are settled and written as one act, before
   the first step is invoked. Two of three is not finalized.
2. Read that finalized output. The exact payload:
   - **the minted run id** — the key the durable record will be addressed by;
   - **the binding of that run id to the meeting reference** — what makes the record *this* meeting's run's
     memory rather than a generic job row;
   - **the fixed step order.**
3. Only then invoke the consumer [MEETING_REPORT_JOB_STATE](../../../MEETING_REPORT_JOB_STATE/SKILL.md)
   unchanged, passing the three values. It proceeds to its **gate 1** — open the memory before the run's
   first external act — only on the strength of this read.
4. **Do not treat the consumer's read-back as this edge.** Member 3 is a memory (*"a memory is not an
   output"*), and the run's durable state being read back to drive, resume or audit the run is Stage-3
   `F1` **feedback**, deliberately classified out of the composition graph. This caller creates no
   guarantee for it and does not tidy the loop.

## Guarantee

`finalize_then_read_before_proceed` — the consumer proceeds only after the producer's output is finalized
and read. Payload: the run itself as three values — the minted run id, the binding of that run id to the
meeting reference, and the fixed step order. Adjacent pair, gap 1.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> meeting_open_and_invite_invocation.md
- edge -> edge_orchestration_to_jobstate (2 -> 3, spine, gap 1, adjacent)
- producerSkill -> [MEETING_REPORT_PIPELINE_ORCHESTRATION](../../../MEETING_REPORT_PIPELINE_ORCHESTRATION/SKILL.md)
- consumerSkill -> [MEETING_REPORT_JOB_STATE](../../../MEETING_REPORT_JOB_STATE/SKILL.md)
- producerInvokedHere -> false (same single invocation continued, not restarted)
- consumerInvokedHere -> true (member 3 has in-degree 1; no invocation contest)
- precedingCaller -> [sync_edge_scheduling_to_orchestration_invocation_skill](../sync_edge_scheduling_to_orchestration_invocation_skill/SKILL.md)
- nextCaller -> [sync_edge_jobstate_to_invitation_invocation_skill](../sync_edge_jobstate_to_invitation_invocation_skill/SKILL.md)
- atomicSkillsUnchanged -> true
