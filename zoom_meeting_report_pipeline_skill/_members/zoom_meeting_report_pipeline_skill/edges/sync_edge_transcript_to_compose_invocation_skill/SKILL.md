---
name: sync_edge_transcript_to_compose_invocation_skill
description: "Edge invocation caller for sync edge E9, transcribe_captured_audio -> compose_report_content (positions 4 -> 6, forward shortcut, span 2). Reads the SAME sealed artifact E8 read, for a DISTINCT payload: the artifact_id / segment_id / ev_ handles AND the per-segment TIME RANGES that become the reader-facing timestamps. Discharges and STOPS — the E7 caller invokes position 6. Calls both composites UNCHANGED."
---

# sync_edge_transcript_to_compose_invocation_skill

Caller skill owning the sync calling behavior of edge **E9** — positions **4 → 6**, forward shortcut, span
2. It does not modify either composite; it sequences them and preserves
`finalize_then_read_before_proceed`.

## ONE ARTIFACT, A SECOND PAYLOAD — and it is not E8's

[sync_edge_transcript_to_judgment_invocation_skill](../sync_edge_transcript_to_judgment_invocation_skill/SKILL.md)
(E8) carries the sealed artifact **as the material to be judged**. This caller carries it **as the CITABLE
UNIT SET**:

- the `artifact_id`, the per-segment `segment_id` and the `ev_` handles — which stay in the composition
  record, where the link is machine-checkable;
- **the per-segment TIME RANGES**, which become the reader-facing timestamps.

The consumer states the use: *"the transcript artifact carries a time range per segment, so a claim's ground
is written as **the time a reader can actually go to** — `00:34`, `01:12` — and **never as the unit id**."*

***Two guarantees over one artifact. Neither substitutes for the other and they are not merged.***

## POSITION IS NOT SATISFACTION — the shortcut is a real read

Position 5 ran between position 4 and position 6. **That guarantees only that position 4 ran; *ran* is not
*was read*.** The judgment document does not carry the segment time ranges, and the consumer says of both
its boundary artifacts that **neither is re-derived** there. **This caller reads position 4's finalized
artifact DIRECTLY, past position 5, and never a relayed copy.**

**It does not re-invoke position 4.** That composite was invoked exactly once by the E6 caller.

## this caller DISCHARGES AND STOPS

Position 6 has **in-degree 3** — E7 (from 3), E9 (from 4), E10 (from 5) — and must be invoked **exactly
once**. Its three producers are **totally ordered among themselves** (positions 3 < 4 < 5 along the spine),
so the fan-in is **join-SHAPED, not join-BEHAVED**: `independentGroups` is NONE, no fan-in draws from two
different groups, and the wait-for-all is discharged **by the order**. **No barrier, no ledger, no slot.**

**[sync_edge_capture_to_compose_invocation_skill](../sync_edge_capture_to_compose_invocation_skill/SKILL.md)
(E7) is the statically designated invoker** — its span-3 read past positions 4 and 5 is the one that must
land immediately before composing begins. **This caller discharges and stops.** Discharge-and-stop weakens
nothing: the content of this guarantee is that position 4's artifact is finalized and read before position 6
begins, which is fully accomplished.

## Procedure (sync: finalize_then_read_before_proceed)

1. **Do not invoke the producer.** Confirm the `<artifact_id>.json` is still **SEALED and READABLE** at
   position 6's time.
2. **Read the citable unit set**: `artifact_id`, per-segment `segment_id`, the `ev_` handles, and **the
   per-segment start/end time ranges**.
3. **Discharge and STOP.** Hand the artifact path and the unit set to
   [sync_edge_capture_to_compose_invocation_skill](../sync_edge_capture_to_compose_invocation_skill/SKILL.md),
   which invokes position 6. **Do not invoke position 6 here.**

## Bounds this caller holds

- **It does not raise the transcript's ceiling.** The artifact says of itself *"not a record of what was
  said"*, and its confidence signals *"do not separate a confident correct line from a confident fabricated
  one."* Carrying it forward does not upgrade it.
- **It does not compose, does not summarize a speaker's remarks, and writes no sentence of the report.**
- **It does not rewrite a handle as a timestamp or a timestamp as a handle.** The notation rule is the
  consumer's; this caller carries both and decides neither.
- **Consent linkage and the redaction decision are position 6's BLOCKING questions**, asked there. **The
  redaction decision cannot honestly be answered before the meeting happened, and this caller does not
  front-load it.**

## Guarantee

`finalize_then_read_before_proceed`. Payload: the sealed artifact read as the **citable unit set** —
`artifact_id` / `segment_id` / `ev_` handles **plus the per-segment time ranges**. **Producer not invoked
here; consumer not invoked here.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [transcribe_captured_audio](../../../transcribe_captured_audio/SKILL.md), [compose_report_content](../../../compose_report_content/SKILL.md)
- reads -> [transcribe_captured_audio](../../../transcribe_captured_audio/SKILL.md)'s sealed `<artifact_id>.json`, directly and past position 5; guarantee **E9** in zoom_meeting_report_pipeline_sync.md; payload **E9** in zoom_meeting_report_pipeline_edge.md
- writes -> the citable unit set, handed to [sync_edge_capture_to_compose_invocation_skill](../sync_edge_capture_to_compose_invocation_skill/SKILL.md)
- nextSkill -> [sync_edge_judgment_to_compose_invocation_skill](../sync_edge_judgment_to_compose_invocation_skill/SKILL.md)
- nextInput -> [judge_transcript_purpose](../../../judge_transcript_purpose/SKILL.md)'s finalized judgment document
- sourceInvocation -> zoom_meeting_report_pipeline_invocation.md
- edge -> **E9** `transcribe_captured_audio -> compose_report_content` (sync, shortcut, 4 -> 6, span 2)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_capture_to_transcript_invocation_skill](../sync_edge_capture_to_transcript_invocation_skill/SKILL.md)
- consumerInvokedHere -> false (discharge-and-stop)
- consumerInvokedBy -> [sync_edge_capture_to_compose_invocation_skill](../sync_edge_capture_to_compose_invocation_skill/SKILL.md)
- siblingGuaranteeOverSameArtifact -> [sync_edge_transcript_to_judgment_invocation_skill](../sync_edge_transcript_to_judgment_invocation_skill/SKILL.md) (E8 — **not merged**)
- feedsJoin -> none (join-SHAPED, not join-BEHAVED; no barrier, no ledger)
- memberSkillsUnchanged -> true
