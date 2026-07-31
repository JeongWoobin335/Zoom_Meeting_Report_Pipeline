---
name: sync_edge_locality_to_vad_invocation_skill
description: "Edge invocation caller for the sync edge E1 AUDIO_PROCESSING_LOCALITY -> VOICE_ACTIVITY_DETECTION_STAGE (Lane 1, intra-lane adjacent). Invokes the producer to finalize the settled posture value, reads it, and only then invokes the consumer — which records its gate INSIDE whichever posture is in force. Not a join-feeding caller: the consumer has in-degree 1, so this caller invokes it directly. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_locality_to_vad_invocation_skill

Caller skill owning the sync calling behavior of edge **E1** — the head of **Lane 1
`recognition-and-grain`**, the composite's spine. It does not modify the atomic skills; it sequences them
and preserves `finalize_then_read_before_proceed`.

**This caller is the entry of Lane 1**, dispatched by
[async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md)
at fan-out **F0**. It invokes `AUDIO_PROCESSING_LOCALITY`, which has in-degree 0 and is reached by no other
caller.

## this is NOT a join-feeding caller

`VOICE_ACTIVITY_DETECTION_STAGE` has **in-degree 1**. E1 is its only inbound edge, so there is no barrier
here and none is imported: **this caller invokes its own consumer directly, on the strength of its own
single discharged read.** That is the difference between this caller and the seven that feed J1 or J2 —
those may not invoke on their own arrival; this one may, because its arrival IS the whole of the consumer's
inbound requirement.

Lane 2 (`ZOOM_TRANSCRIPT_ARTIFACT`) may be in flight concurrently. That changes nothing here: `ZTA ∥ APL`
and `ZTA ∥ VAD` mean neither consumes the other's output, so no coordination is owed across the lane
boundary at this edge.

## why the read must be of a FINALIZED posture

`unsettled` is one of the posture's **admitted values**, and it is not the same as "not yet decided". A gate
recorded against a posture still in motion would be a gate recorded inside no posture at all. The consumer's
own use point is *"after the audio-processing posture is settled and before any recognizer runs"*, and the
gate *"operates **inside** whichever posture is in force"*; the producer states the reciprocal — it
*"settles the posture that gate will operate **inside**, and describes nothing of the gate."*

The posture is a value the gate's record **presupposes and does not produce**, so there is nothing the
consumer could recompute if it read early.

## Procedure (sync: finalize_then_read_before_proceed)

1. Invoke the producer [AUDIO_PROCESSING_LOCALITY](../../../AUDIO_PROCESSING_LOCALITY/SKILL.md) UNCHANGED,
   exactly once. Let it **finalize** the posture. Finalized means the value is settled to one of
   `local runtime` / `hosted API` / `Zoom cloud transcript` / `unsettled` — including `unsettled` as a
   *settled* answer — with its obligations stated in their own tense and settled **in-band with the
   capture**.
2. **Read that finalized value.** Payload: the settled posture value together with the obligations that come
   with it. A posture still in motion is not finalized and may not be read past.
3. **Only then** invoke the consumer
   [VOICE_ACTIVITY_DETECTION_STAGE](../../../VOICE_ACTIVITY_DETECTION_STAGE/SKILL.md) UNCHANGED, exactly
   once, passing the posture and its obligations. The consumer records its gate inside that posture.
4. Hand the consumer's finalized gate record to
   [sync_edge_vad_to_engineprofile_invocation_skill](../sync_edge_vad_to_engineprofile_invocation_skill/SKILL.md)
   (E2). Do not re-invoke the consumer there.

## Guarantee

`finalize_then_read_before_proceed`. Payload: the settled posture value with its obligations in their own
tense, settled in-band with the capture. Intra-lane and adjacent (Lane 1, positions 1 → 2). Consumer
in-degree 1 — **no barrier, direct invocation.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [AUDIO_PROCESSING_LOCALITY](../../../AUDIO_PROCESSING_LOCALITY/SKILL.md), [VOICE_ACTIVITY_DETECTION_STAGE](../../../VOICE_ACTIVITY_DETECTION_STAGE/SKILL.md)
- reads -> [AUDIO_PROCESSING_LOCALITY](../../../AUDIO_PROCESSING_LOCALITY/SKILL.md)'s finalized posture value; guarantee E1 in transcribe_captured_audio_sync.md; payload E1 in transcribe_captured_audio_edge.md
- writes -> the single invocation of [VOICE_ACTIVITY_DETECTION_STAGE](../../../VOICE_ACTIVITY_DETECTION_STAGE/SKILL.md), carrying the finalized posture
- nextSkill -> [sync_edge_vad_to_engineprofile_invocation_skill](../sync_edge_vad_to_engineprofile_invocation_skill/SKILL.md)
- nextInput -> [VOICE_ACTIVITY_DETECTION_STAGE](../../../VOICE_ACTIVITY_DETECTION_STAGE/SKILL.md)'s finalized gate record and its outcome
- sourceInvocation -> transcribe_captured_audio_invocation.md
- edge -> **E1** `AUDIO_PROCESSING_LOCALITY -> VOICE_ACTIVITY_DETECTION_STAGE` (sync, Lane 1, adjacent)
- dispatchedBy -> [async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md) (fan-out **F0**)
- producerInvokedHere -> true (in-degree 0; reached by no other caller)
- consumerInvokedHere -> true (in-degree 1; no barrier)
- feedsJoin -> none
- atomicSkillsUnchanged -> true
