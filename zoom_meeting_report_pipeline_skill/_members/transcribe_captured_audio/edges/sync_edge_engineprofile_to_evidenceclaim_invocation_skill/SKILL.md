---
name: sync_edge_engineprofile_to_evidenceclaim_invocation_skill
description: "Edge invocation caller for the sync edge E5 TRANSCRIPTION_ENGINE_PROFILE -> TRANSCRIPT_EVIDENCE_CLAIM (Lane 1 FORWARD SKIP) — a J2-FEEDING caller. It reads the producer's FINALIZED engine-at-settings bound BY NAME, fills slot J2.a in the terminal wait-for-all ledger, and then STOPS. It MUST NOT invoke TRANSCRIPT_EVIDENCE_CLAIM on its own arrival: the consumer starts only when all FIVE slots are discharged. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_engineprofile_to_evidenceclaim_invocation_skill

Caller skill owning the sync calling behavior of edge **E5** — an intra-lane **forward skip** into the
composite's **terminal barrier J2**. It does not modify the atomic skills; it discharges
`finalize_then_read_before_proceed` and then holds at the barrier.

## THIS CALLER FEEDS A REAL WAIT-FOR-ALL JOIN AND MUST NOT INVOKE ITS CONSUMER

**Slot: `J2.a` of the ledger owned by
[async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md).**

[TRANSCRIPT_EVIDENCE_CLAIM](../../../TRANSCRIPT_EVIDENCE_CLAIM/SKILL.md) has **in-degree 5** and is
**join-BEHAVED**: three of its ten producer pairs are incomparable, every one of them involving
`TRANSCRIPT_ACCURACY_METRIC_LIMIT`, which therefore cannot share a lane with three of its four fellow
producers under **any** minimum chain cover. The consumer begins only after **all five** producers have
finalized.

**So this caller does not invoke the consumer on its own arrival.** It fills its slot and evaluates the
ledger:

- **Any of the five slots outstanding → STOP.** Do not invoke, do not partially start, do not hand this
  bound to another producer to carry forward.
- **All five discharged → invoke the consumer exactly once**, passing all five payloads.

Whether this caller is the one that releases the barrier is **not decidable in advance** — it depends on
lane arrival order, and `TAML` (Lane 3) may finalize before or after `SAB` (Lane 1). **Arrival is not the
trigger. Completeness is.**

## the skip is the point — position is NOT satisfaction

Several members run between this producer and this consumer in the recorded order. **Being ordered after
the producer is not the same as having read the producer's finalized output**, and the intervening members
do **not** carry this bound forward on the consumer's behalf. The consumer's own step 3 forbids computing
it:

> *"Gather the bounds in force BY NAME. Compute none of them."*

The producer states the reciprocal: *"This skill supplies the engine bound. It does not state the claim."*
So the bound must be **read**, and read **finalized**, at the consumer. This caller performs that read
explicitly and never substitutes sequence position for it.

**This slot may not be dropped as "implied".** `TEP` is an ancestor of `TTM`, `TSM` and `SAB`, so waiting
for `SAB` does imply `TEP` **ran** — and that implication is **not a discharge of the read**. Dropping
`J2.a` would substitute an inference about *payload* for a read, and payload is not inferable here.

## Procedure (sync: finalize_then_read_before_proceed, forward skip, barrier-gated)

1. **Do not invoke the producer.**
   [TRANSCRIPTION_ENGINE_PROFILE](../../../TRANSCRIPTION_ENGINE_PROFILE/SKILL.md) was invoked exactly once,
   by
   [sync_edge_vad_to_engineprofile_invocation_skill](../sync_edge_vad_to_engineprofile_invocation_skill/SKILL.md)
   (E2). Confirm its output is **FINALIZED**.
2. **Read the bound BY NAME**, directly from the producer's finalized output — not from whatever an
   intervening member last carried. Payload: the ***engine E at settings S* bound**, as **one named slot of
   the claim's fixed form**.
3. **Fill slot `J2.a`** in the J2 ledger with this payload, marking it discharged.
4. **Evaluate the whole ledger.**
   - If `J2.b` (E6, `TAML`), `J2.c` (E7, `SAB`), `J2.d` (E8, `TTM`) or `J2.e` (E12, `TSM`) is still
     outstanding → **STOP here.**
   - If and only if all five are discharged → invoke
     [TRANSCRIPT_EVIDENCE_CLAIM](../../../TRANSCRIPT_EVIDENCE_CLAIM/SKILL.md) UNCHANGED, **exactly once**,
     passing all five payloads. Steps 3–4 are one indivisible step, so the consumer is invoked once.
5. **Do not supply what this edge does not carry.** `ZTA → TEC` was tested and rejected — the claim's fixed
   form names interval, channel, engine-at-settings and the defeater, no artifact identifier — and the
   channel bound's owner is a non-member held at ManualReview, handled by the consumer's own step 8:
   *"write the absence where the bound would have stood."*

## Guarantee

`finalize_then_read_before_proceed` — **forward skip, barrier-gated.** Payload: the *engine E at settings S*
bound, read by name from the producer's finalized output. **Feeds J2 (5 slots). This caller does not invoke
the consumer on its own arrival.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [TRANSCRIPTION_ENGINE_PROFILE](../../../TRANSCRIPTION_ENGINE_PROFILE/SKILL.md), [TRANSCRIPT_EVIDENCE_CLAIM](../../../TRANSCRIPT_EVIDENCE_CLAIM/SKILL.md)
- reads -> [TRANSCRIPTION_ENGINE_PROFILE](../../../TRANSCRIPTION_ENGINE_PROFILE/SKILL.md)'s finalized engine bound; guarantee E5 in transcribe_captured_audio_sync.md; join J2 in transcribe_captured_audio_async.md
- writes -> slot **`J2.a`** of the barrier ledger owned by [async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md)
- nextSkill -> [async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md) (barrier evaluation)
- nextInput -> the **J2 ledger** held by [async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md), with slot `J2.a` discharged
- sourceInvocation -> transcribe_captured_audio_invocation.md
- edge -> **E5** `TRANSCRIPTION_ENGINE_PROFILE -> TRANSCRIPT_EVIDENCE_CLAIM` (sync, Lane 1, **forward skip**)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_vad_to_engineprofile_invocation_skill](../sync_edge_vad_to_engineprofile_invocation_skill/SKILL.md)
- consumerInvokedHere -> **only if this caller completes the J2 ledger; never on its own arrival**
- feedsJoin -> **J2** (slot `J2.a` of 5)
- atomicSkillsUnchanged -> true
