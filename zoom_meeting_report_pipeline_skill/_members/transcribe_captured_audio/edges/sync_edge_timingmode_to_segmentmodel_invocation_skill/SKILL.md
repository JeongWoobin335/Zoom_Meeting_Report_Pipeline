---
name: sync_edge_timingmode_to_segmentmodel_invocation_skill
description: "Edge invocation caller for the sync edge E10 TRANSCRIPTION_TIMING_MODE -> TRANSCRIPT_SEGMENT_MODEL (Lane 1, intra-lane adjacent) — a J1-FEEDING caller. It reads the producer's FINALIZED designated emission — the one raw a singular source_offsets points back into — fills slot J1.b in the wait-for-all ledger, and then STOPS. Adjacency does NOT license invoking the consumer: the grain starts only when BOTH slots are discharged. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_timingmode_to_segmentmodel_invocation_skill

Caller skill owning the sync calling behavior of edge **E10** — Lane 1's edge into join **J1**. It does not
modify the atomic skills; it discharges `finalize_then_read_before_proceed` and then holds at the barrier.

This is one of `TRANSCRIPTION_TIMING_MODE`'s **two** out-edge callers. The other is
[sync_edge_timingmode_to_evidenceclaim_invocation_skill](../sync_edge_timingmode_to_evidenceclaim_invocation_skill/SKILL.md)
(E8, into **J2**). Same producer, one invocation, two distinct payloads into two distinct barriers.

## ADJACENCY DOES NOT LICENSE INVOCATION — THIS CALLER MUST NOT START THE GRAIN ALONE

**Slot: `J1.b` of the ledger owned by
[async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md).**

This caller's producer is the consumer's **immediate Lane 1 predecessor** — the two are adjacent on the
spine. **That is not a discharge of the consumer's inbound requirement.**
[TRANSCRIPT_SEGMENT_MODEL](../../../TRANSCRIPT_SEGMENT_MODEL/SKILL.md) is **join-BEHAVED**: its other
producer, `ZOOM_TRANSCRIPT_ARTIFACT`, is on **Lane 2** and is **incomparable** with this one
(`ZTA ∥ TTM`, pair #5) — `ZTA`'s descendants are `{TSM, SAB, TEC}` and do not contain `TTM`; `TTM`'s are
`{TSM, SAB, TEC}` and do not contain `ZTA`. Lane 2 may legitimately have been **deferred across the whole
`APL → VAD → TEP` spine** and still be outstanding at this moment.

- **`J1.a` (E9, the artifact envelope) outstanding → STOP.**
- **Both slots discharged → invoke the consumer exactly once**, passing designated emission **and** envelope
  together.

**Arrival is not the trigger. Completeness is.** Being Lane 1's next step is not being the barrier's last
arrival.

## why the read must be of a FINALIZED designation

The consumer's `source_offsets: { raw_line, raw_start, raw_end }` is **singular**: the shape presumes there
was exactly **one** raw, and *"`confidence` must carry `source_offsets` back to the raw — a confidence with
no way back is an opinion."*

**The producer is the only member that makes that presumption true rather than accidental** — *"a pipeline
where nobody decides still ends up with one text in storage, chosen by whichever code path wrote first."*
**Reading before finalization is precisely the failure that sentence describes**: offsets cut against
whichever text happened to be there.

Under the batch branch the payload is degenerate but not absent — *"mode batch; one emission; the
designation question does not arise"* is an **answered** question, so what travels is a named record and not
a default.

## Procedure (sync: finalize_then_read_before_proceed, barrier-gated)

1. **Do not invoke the producer.** [TRANSCRIPTION_TIMING_MODE](../../../TRANSCRIPTION_TIMING_MODE/SKILL.md)
   was invoked exactly once, by
   [sync_edge_engineprofile_to_timingmode_invocation_skill](../sync_edge_engineprofile_to_timingmode_invocation_skill/SKILL.md)
   (E4). Confirm its designation is **FINALIZED**.
2. **Read that finalized designation.** Payload: the **designated emission** — the single text that IS the
   record, and therefore **the one raw** a singular `source_offsets` points back into.
3. **Fill slot `J1.b`** in the J1 ledger with this payload, marking it discharged.
4. **Evaluate the whole ledger.**
   - If `J1.a` (E9, the artifact envelope) is still outstanding → **STOP here.** Do not cut the grain
     against a container that is not fixed.
   - If and only if both slots are discharged → invoke
     [TRANSCRIPT_SEGMENT_MODEL](../../../TRANSCRIPT_SEGMENT_MODEL/SKILL.md) UNCHANGED, **exactly once**,
     passing **both** payloads. Steps 3–4 are one indivisible step.
5. **Do not carry the compare-only report.** The producer also *reports* that the segment object has no
   field for the mode and none for the emission, and it **repairs nothing**. That report is not part of this
   payload and no guarantee is written for it.

## Guarantee

`finalize_then_read_before_proceed` — **barrier-gated despite adjacency.** Payload: the designated
emission — the single text that IS the record, the one raw the singular `source_offsets` points back into.
**Feeds J1 (2 slots). This caller does not invoke the consumer on its own arrival, and does not read
adjacency as satisfaction.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [TRANSCRIPTION_TIMING_MODE](../../../TRANSCRIPTION_TIMING_MODE/SKILL.md), [TRANSCRIPT_SEGMENT_MODEL](../../../TRANSCRIPT_SEGMENT_MODEL/SKILL.md)
- reads -> [TRANSCRIPTION_TIMING_MODE](../../../TRANSCRIPTION_TIMING_MODE/SKILL.md)'s finalized designated emission; guarantee E10 in transcribe_captured_audio_sync.md; join J1 in transcribe_captured_audio_async.md
- writes -> slot **`J1.b`** of the barrier ledger owned by [async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md)
- nextSkill -> [async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md) (barrier evaluation)
- nextInput -> the **J1 ledger** held by [async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md), with slot `J1.b` discharged
- sourceInvocation -> transcribe_captured_audio_invocation.md
- edge -> **E10** `TRANSCRIPTION_TIMING_MODE -> TRANSCRIPT_SEGMENT_MODEL` (sync, Lane 1, adjacent)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_engineprofile_to_timingmode_invocation_skill](../sync_edge_engineprofile_to_timingmode_invocation_skill/SKILL.md)
- siblingOutEdgeCaller -> [sync_edge_timingmode_to_evidenceclaim_invocation_skill](../sync_edge_timingmode_to_evidenceclaim_invocation_skill/SKILL.md) (E8, into **J2**)
- consumerInvokedHere -> **only if this caller completes the J1 ledger; never on its own arrival, and never on adjacency**
- feedsJoin -> **J1** (slot `J1.b` of 2)
- atomicSkillsUnchanged -> true
