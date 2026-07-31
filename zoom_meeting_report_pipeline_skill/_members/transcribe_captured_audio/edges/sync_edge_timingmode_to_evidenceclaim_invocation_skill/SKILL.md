---
name: sync_edge_timingmode_to_evidenceclaim_invocation_skill
description: "Edge invocation caller for the sync edge E8 TRANSCRIPTION_TIMING_MODE -> TRANSCRIPT_EVIDENCE_CLAIM (Lane 1 FORWARD SKIP) — a J2-FEEDING caller. It reads the producer's FINALIZED mode and designation — which emission the record IS — BY NAME, fills slot J2.d in the terminal wait-for-all ledger, and then STOPS. It MUST NOT invoke TRANSCRIPT_EVIDENCE_CLAIM on its own arrival: the consumer starts only when all FIVE slots are discharged. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_timingmode_to_evidenceclaim_invocation_skill

Caller skill owning the sync calling behavior of edge **E8** — an intra-lane **forward skip** into the
terminal barrier **J2**. It does not modify the atomic skills; it discharges
`finalize_then_read_before_proceed` and then holds at the barrier.

This is one of `TRANSCRIPTION_TIMING_MODE`'s **two** out-edge callers. The other is
[sync_edge_timingmode_to_segmentmodel_invocation_skill](../sync_edge_timingmode_to_segmentmodel_invocation_skill/SKILL.md)
(E10, into **J1**). Same producer, one invocation, two distinct payloads into two distinct barriers.

## THIS CALLER FEEDS A REAL WAIT-FOR-ALL JOIN AND MUST NOT INVOKE ITS CONSUMER

**Slot: `J2.d` of the ledger owned by
[async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md).**

- **Any of the five slots outstanding → STOP.**
- **All five discharged → invoke the consumer exactly once**, passing all five payloads.

**Arrival is not the trigger. Completeness is.** In particular this producer is **incomparable with
`TRANSCRIPT_ACCURACY_METRIC_LIMIT`** (`TAML ∥ TTM`, pair #6) — the two are siblings under
`TRANSCRIPTION_ENGINE_PROFILE` (E3, E4) and meet only at this claim. Neither finalizing tells you anything
about the other.

## the skip is the point, and the batch branch is the trap

**Position is not satisfaction.** The designation must arrive at a consumer several positions later, past
members that do not carry it. The consumer's step 3 — *"Gather the bounds in force BY NAME. Compute none of
them"* — forbids reconstructing it, and the producer states the reciprocal: *"This skill settles which one.
It does not state the claim."*

**Under the batch branch the payload is degenerate but not absent.** *"mode batch; one emission; the
designation question does not arise"* is the producer's step 7, recorded as an **answered** question. So
what the consumer reads is a **named record**, not a default. **A read taken before the producer finalized
could not tell an answered question from an unasked one** — which is exactly why the read must be of a
finalized output even in the branch that looks empty.

**This slot may not be dropped as "implied".** `TTM` is an ancestor of `TSM` and `SAB`, so waiting for `SAB`
implies `TTM` **ran**. Ran is not read; dropping `J2.d` would substitute an inference about payload.

## Procedure (sync: finalize_then_read_before_proceed, forward skip, barrier-gated)

1. **Do not invoke the producer.** [TRANSCRIPTION_TIMING_MODE](../../../TRANSCRIPTION_TIMING_MODE/SKILL.md)
   was invoked exactly once, by
   [sync_edge_engineprofile_to_timingmode_invocation_skill](../sync_edge_engineprofile_to_timingmode_invocation_skill/SKILL.md)
   (E4). Confirm its output is **FINALIZED** — the mode settled and the designation question **answered**,
   including the batch branch's degenerate answer.
2. **Read BY NAME**, directly from the producer's finalized output. Payload: the **mode and the
   designation** — *which emission the record IS*, the emission the claim quantifies over.
3. **Fill slot `J2.d`** in the J2 ledger with this payload, marking it discharged.
4. **Evaluate the whole ledger.**
   - If `J2.a` (E5, `TEP`), `J2.b` (E6, `TAML`), `J2.c` (E7, `SAB`) or `J2.e` (E12, `TSM`) is still
     outstanding → **STOP here.**
   - If and only if all five are discharged → invoke
     [TRANSCRIPT_EVIDENCE_CLAIM](../../../TRANSCRIPT_EVIDENCE_CLAIM/SKILL.md) UNCHANGED, **exactly once**,
     passing all five payloads. Steps 3–4 are one indivisible step.
5. **Do not carry the compare-only report.** The producer also *reports*, compare-only, that the segment
   object has no field for the mode and none for the emission, and it **repairs nothing**. That report is
   not this edge's payload and travels nowhere.

## Guarantee

`finalize_then_read_before_proceed` — **forward skip, barrier-gated.** Payload: the mode and the
designation — which emission the record IS — read by name from the producer's finalized output, an
*answered* question even under the batch branch. **Feeds J2 (5 slots). This caller does not invoke the
consumer on its own arrival.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [TRANSCRIPTION_TIMING_MODE](../../../TRANSCRIPTION_TIMING_MODE/SKILL.md), [TRANSCRIPT_EVIDENCE_CLAIM](../../../TRANSCRIPT_EVIDENCE_CLAIM/SKILL.md)
- reads -> [TRANSCRIPTION_TIMING_MODE](../../../TRANSCRIPTION_TIMING_MODE/SKILL.md)'s finalized mode and designation; guarantee E8 in transcribe_captured_audio_sync.md; join J2 in transcribe_captured_audio_async.md
- writes -> slot **`J2.d`** of the barrier ledger owned by [async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md)
- nextSkill -> [async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md) (barrier evaluation)
- nextInput -> the **J2 ledger** held by [async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md), with slot `J2.d` discharged
- sourceInvocation -> transcribe_captured_audio_invocation.md
- edge -> **E8** `TRANSCRIPTION_TIMING_MODE -> TRANSCRIPT_EVIDENCE_CLAIM` (sync, Lane 1, **forward skip**)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_engineprofile_to_timingmode_invocation_skill](../sync_edge_engineprofile_to_timingmode_invocation_skill/SKILL.md)
- siblingOutEdgeCaller -> [sync_edge_timingmode_to_segmentmodel_invocation_skill](../sync_edge_timingmode_to_segmentmodel_invocation_skill/SKILL.md) (E10, into **J1**)
- consumerInvokedHere -> **only if this caller completes the J2 ledger; never on its own arrival**
- feedsJoin -> **J2** (slot `J2.d` of 5)
- atomicSkillsUnchanged -> true
