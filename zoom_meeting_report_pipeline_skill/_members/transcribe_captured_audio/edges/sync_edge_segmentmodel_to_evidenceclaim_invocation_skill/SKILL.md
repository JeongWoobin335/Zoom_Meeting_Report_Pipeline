---
name: sync_edge_segmentmodel_to_evidenceclaim_invocation_skill
description: "Edge invocation caller for the sync edge E12 TRANSCRIPT_SEGMENT_MODEL -> TRANSCRIPT_EVIDENCE_CLAIM (Lane 1 FORWARD SKIP) — a J2-FEEDING caller. It reads the producer's FINALIZED citable unit — the one slot of the claim's form with a producer inside this composite — fills slot J2.e in the terminal wait-for-all ledger, and then STOPS. It MUST NOT invoke TRANSCRIPT_EVIDENCE_CLAIM on its own arrival: the consumer starts only when all FIVE slots are discharged. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_segmentmodel_to_evidenceclaim_invocation_skill

Caller skill owning the sync calling behavior of edge **E12** — an intra-lane **forward skip** into the
terminal barrier **J2**, and the **fifth** inbound edge at the claim, of a different kind from the four
bounds. It does not modify the atomic skills; it discharges `finalize_then_read_before_proceed` and then
holds at the barrier.

This is one of `TRANSCRIPT_SEGMENT_MODEL`'s **two** out-edge callers. The other is
[sync_edge_segmentmodel_to_speakerbasis_invocation_skill](../sync_edge_segmentmodel_to_speakerbasis_invocation_skill/SKILL.md)
(E11), which continues Lane 1. Same producer, one invocation, two distinct payloads — *"naming a bound is
not containing it."*

## THIS CALLER FEEDS A REAL WAIT-FOR-ALL JOIN AND MUST NOT INVOKE ITS CONSUMER

**Slot: `J2.e` of the ledger owned by
[async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md).**

- **Any of the five slots outstanding → STOP.**
- **All five discharged → invoke the consumer exactly once**, passing all five payloads.

**Arrival is not the trigger. Completeness is.** This producer is **incomparable with
`TRANSCRIPT_ACCURACY_METRIC_LIMIT`** (`TAML ∥ TSM`, pair #7) — and that pair is not a mere absence: the edge
file records `TAML → TSM` as **explicitly refused**, a per-segment instrument standing in for the bound
being one of the two substitutions that member refuses. So Lane 3 may well still be in flight here, and
nothing about this producer's completion says otherwise.

## not a bound — the UNIT the claim attaches to and points at

The four bounds (E5, E6, E7, E8) tell the claim what it may not overreach. **This edge carries something
else**: the citable unit itself.

The claim's form is *"the model's hypothesis for the audio in interval [t₀, t₁]"* and its second use point is
*"at every point a line is copied out of the transcript"* — **a line and an interval are exactly this unit's
`text` and `start_ms`/`end_ms`.** The consumer's own worked instance records that after its step 8 is
applied **every slot of the claim but the interval is an absence** — the interval being **the one slot with
a producer inside this composite**, and that producer is this member.

**So this is the single edge that puts anything positive in the claim's form.** It is nonetheless one slot
of five and is not substitutable for any bound, and none of the bounds is substitutable for it.

## the skip is the point — position is NOT satisfaction

Members run between this producer and this consumer, and they do not carry this unit forward on the
consumer's behalf. The consumer's step 3 — *"Gather the bounds in force BY NAME. Compute none of them"* —
means the unit must be **read**, and read **finalized**, at the consumer. **This slot may not be dropped as
"implied" by `SAB` having finalized**; `TSM` being an ancestor of `SAB` means `TSM` **ran**, and ran is not
read.

## Procedure (sync: finalize_then_read_before_proceed, forward skip, barrier-gated)

1. **Do not invoke the producer.** [TRANSCRIPT_SEGMENT_MODEL](../../../TRANSCRIPT_SEGMENT_MODEL/SKILL.md)
   was invoked **exactly once, at the J1 barrier**, by whichever of the two J1-feeding callers completed
   that ledger. Confirm its per-utterance unit is **FINALIZED** — the grain cut against a fixed
   `artifact_id`, with `source_offsets` carried back to the one designated raw.
2. **Read the unit BY NAME**, directly from the producer's finalized output. Payload: the **citable unit
   itself** — one utterance, its `text`, its stable handle and its interval `start_ms`/`end_ms` — the thing
   the claim attaches to and points at.
3. **Fill slot `J2.e`** in the J2 ledger with this payload, marking it discharged.
4. **Evaluate the whole ledger.**
   - If `J2.a` (E5, `TEP`), `J2.b` (E6, `TAML`), `J2.c` (E7, `SAB`) or `J2.d` (E8, `TTM`) is still
     outstanding → **STOP here.**
   - If and only if all five are discharged → invoke
     [TRANSCRIPT_EVIDENCE_CLAIM](../../../TRANSCRIPT_EVIDENCE_CLAIM/SKILL.md) UNCHANGED, **exactly once**,
     passing all five payloads. Steps 3–4 are one indivisible step.
5. **Do not close hop 2.** The citation's second hop is across the fence in both pre-existing members' own
   words — *"does not reach back"*, *"record the gap. Do not close it."* Its absence is the boundary
   working, not a missing edge, and this caller does not repair it.

## Guarantee

`finalize_then_read_before_proceed` — **forward skip, barrier-gated.** Payload: the citable unit — one
utterance, its `text`, its stable handle and its `start_ms`/`end_ms` interval — the one slot of the claim's
form with a producer inside this composite. **Feeds J2 (5 slots). This caller does not invoke the consumer
on its own arrival.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [TRANSCRIPT_SEGMENT_MODEL](../../../TRANSCRIPT_SEGMENT_MODEL/SKILL.md), [TRANSCRIPT_EVIDENCE_CLAIM](../../../TRANSCRIPT_EVIDENCE_CLAIM/SKILL.md)
- reads -> [TRANSCRIPT_SEGMENT_MODEL](../../../TRANSCRIPT_SEGMENT_MODEL/SKILL.md)'s finalized citable unit; guarantee E12 in transcribe_captured_audio_sync.md; join J2 in transcribe_captured_audio_async.md
- writes -> slot **`J2.e`** of the barrier ledger owned by [async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md)
- nextSkill -> [async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md) (barrier evaluation)
- nextInput -> the **J2 ledger** held by [async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md), with slot `J2.e` discharged
- sourceInvocation -> transcribe_captured_audio_invocation.md
- edge -> **E12** `TRANSCRIPT_SEGMENT_MODEL -> TRANSCRIPT_EVIDENCE_CLAIM` (sync, Lane 1, **forward skip**)
- producerInvokedHere -> false
- producerInvokedBy -> the caller that completed the **J1** ledger — [sync_edge_artifact_to_segmentmodel_invocation_skill](../sync_edge_artifact_to_segmentmodel_invocation_skill/SKILL.md) or [sync_edge_timingmode_to_segmentmodel_invocation_skill](../sync_edge_timingmode_to_segmentmodel_invocation_skill/SKILL.md), not fixed in advance
- siblingOutEdgeCaller -> [sync_edge_segmentmodel_to_speakerbasis_invocation_skill](../sync_edge_segmentmodel_to_speakerbasis_invocation_skill/SKILL.md) (E11, continues Lane 1)
- consumerInvokedHere -> **only if this caller completes the J2 ledger; never on its own arrival**
- feedsJoin -> **J2** (slot `J2.e` of 5)
- atomicSkillsUnchanged -> true
