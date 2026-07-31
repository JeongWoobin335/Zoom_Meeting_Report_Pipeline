---
name: async_edge_fanout_f0_join_j1_invocation_skill
description: "Async fan-out/join caller for F0 -> J1. At composite entry it dispatches Lane 1 (recognition-and-grain) and Lane 2 (artifact-envelope) INDEPENDENTLY — neither consumes the other's output — and it OWNS the J1 wait-for-all barrier ledger at TRANSCRIPT_SEGMENT_MODEL over {ZOOM_TRANSCRIPT_ARTIFACT (E9), TRANSCRIPTION_TIMING_MODE (E10)}. The consumer is invoked by whichever feeding caller finds the ledger COMPLETE, never by a caller on its own arrival. Calls the atomic skills unchanged; adds no async parameter to them."
---

# async_edge_fanout_f0_join_j1_invocation_skill

Caller skill owning **fan-out F0** and **join J1** — the first half of this composite's concurrency. It does
not modify any atomic skill: it dispatches two independent lanes and it holds the barrier those lanes
reconverge at.

**Guarantee: `independent_dispatch_then_join`.**

## What F0 dispatches, and why the two dispatches are independent

F0 is a fan-out **by absence**: it has no producer. Two members have in-degree 0, so nothing ever ordered
them against each other.

| lane opened | first member | dispatched through |
|---|---|---|
| **Lane 1 — `recognition-and-grain`** | [AUDIO_PROCESSING_LOCALITY](../../../AUDIO_PROCESSING_LOCALITY/SKILL.md) | [sync_edge_locality_to_vad_invocation_skill](../sync_edge_locality_to_vad_invocation_skill/SKILL.md) |
| **Lane 2 — `artifact-envelope`** | [ZOOM_TRANSCRIPT_ARTIFACT](../../../ZOOM_TRANSCRIPT_ARTIFACT/SKILL.md) | [sync_edge_artifact_to_segmentmodel_invocation_skill](../sync_edge_artifact_to_segmentmodel_invocation_skill/SKILL.md) |

Independence was verified pair by pair, not assumed: `ZTA ∥ APL`, `ZTA ∥ VAD`, `ZTA ∥ TEP`, `ZTA ∥ TTM` are
four of the eight incomparable pairs in the structure. Neither lane consumes the other's output at any point
before J1.

**Width 3 is permitted here, not forced.** Lane 2's single ordering obligation is to finalize before
`TRANSCRIPT_SEGMENT_MODEL` begins; it may be deferred anywhere before that. An eager schedule that finishes
`ZOOM_TRANSCRIPT_ARTIFACT` during the `APL → VAD → TEP` stretch never exceeds width 2 and violates nothing.
This caller neither forces nor forbids the deferral — it only forbids the consumer starting early.

## J1 — the wait-for-all barrier this caller OWNS

**Consumer: [TRANSCRIPT_SEGMENT_MODEL](../../../TRANSCRIPT_SEGMENT_MODEL/SKILL.md). Producers: 2. Slots: 2.**

| slot | edge | producer | filled by | payload finalized then read |
|---|---|---|---|---|
| **J1.a** | E9 | [ZOOM_TRANSCRIPT_ARTIFACT](../../../ZOOM_TRANSCRIPT_ARTIFACT/SKILL.md) (Lane 2) | [sync_edge_artifact_to_segmentmodel_invocation_skill](../sync_edge_artifact_to_segmentmodel_invocation_skill/SKILL.md) | the **artifact envelope** — the ONE identifier whose *role* is fixed, the recorded origin, the consent linkage and redaction representation, and the empty `"segments": []` slot |
| **J1.b** | E10 | [TRANSCRIPTION_TIMING_MODE](../../../TRANSCRIPTION_TIMING_MODE/SKILL.md) (Lane 1) | [sync_edge_timingmode_to_segmentmodel_invocation_skill](../sync_edge_timingmode_to_segmentmodel_invocation_skill/SKILL.md) | the **designated emission** — the single text that IS the record, the one raw a singular `source_offsets` points back into |

### why this is a REAL barrier and not an ordinary precondition

