---
name: sync_edge_segmentmodel_to_speakerbasis_invocation_skill
description: "Edge invocation caller for the sync edge E11 TRANSCRIPT_SEGMENT_MODEL -> SPEAKER_ATTRIBUTION_BASIS (Lane 1, intra-lane adjacent). Reads the producer's FINALIZED per-utterance unit — the CLOSED label set the consumer's every-label quantification and floor count depend on — and only then invokes the consumer. Not a join-feeding caller: the consumer has in-degree 1. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_segmentmodel_to_speakerbasis_invocation_skill

Caller skill owning the sync calling behavior of edge **E11** — Lane 1's continuation past join **J1**. It
does not modify the atomic skills; it sequences them and preserves `finalize_then_read_before_proceed`.

## this is NOT a join-feeding caller

`SPEAKER_ATTRIBUTION_BASIS` has **in-degree 1**. E11 is its only inbound edge, so **this caller invokes its
own consumer directly.** No barrier applies here.

**The producer is not invoked here.** [TRANSCRIPT_SEGMENT_MODEL](../../../TRANSCRIPT_SEGMENT_MODEL/SKILL.md)
was invoked **exactly once, at the J1 barrier** — by whichever of
[sync_edge_artifact_to_segmentmodel_invocation_skill](../sync_edge_artifact_to_segmentmodel_invocation_skill/SKILL.md)
(E9) or
[sync_edge_timingmode_to_segmentmodel_invocation_skill](../sync_edge_timingmode_to_segmentmodel_invocation_skill/SKILL.md)
(E10) completed the ledger owned by
[async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md).
**Which of the two it was is not determined in advance and does not matter here** — what matters is that the
barrier released, so the producer ran with both the envelope and the designated emission in hand.

## why the read must be of a FINALIZED label set — the consumer's floor is a COUNT

The consumer's unit of operation is a **label**, and every one of its per-label steps presupposes the set:
step 4 attaches one of the two claims *"to every label"*, step 5 writes the outside source *"into the record
that carries the label"*, step 6 records *"the label set"* as a **floor**.

**"Every label" and "the label set" are quantified over a set that must be CLOSED before the quantification
means anything.** A basis attached to some of the labels is **not a partially correct result** — it is a
floor recorded against the wrong denominator, and the record would not show which.

**No cycle, nothing owed back.** The inverse `SAB → TSM` was tested and failed: the consumer *"repairs
nothing"*, proposes no basis field, and its own measured finding is that **there is no slot in that schema**
for what it produces (`unrecordable-as-schematized`).

## Procedure (sync: finalize_then_read_before_proceed)

1. **Do not invoke the producer.** Confirm instead that
   [TRANSCRIPT_SEGMENT_MODEL](../../../TRANSCRIPT_SEGMENT_MODEL/SKILL.md) was released by the **J1 barrier**
   and that its per-utterance unit is **FINALIZED** — the grain cut, the label set **closed**, `segment_id`
   handles stable against the fixed `artifact_id`.
2. **Read that finalized label set.** Payload: the **per-utterance unit** carrying
   `speaker: { speaker_id, display_name, role }` on a stable `segment_id` — *the label set each of whose
   members needs a basis*.
3. **Only then** invoke the consumer
   [SPEAKER_ATTRIBUTION_BASIS](../../../SPEAKER_ATTRIBUTION_BASIS/SKILL.md) UNCHANGED, **exactly once**,
   passing the closed label set. It attaches a claim to **every** label and records the label set as a
   floor.
4. **Invoke it on its merits.** The operator's deferral of speaker diarization is a project **schedule
   fact** recorded in the run record; it is a `core/` matter and is **not** a statement about what this
   identity contains. This member is admitted and edged on its own merits and is invoked here UNCHANGED.
5. Hand the consumer's finalized distinction to
   [sync_edge_speakerbasis_to_evidenceclaim_invocation_skill](../sync_edge_speakerbasis_to_evidenceclaim_invocation_skill/SKILL.md)
   (E7), which fills slot `J2.c`. Do not re-invoke the consumer there.

## Guarantee

`finalize_then_read_before_proceed`. Payload: the per-utterance unit carrying
`speaker: { speaker_id, display_name, role }` on a stable `segment_id` — a **closed** label set, because the
consumer's floor is a count. Intra-lane and adjacent (Lane 1). Consumer in-degree 1 — **no barrier, direct
invocation.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [TRANSCRIPT_SEGMENT_MODEL](../../../TRANSCRIPT_SEGMENT_MODEL/SKILL.md), [SPEAKER_ATTRIBUTION_BASIS](../../../SPEAKER_ATTRIBUTION_BASIS/SKILL.md)
- reads -> [TRANSCRIPT_SEGMENT_MODEL](../../../TRANSCRIPT_SEGMENT_MODEL/SKILL.md)'s finalized per-utterance unit; guarantee E11 in transcribe_captured_audio_sync.md; payload E11 in transcribe_captured_audio_edge.md
- writes -> the single invocation of [SPEAKER_ATTRIBUTION_BASIS](../../../SPEAKER_ATTRIBUTION_BASIS/SKILL.md), carrying the closed label set
- nextSkill -> [sync_edge_speakerbasis_to_evidenceclaim_invocation_skill](../sync_edge_speakerbasis_to_evidenceclaim_invocation_skill/SKILL.md)
- nextInput -> [SPEAKER_ATTRIBUTION_BASIS](../../../SPEAKER_ATTRIBUTION_BASIS/SKILL.md)'s finalized acoustic-only / externally-bound distinction and `[source]` requirement
- sourceInvocation -> transcribe_captured_audio_invocation.md
- edge -> **E11** `TRANSCRIPT_SEGMENT_MODEL -> SPEAKER_ATTRIBUTION_BASIS` (sync, Lane 1, adjacent)
- producerInvokedHere -> false
- producerInvokedBy -> the caller that completed the **J1** ledger — [sync_edge_artifact_to_segmentmodel_invocation_skill](../sync_edge_artifact_to_segmentmodel_invocation_skill/SKILL.md) or [sync_edge_timingmode_to_segmentmodel_invocation_skill](../sync_edge_timingmode_to_segmentmodel_invocation_skill/SKILL.md), not fixed in advance
- consumerInvokedHere -> true (in-degree 1; no barrier)
- feedsJoin -> none
- atomicSkillsUnchanged -> true
