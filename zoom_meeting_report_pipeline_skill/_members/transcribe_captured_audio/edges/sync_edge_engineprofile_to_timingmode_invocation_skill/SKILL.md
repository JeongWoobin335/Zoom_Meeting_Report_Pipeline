---
name: sync_edge_engineprofile_to_timingmode_invocation_skill
description: "Edge invocation caller for the sync edge E4 TRANSCRIPTION_ENGINE_PROFILE -> TRANSCRIPTION_TIMING_MODE (Lane 1, intra-lane adjacent; continues Lane 1 through fan-out F1). Reads the producer's FINALIZED attribution tuple as the recorded recognizer whose emissions the designation ranges over, and only then invokes the consumer. A distinct guarantee from E3, not a duplicate. Not a join-feeding caller: the consumer has in-degree 1. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_engineprofile_to_timingmode_invocation_skill

Caller skill owning the sync calling behavior of edge **E4** — the edge that **continues Lane 1** through
fan-out **F1**. It does not modify the atomic skills; it sequences them and preserves
`finalize_then_read_before_proceed`.

## a DISTINCT guarantee from E3, not a duplicate of it

Same producer, same tuple, **different consumer and different use**:

| edge | supplies the consumer with | caller |
|---|---|---|
| E3 | a **subject to be graded** | [sync_edge_engineprofile_to_metriclimit_invocation_skill](../sync_edge_engineprofile_to_metriclimit_invocation_skill/SKILL.md) |
| **E4** | a **recognizer whose emission set is to be designated over** | this caller |
| E5 | the ***engine E at settings S* bound**, one named slot of the claim's fixed form | [sync_edge_engineprofile_to_evidenceclaim_invocation_skill](../sync_edge_engineprofile_to_evidenceclaim_invocation_skill/SKILL.md) |

Nothing is folded by shared producer: *"naming a bound is not containing it."* Three edges, three distinct
payloads, three callers, one invocation of the producer.

## this is NOT a join-feeding caller

`TRANSCRIPTION_TIMING_MODE` has **in-degree 1**. E4 is its only inbound edge, so **this caller invokes its
own consumer directly.** The consumer *feeds* two barriers afterwards (E10 → J1, E8 → J2), but nothing
barriers its own start.

**The producer is not invoked here.** `TRANSCRIPTION_ENGINE_PROFILE` was invoked exactly once by the E2
caller.

## why the read must be of a FINALIZED record

The consumer names this its *"one inbound obligation"* and quotes the producer's own half of the fence:
*"whichever emission is the record, **this profile is the profile that produced it**."* The designation
ranges over the emissions of a recognizer that must already be named.

**The inverse is refused by both files**, because it *"would make timing mode a decoding setting inside the
profile"* — and `mode: batch` is not one of the profile's settings. **That refusal of the inverse is what
makes this direction a read rather than a containment**, and it is why this caller reads instead of letting
the profile absorb the designation.

## Procedure (sync: finalize_then_read_before_proceed)

1. **Do not invoke the producer.**
   [TRANSCRIPTION_ENGINE_PROFILE](../../../TRANSCRIPTION_ENGINE_PROFILE/SKILL.md) was invoked exactly once
   by the E2 caller. Confirm its attribution tuple is **FINALIZED**.
2. **Read that finalized record.** Payload: the same attribution tuple, **as the recorded recognizer *whose
   emissions* the designation ranges over**. Read it in that role — not as a subject to be graded (that is
   E3's payload) and not as a claim slot (that is E5's).
3. **Only then** invoke the consumer
   [TRANSCRIPTION_TIMING_MODE](../../../TRANSCRIPTION_TIMING_MODE/SKILL.md) UNCHANGED, exactly once, passing
   the tuple. It settles the mode and designates **which emission the record IS**.
   - Under the batch branch the payload is **degenerate but not absent**: *"mode batch; one emission; the
     designation question does not arise"* is recorded as an **answered** question, not an unasked one.
     Downstream callers must receive a *named* record rather than a default.
4. Hand the consumer's finalized designation to its two out-edge callers:
   [sync_edge_timingmode_to_segmentmodel_invocation_skill](../sync_edge_timingmode_to_segmentmodel_invocation_skill/SKILL.md)
   (E10, fills slot `J1.b`) and
   [sync_edge_timingmode_to_evidenceclaim_invocation_skill](../sync_edge_timingmode_to_evidenceclaim_invocation_skill/SKILL.md)
   (E8, fills slot `J2.d`). Neither re-invokes the consumer.

## Guarantee

`finalize_then_read_before_proceed`. Payload: the attribution tuple as the recorded recognizer whose
emissions the designation ranges over. Intra-lane and adjacent (Lane 1). Consumer in-degree 1 — **no
barrier, direct invocation.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [TRANSCRIPTION_ENGINE_PROFILE](../../../TRANSCRIPTION_ENGINE_PROFILE/SKILL.md), [TRANSCRIPTION_TIMING_MODE](../../../TRANSCRIPTION_TIMING_MODE/SKILL.md)
- reads -> [TRANSCRIPTION_ENGINE_PROFILE](../../../TRANSCRIPTION_ENGINE_PROFILE/SKILL.md)'s finalized attribution tuple; guarantee E4 in transcribe_captured_audio_sync.md; payload E4 in transcribe_captured_audio_edge.md
- writes -> the single invocation of [TRANSCRIPTION_TIMING_MODE](../../../TRANSCRIPTION_TIMING_MODE/SKILL.md), continuing Lane 1
- nextSkill -> [sync_edge_timingmode_to_segmentmodel_invocation_skill](../sync_edge_timingmode_to_segmentmodel_invocation_skill/SKILL.md), [sync_edge_timingmode_to_evidenceclaim_invocation_skill](../sync_edge_timingmode_to_evidenceclaim_invocation_skill/SKILL.md)
- nextInput -> [TRANSCRIPTION_TIMING_MODE](../../../TRANSCRIPTION_TIMING_MODE/SKILL.md)'s finalized mode and designated emission
- sourceInvocation -> transcribe_captured_audio_invocation.md
- edge -> **E4** `TRANSCRIPTION_ENGINE_PROFILE -> TRANSCRIPTION_TIMING_MODE` (sync, Lane 1, adjacent)
- dispatchedBy -> [async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md) (fan-out **F1**)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_vad_to_engineprofile_invocation_skill](../sync_edge_vad_to_engineprofile_invocation_skill/SKILL.md)
- consumerInvokedHere -> true (in-degree 1; no barrier)
- feedsJoin -> none
- atomicSkillsUnchanged -> true
