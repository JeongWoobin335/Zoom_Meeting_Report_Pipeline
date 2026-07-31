---
name: sync_edge_transcript_to_judgment_invocation_skill
description: "Edge invocation caller for sync edge E8, transcribe_captured_audio -> judge_transcript_purpose (positions 4 -> 5, spine, span 1). Reads the SEALED <artifact_id>.json with its stated evidentiary ceiling — the .json, NEVER the lossy .md — and only then invokes judge_transcript_purpose. The json/md discrimination is part of this guarantee and may not be weakened to 'the transcript'. Calls both composites UNCHANGED."
---

# sync_edge_transcript_to_judgment_invocation_skill

Caller skill owning the sync calling behavior of edge **E8** — positions **4 → 5**, spine, span 1. It does
not modify either composite; it sequences them and preserves `finalize_then_read_before_proceed`.

## THE `.json`, NEVER THE `.md` — this is part of the guarantee, not a formatting preference

Both sides say it. The producer: *"`<artifact_id>.json` — **what 통합 스킬 4 reads** … **Hand the `.json`
forward, never the `.md`.**"* The consumer: *"the `.json` artifact, not the lossy `.md`. **It is the only
material this stage reads.**"*

The `.md` *"drops the profile, the gate record and the confidence signals."* **Handing it over would
silently lower what the consumer can read** — the consumer would judge a transcript whose evidentiary
ceiling it cannot see, and nothing would announce the loss.

***NO LATER STEP MAY WEAKEN THIS TO "the transcript."*** The out-dir holds both files; only one of them is
this edge's payload.

## E8 and E9 are TWO guarantees over ONE artifact

[sync_edge_transcript_to_compose_invocation_skill](../sync_edge_transcript_to_compose_invocation_skill/SKILL.md)
(E9) reads the **same sealed artifact** for a **distinct payload** — the citable unit set and its per-segment
time ranges. **E8 carries it as the material to be JUDGED; E9 carries it as the units a claim can POINT AT.
Neither substitutes for the other and they are not merged.** This caller performs the single invocation of
position 4's consumer; E9 re-reads position 4's finalized artifact **without re-invoking position 4**.

## Procedure (sync: finalize_then_read_before_proceed)

1. **Do not invoke the producer.** `transcribe_captured_audio` was invoked exactly once by
   [sync_edge_capture_to_transcript_invocation_skill](../sync_edge_capture_to_transcript_invocation_skill/SKILL.md)
   (E6). Confirm instead that recognition has finished and the artifact is **SEALED and CLOSED** into the
   out-dir (default `<skill>/_transcripts`, or `--out-dir`). **The background recognition wait stays inside
   position 4; this caller does not hold it.**
2. **Read the sealed `<artifact_id>.json`** — the artifact envelope with its role-fixed identifier, its
   origin / consent / redaction representation, the engine-profile attribution tuple, the pre-recognition
   gate record, the per-segment grain, the speaker-attribution basis, and **its stated evidentiary
   ceiling**. **Confirm the file you are handing on is the `.json`.** The sibling `<artifact_id>.md` is
   emitted beside it and **is not the payload.**
3. **Only then invoke [judge_transcript_purpose](../../../judge_transcript_purpose/SKILL.md) UNCHANGED,
   exactly once**, passing that `.json` path as the only material it reads.
4. **Its refusals stay live.** The **partial-coverage decline** and the four separately named decline causes
   are the consumer's own; **this caller inserts no stop and removes none**, and a decline is a valid
   finalized outcome, not a failure.

## Bounds this caller holds

- **It does not raise the transcript's ceiling**, re-derive the artifact, or summarize any speaker's
  remarks.
- **It does not judge**, does not pre-select a kind, and does not decide anything the consumer decides.
- **A decline reaches the operator as a QUESTION and stays one.** This caller does not convert it into a
  BLOCK.

## Guarantee

`finalize_then_read_before_proceed`, **with the `.json`/`.md` discrimination inside it.** Payload: the
sealed `<artifact_id>.json` transcript artifact with its stated evidentiary ceiling. **Producer not invoked
here; consumer invoked here** (position 5 has in-degree 1 — no barrier, direct invocation).

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [transcribe_captured_audio](../../../transcribe_captured_audio/SKILL.md), [judge_transcript_purpose](../../../judge_transcript_purpose/SKILL.md)
- reads -> [transcribe_captured_audio](../../../transcribe_captured_audio/SKILL.md)'s sealed `<artifact_id>.json`; guarantee **E8** in zoom_meeting_report_pipeline_sync.md; payload **E8** in zoom_meeting_report_pipeline_edge.md
- writes -> the single invocation of [judge_transcript_purpose](../../../judge_transcript_purpose/SKILL.md)
- nextSkill -> [sync_edge_transcript_to_compose_invocation_skill](../sync_edge_transcript_to_compose_invocation_skill/SKILL.md)
- nextInput -> the same sealed `<artifact_id>.json`, read for E9's distinct payload
- sourceInvocation -> zoom_meeting_report_pipeline_invocation.md
- edge -> **E8** `transcribe_captured_audio -> judge_transcript_purpose` (sync, spine, 4 -> 5, span 1)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_capture_to_transcript_invocation_skill](../sync_edge_capture_to_transcript_invocation_skill/SKILL.md)
- consumerInvokedHere -> true (in-degree 1; no barrier)
- siblingGuaranteeOverSameArtifact -> [sync_edge_transcript_to_compose_invocation_skill](../sync_edge_transcript_to_compose_invocation_skill/SKILL.md) (E9 — **not merged**)
- feedsJoin -> none
- memberSkillsUnchanged -> true
