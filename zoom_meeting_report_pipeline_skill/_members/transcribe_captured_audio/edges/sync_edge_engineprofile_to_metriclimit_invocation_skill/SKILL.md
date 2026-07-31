---
name: sync_edge_engineprofile_to_metriclimit_invocation_skill
description: "Edge invocation caller for the sync edge E3 TRANSCRIPTION_ENGINE_PROFILE -> TRANSCRIPT_ACCURACY_METRIC_LIMIT — the CROSS-LANE fan-out edge that OPENS Lane 3 accuracy-bound at F1. Reads the producer's FINALIZED attribution tuple (the subject a grade is a grade OF) and only then invokes the consumer. Crossing a lane boundary does not weaken it: it is an ordinary finalize-then-read handoff. Not a join-feeding caller: the consumer has in-degree 1. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_engineprofile_to_metriclimit_invocation_skill

Caller skill owning the sync calling behavior of edge **E3** — the **fan-out edge that opens Lane 3
`accuracy-bound`** at fan-out **F1**. It does not modify the atomic skills; it sequences them and preserves
`finalize_then_read_before_proceed`.

## a CROSS-LANE edge is not a weaker edge

E3 crosses from Lane 1 into Lane 3. **That does not make it async and does not relax it.** Concurrency in
this composite lives in the gaps *between* mutually independent stretches of work, and **never on a
handoff**. Being the edge at which a new lane opens changes only *what becomes runnable afterwards*; it
changes nothing about what the consumer must have in hand before it proceeds.

After this caller discharges, `TRANSCRIPT_ACCURACY_METRIC_LIMIT` is free of `TTM`, `TSM` and `SAB` — three
of the eight incomparable pairs. **That independence is a fact about the consumer's freedom *afterwards*.**
It is not a licence to read early.

## this is NOT a join-feeding caller

`TRANSCRIPT_ACCURACY_METRIC_LIMIT` has **in-degree 1**. E3 is its only inbound edge, so **this caller
invokes its own consumer directly.** No barrier applies here. The barrier this member is subject to is at
the *other* end of its lane — J2, fed by its own out-edge E6.

**The producer is not invoked here.** `TRANSCRIPTION_ENGINE_PROFILE` was invoked exactly once, by
[sync_edge_vad_to_engineprofile_invocation_skill](../sync_edge_vad_to_engineprofile_invocation_skill/SKILL.md)
(E2). Its three out-edge callers (E3, E4, E5) all read one finalized output; none restarts it.

## why the read must be of a FINALIZED tuple

*"An aggregate lexical grade is a grade OF a recorded recognizer; the subject precedes the grade."*

The dependency is not decorative, and its discharge is **observable in the consumer's own worked instance**:
it records the value **`ungradeable-as-recorded`** precisely because the profile was `unrecorded` — *"a
grade requires a subject."* That is a consumer measuring the **absence** of its producer's output, which is
only a coherent measurement if the read happens against a **finalized** producer. Against an unfinished one,
`unrecorded` and `not-yet-recorded` are indistinguishable, and the consumer would emit a false
`ungradeable`.

## Procedure (sync: finalize_then_read_before_proceed)

1. **Do not invoke the producer.**
   [TRANSCRIPTION_ENGINE_PROFILE](../../../TRANSCRIPTION_ENGINE_PROFILE/SKILL.md) was invoked exactly once
   by the E2 caller. Confirm instead that its attribution tuple is **FINALIZED**.
2. **Read that finalized tuple.** Payload: the **checkpoint / runtime / settings attribution tuple** bound
   to the emitted text — *the subject a grade is a grade OF*. Read it as it stands: if the profile is
   `unrecorded`, that is the finalized answer and the consumer is entitled to grade its absence.
3. **Only then** invoke the consumer
   [TRANSCRIPT_ACCURACY_METRIC_LIMIT](../../../TRANSCRIPT_ACCURACY_METRIC_LIMIT/SKILL.md) UNCHANGED, exactly
   once, passing the tuple. **Lane 3 is now open** and runs concurrently with Lane 1's continuation and with
   Lane 2.
4. Hand the consumer's finalized bound to
   [sync_edge_metriclimit_to_evidenceclaim_invocation_skill](../sync_edge_metriclimit_to_evidenceclaim_invocation_skill/SKILL.md)
   (E6), which fills slot `J2.b`. Do not re-invoke the consumer there.

## what this caller must NOT do

- It must not substitute a **per-segment instrument** for the bound. The edge file records `TAML → TSM` as
  **explicitly refused** — that substitution is one of the two the consumer itself refuses — and no payload
  travels that way.
- It must not read the gate record in place of the tuple. `VAD → TAML` was tested and rejected: the shared
  claim that *a silent loss is one an aggregate grade cannot localize* is *"a common limitation, **not a
  hand-off obligation**."*

## Guarantee

`finalize_then_read_before_proceed`. Payload: the checkpoint/runtime/settings attribution tuple as the
subject a grade is a grade OF. **Cross-lane (L1 → L3) and still fully sync.** Consumer in-degree 1 — **no
barrier, direct invocation.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [TRANSCRIPTION_ENGINE_PROFILE](../../../TRANSCRIPTION_ENGINE_PROFILE/SKILL.md), [TRANSCRIPT_ACCURACY_METRIC_LIMIT](../../../TRANSCRIPT_ACCURACY_METRIC_LIMIT/SKILL.md)
- reads -> [TRANSCRIPTION_ENGINE_PROFILE](../../../TRANSCRIPTION_ENGINE_PROFILE/SKILL.md)'s finalized attribution tuple; guarantee E3 in transcribe_captured_audio_sync.md; fan-out F1 in transcribe_captured_audio_async.md
- writes -> the single invocation of [TRANSCRIPT_ACCURACY_METRIC_LIMIT](../../../TRANSCRIPT_ACCURACY_METRIC_LIMIT/SKILL.md), opening Lane 3
- nextSkill -> [sync_edge_metriclimit_to_evidenceclaim_invocation_skill](../sync_edge_metriclimit_to_evidenceclaim_invocation_skill/SKILL.md)
- nextInput -> [TRANSCRIPT_ACCURACY_METRIC_LIMIT](../../../TRANSCRIPT_ACCURACY_METRIC_LIMIT/SKILL.md)'s finalized bound on the aggregate figure
- sourceInvocation -> transcribe_captured_audio_invocation.md
- edge -> **E3** `TRANSCRIPTION_ENGINE_PROFILE -> TRANSCRIPT_ACCURACY_METRIC_LIMIT` (sync, **cross-lane L1 → L3**, opens Lane 3)
- dispatchedBy -> [async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md) (fan-out **F1**)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_vad_to_engineprofile_invocation_skill](../sync_edge_vad_to_engineprofile_invocation_skill/SKILL.md)
- consumerInvokedHere -> true (in-degree 1; no barrier)
- feedsJoin -> none
- atomicSkillsUnchanged -> true
