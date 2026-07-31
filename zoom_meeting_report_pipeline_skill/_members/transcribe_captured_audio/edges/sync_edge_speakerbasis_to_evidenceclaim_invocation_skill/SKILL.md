---
name: sync_edge_speakerbasis_to_evidenceclaim_invocation_skill
description: "Edge invocation caller for the sync edge E7 SPEAKER_ATTRIBUTION_BASIS -> TRANSCRIPT_EVIDENCE_CLAIM (Lane 1, intra-lane adjacent) — a J2-FEEDING caller. It reads the producer's FINALIZED acoustic-only / externally-bound distinction and [source] requirement BY NAME, fills slot J2.c in the terminal wait-for-all ledger, and then STOPS. Adjacency to the consumer does NOT license invoking it: the consumer starts only when all FIVE slots are discharged. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_speakerbasis_to_evidenceclaim_invocation_skill

Caller skill owning the sync calling behavior of edge **E7** — Lane 1's last internal edge into the terminal
barrier. It does not modify the atomic skills; it discharges `finalize_then_read_before_proceed` and then
holds at the barrier.

## ADJACENCY IS THE TRAP HERE — THIS CALLER STILL MUST NOT INVOKE ITS CONSUMER

**Slot: `J2.c` of the ledger owned by
[async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md).**

This caller's producer is the **immediate Lane 1 predecessor** of the consumer, and it sits at position 8 of
9 in the sequence file's linear extension. Both facts invite the wrong inference:

> *"`SAB` is the last member before the claim, and waiting for `SAB` implies `TEP`, `TTM` and `TSM` have all
> run — so the claim may start now."*

**That inference is refused.** It is true that four of the five producers lie on one lane and are ordered
among themselves, so `SAB` finalizing implies the other three **ran**. **Ran is not read.** And it says
nothing whatever about `TRANSCRIPT_ACCURACY_METRIC_LIMIT`, which is **incomparable with this producer**
(`TAML ∥ SAB`, pair #8) and may still be in flight on Lane 3 at this exact moment. Position in one arbitrary
linear extension is a property of that linearization, not of the structure.

- **Any of the five slots outstanding → STOP.**
- **All five discharged → invoke the consumer exactly once**, passing all five payloads.

## why the read must be of a FINALIZED distinction

An **acoustic-only** label and an **externally-bound** label ground a speaker claim differently, and the
`[source]` requirement attaches only to one of them. **A partially settled distinction would let the claim
inherit a grounding that was never established.**

And there is **no other route**. The producer's own measured finding is that there is **no slot in the
segment schema** for what it produces (`unrecordable-as-schematized`) — so this payload reaches the claim by
**this edge and no other**, and nothing downstream could reconstruct it. The producer states the reciprocal:
*"This skill supplies the distinction. It does not state the claim."*

**One bound of the claim's form has no producer inside this composite at all**: the channel `C` slot, whose
owner `CAPTURE_CHANNEL_ORIGIN` is a non-member held at ManualReview. That absence is **not** this caller's
to fill; the consumer's own step 8 handles it — *"write the absence where the bound would have stood."*

## Procedure (sync: finalize_then_read_before_proceed, barrier-gated)

1. **Do not invoke the producer.**
   [SPEAKER_ATTRIBUTION_BASIS](../../../SPEAKER_ATTRIBUTION_BASIS/SKILL.md) was invoked exactly once, by
   [sync_edge_segmentmodel_to_speakerbasis_invocation_skill](../sync_edge_segmentmodel_to_speakerbasis_invocation_skill/SKILL.md)
   (E11). Confirm its output is **FINALIZED** — its per-label claims attached across the whole label set and
   its floor recorded.
2. **Read the distinction BY NAME.** Payload: the **acoustic-only / externally-bound distinction** together
   with the **`[source]` requirement**, as the second claim's constituent.
3. **Fill slot `J2.c`** in the J2 ledger with this payload, marking it discharged.
4. **Evaluate the whole ledger.**
   - If `J2.a` (E5, `TEP`), `J2.b` (E6, `TAML`), `J2.d` (E8, `TTM`) or `J2.e` (E12, `TSM`) is still
     outstanding → **STOP here.** In particular, do **not** treat this producer's position as the composite's
     penultimate member as evidence that `J2.b` is discharged.
   - If and only if all five are discharged → invoke
     [TRANSCRIPT_EVIDENCE_CLAIM](../../../TRANSCRIPT_EVIDENCE_CLAIM/SKILL.md) UNCHANGED, **exactly once**,
     passing all five payloads. Steps 3–4 are one indivisible step.

## Guarantee

`finalize_then_read_before_proceed` — **barrier-gated despite adjacency.** Payload: the acoustic-only /
externally-bound distinction and the `[source]` requirement, read by name from the producer's finalized
output, by this edge and no other route. **Feeds J2 (5 slots). This caller does not invoke the consumer on
its own arrival.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [SPEAKER_ATTRIBUTION_BASIS](../../../SPEAKER_ATTRIBUTION_BASIS/SKILL.md), [TRANSCRIPT_EVIDENCE_CLAIM](../../../TRANSCRIPT_EVIDENCE_CLAIM/SKILL.md)
- reads -> [SPEAKER_ATTRIBUTION_BASIS](../../../SPEAKER_ATTRIBUTION_BASIS/SKILL.md)'s finalized distinction; guarantee E7 in transcribe_captured_audio_sync.md; join J2 in transcribe_captured_audio_async.md
- writes -> slot **`J2.c`** of the barrier ledger owned by [async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md)
- nextSkill -> [async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md) (barrier evaluation)
- nextInput -> the **J2 ledger** held by [async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md), with slot `J2.c` discharged
- sourceInvocation -> transcribe_captured_audio_invocation.md
- edge -> **E7** `SPEAKER_ATTRIBUTION_BASIS -> TRANSCRIPT_EVIDENCE_CLAIM` (sync, Lane 1, adjacent)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_segmentmodel_to_speakerbasis_invocation_skill](../sync_edge_segmentmodel_to_speakerbasis_invocation_skill/SKILL.md)
- consumerInvokedHere -> **only if this caller completes the J2 ledger; never on its own arrival, and never on adjacency**
- feedsJoin -> **J2** (slot `J2.c` of 5)
- atomicSkillsUnchanged -> true
