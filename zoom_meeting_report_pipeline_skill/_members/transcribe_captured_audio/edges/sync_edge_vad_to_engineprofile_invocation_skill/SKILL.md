---
name: sync_edge_vad_to_engineprofile_invocation_skill
description: "Edge invocation caller for the sync edge E2 VOICE_ACTIVITY_DETECTION_STAGE -> TRANSCRIPTION_ENGINE_PROFILE (Lane 1, intra-lane adjacent). Reads the producer's FINALIZED gate record — whose outcome is literally the recognizer's input — and only then invokes the consumer, which records an attribution that presupposes which audio reached the recognizer. Not a join-feeding caller: the consumer has in-degree 1. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_vad_to_engineprofile_invocation_skill

Caller skill owning the sync calling behavior of edge **E2** — Lane 1, positions 2 → 3. It does not modify
the atomic skills; it sequences them and preserves `finalize_then_read_before_proceed`.

## this is NOT a join-feeding caller

`TRANSCRIPTION_ENGINE_PROFILE` has **in-degree 1**. E2 is its only inbound edge, so **this caller invokes
its own consumer directly** on the strength of its own single discharged read. No barrier applies.

**The producer is not re-invoked here.** `VOICE_ACTIVITY_DETECTION_STAGE` was invoked exactly once, by
[sync_edge_locality_to_vad_invocation_skill](../sync_edge_locality_to_vad_invocation_skill/SKILL.md) (E1).
This caller reads its finalized output and invokes the consumer.

## why finalize-then-read is load-bearing here rather than bookkeeping

This is the strongest payload statement in the edge set. The gate *"decides which audio ever reaches the
recognizer; its outcome is literally the recognizer's input"*, and the consumer states the same dependence
from its own side — *"an attribution 'engine E at settings S produced these words' **presupposes which audio
reached E**."*

**Reading a gate record that is still open is not reading a smaller input.** It is attributing text to a
recognizer whose input set is not yet fixed, and the resulting attribution would be **false about its own
subject**. Both files fence the absorption — *"the gate is not one of this profile's settings"* — which is
exactly what keeps this a handoff the consumer must **read** rather than a setting it could **choose**.

Lane 2 (`ZOOM_TRANSCRIPT_ARTIFACT`) may be in flight throughout this edge (`ZTA ∥ VAD`, `ZTA ∥ TEP`).
Nothing is owed across that lane boundary here: neither member consumes the other's output.

## Procedure (sync: finalize_then_read_before_proceed)

1. **Do not invoke the producer.**
   [VOICE_ACTIVITY_DETECTION_STAGE](../../../VOICE_ACTIVITY_DETECTION_STAGE/SKILL.md) was invoked exactly
   once by the E1 caller. Confirm instead that its gate record is **FINALIZED** — the gate's outcome is
   closed, so the set of admitted audio is fixed rather than still accumulating. An open gate record may not
   be read past.
2. **Read that finalized outcome.** Payload: the gate record and its outcome — **which audio is admitted to
   recognition**, i.e. the recognizer's actual input, already a filtered subset.
3. **Only then** invoke the consumer
   [TRANSCRIPTION_ENGINE_PROFILE](../../../TRANSCRIPTION_ENGINE_PROFILE/SKILL.md) UNCHANGED, exactly once,
   passing the admitted-audio outcome. It records its attribution on the strength of that read, and does not
   absorb the gate as one of its own settings.
4. Hand the consumer's finalized attribution tuple to
   [async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md)
   — `TRANSCRIPTION_ENGINE_PROFILE` is fan-out **F1**, with three out-edges (E3, E4, E5). Do not re-invoke
   the consumer there.

## Guarantee

`finalize_then_read_before_proceed`. Payload: the gate record and its outcome — the recognizer's actual
admitted input. Intra-lane and adjacent (Lane 1). Consumer in-degree 1 — **no barrier, direct invocation.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [VOICE_ACTIVITY_DETECTION_STAGE](../../../VOICE_ACTIVITY_DETECTION_STAGE/SKILL.md), [TRANSCRIPTION_ENGINE_PROFILE](../../../TRANSCRIPTION_ENGINE_PROFILE/SKILL.md)
- reads -> [VOICE_ACTIVITY_DETECTION_STAGE](../../../VOICE_ACTIVITY_DETECTION_STAGE/SKILL.md)'s finalized gate record; guarantee E2 in transcribe_captured_audio_sync.md; payload E2 in transcribe_captured_audio_edge.md
- writes -> the single invocation of [TRANSCRIPTION_ENGINE_PROFILE](../../../TRANSCRIPTION_ENGINE_PROFILE/SKILL.md), carrying the admitted-audio outcome
- nextSkill -> [async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md)
- nextInput -> [TRANSCRIPTION_ENGINE_PROFILE](../../../TRANSCRIPTION_ENGINE_PROFILE/SKILL.md)'s finalized checkpoint/runtime/settings attribution tuple
- sourceInvocation -> transcribe_captured_audio_invocation.md
- edge -> **E2** `VOICE_ACTIVITY_DETECTION_STAGE -> TRANSCRIPTION_ENGINE_PROFILE` (sync, Lane 1, adjacent)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_locality_to_vad_invocation_skill](../sync_edge_locality_to_vad_invocation_skill/SKILL.md)
- consumerInvokedHere -> true (in-degree 1; no barrier)
- feedsJoin -> none
- atomicSkillsUnchanged -> true