In-degree 2 alone would not make a barrier. Two producers sitting one after the other on a single chain
satisfy in-degree 2 for free — the second finalizing already implies the first did. **That is not the case
here.** `ZTA ∥ TTM` (incomparable pair #5): `ZTA`'s descendants are `{TSM, SAB, TEC}` and do not contain
`TTM`; `TTM`'s descendants are `{TSM, SAB, TEC}` and do not contain `ZTA`. Neither producer waits on the
other, so **neither one finalizing tells you anything about the other**. Two incomparable members can never
share a chain, so this is a cross-lane reconvergence under *every* minimum chain cover, not only the one
written in the async file.

This is the vault's first genuine wait-for-all barrier, together with J2. The three composites authored
before this one had largest antichain 1, so every producer set was automatically a chain and their
in-degree-≥2 nodes were ruled join-**SHAPED**. Their callers therefore designated **statically** which one
would invoke the shared consumer. **That pattern is not imported here and must not be.** Which caller
invokes at J1 is not decidable in advance, because lane arrival order is genuinely undetermined.

### the barrier rule, binding on both feeding callers

1. A feeding caller discharges its own `finalize_then_read_before_proceed` guarantee: the producer's output
   must be **FINALIZED**, and the caller must **READ** it. Nothing else fills a slot.
2. The caller then marks its slot **discharged** in this ledger, carrying its read payload with it.
3. The caller then **evaluates the whole ledger**.
   - **If any slot is outstanding → the caller STOPS.** It does not invoke
     `TRANSCRIPT_SEGMENT_MODEL`. It does not partially start it. It does not hand its payload to the other
     lane to carry.
   - **If and only if BOTH slots are discharged → this caller invokes the consumer exactly once**, passing
     **both** payloads together.
4. Fill-mark, ledger-evaluate and invoke are **one indivisible step** per caller, so exactly one caller can
   observe the transition to complete and the consumer is invoked exactly once.

**Arrival is not the trigger. Completeness is.** Neither caller may reason "my producer has finalized, so
the consumer may start". Neither may reason "I sit later in the sequence file's linear extension, so the
other must already be done" — that `ZTA` occupies position 2 and `TTM` position 6 in *one arbitrary*
linearization is a property of that linearization, not of the structure, and it is not used here.

### what the barrier is for, substantively

The grain needs **both** the container and the text. A `segment_id` is a handle only relative to a fixed
artifact, and the citation the consumer runs its insertion test against is
`{"evidence_ref_id", "artifact_id": "trn_…", "segment_ids": [...]}` — an `artifact_id` whose role is *"one
field wide, and the whole citation chain rests on it"* (E9). And the consumer's
`source_offsets: { raw_line, raw_start, raw_end }` is **singular**: the shape presumes there was exactly one
raw, which only the designation makes true rather than accidental (E10). **Either alone is insufficient**,
and the two arrive along genuinely concurrent paths.

## Procedure

1. **Dispatch F0.** Start Lane 1 through
   [sync_edge_locality_to_vad_invocation_skill](../sync_edge_locality_to_vad_invocation_skill/SKILL.md) and
   Lane 2 through
   [sync_edge_artifact_to_segmentmodel_invocation_skill](../sync_edge_artifact_to_segmentmodel_invocation_skill/SKILL.md).
   Dispatch them **independently**: neither dispatch consumes the other's output, and neither waits on the
   other. Both members are invoked UNCHANGED and each exactly once.
2. **Open the J1 ledger** with both slots outstanding: `J1.a` (E9, `ZTA`) and `J1.b` (E10, `TTM`).
3. **Accept slot fills** only from the two named callers, and only on a finalized-and-read discharge.
4. **Hold the barrier.** `TRANSCRIPT_SEGMENT_MODEL` may not begin while any slot is outstanding — regardless
   of which lane arrived, how late the other lane is, or where either producer sits in any reading order.
5. **Release exactly once.** The caller that completes the ledger invokes
   [TRANSCRIPT_SEGMENT_MODEL](../../../TRANSCRIPT_SEGMENT_MODEL/SKILL.md) UNCHANGED, passing the envelope
   and the designated emission together.
6. **Close Lane 2.** Lane 2 has reconverged into Lane 1 and has no further obligation. Nothing is owed back
   to `ZOOM_TRANSCRIPT_ARTIFACT`: the inverse `TSM → ZTA` was tested and failed — the producer's procedure
   completes with the slot empty and the gap recorded, *"hop 2 is not yours to guarantee. Record the gap. Do
   not close it."*
7. Hand the consumer's finalized per-utterance unit to `TRANSCRIPT_SEGMENT_MODEL`'s own two out-edge callers
   (E11, E12). This caller invokes neither of them as a branch — E11 continues Lane 1 and E12 registers at
   J2.

## what this caller does NOT do

- **It does not weaken any of the 12 edges.** Every edge in this composite, including the two it holds
  (E9, E10) and the cross-lane ones, remains a **sync finalize-then-read handoff**. Concurrency lives
  between lanes, never on an edge.
- **It does not invent parallelism.** Only the incomparable pairs are claimed concurrent.
- **It does not add an async parameter to any member.** `ZOOM_TRANSCRIPT_ARTIFACT`,
  `TRANSCRIPTION_TIMING_MODE` and `TRANSCRIPT_SEGMENT_MODEL` are invoked UNCHANGED. The barrier lives here,
  in the caller.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [ZOOM_TRANSCRIPT_ARTIFACT](../../../ZOOM_TRANSCRIPT_ARTIFACT/SKILL.md), [AUDIO_PROCESSING_LOCALITY](../../../AUDIO_PROCESSING_LOCALITY/SKILL.md), [TRANSCRIPTION_TIMING_MODE](../../../TRANSCRIPTION_TIMING_MODE/SKILL.md), [TRANSCRIPT_SEGMENT_MODEL](../../../TRANSCRIPT_SEGMENT_MODEL/SKILL.md)
- reads -> transcribe_captured_audio_async.md, transcribe_captured_audio_sync.md, transcribe_captured_audio_edge.md, transcribe_captured_audio_mode.md
- writes -> the **J1 barrier ledger** (2 slots, owned here) and the single invocation of [TRANSCRIPT_SEGMENT_MODEL](../../../TRANSCRIPT_SEGMENT_MODEL/SKILL.md)
- nextSkill -> [sync_edge_segmentmodel_to_speakerbasis_invocation_skill](../sync_edge_segmentmodel_to_speakerbasis_invocation_skill/SKILL.md), [sync_edge_segmentmodel_to_evidenceclaim_invocation_skill](../sync_edge_segmentmodel_to_evidenceclaim_invocation_skill/SKILL.md)
- nextInput -> [TRANSCRIPT_SEGMENT_MODEL](../../../TRANSCRIPT_SEGMENT_MODEL/SKILL.md)'s finalized per-utterance unit
- sourceInvocation -> transcribe_captured_audio_invocation.md
- fanOutPoint -> **F0** (composite entry, fan-out by absence; opens Lane 1 and Lane 2)
- join -> **J1** (wait-for-all over 2 producers; `ZTA ∥ TTM`, incomparable in every cover)
- consumerInvokedHere -> **by the caller that COMPLETES the ledger, never on a caller's own arrival**
- atomicSkillsUnchanged -> true
