---
name: async_edge_fanout_f1_join_j2_invocation_skill
description: "Async fan-out/join caller for F1 -> J2. At TRANSCRIPTION_ENGINE_PROFILE it dispatches Lane 3 (accuracy-bound) alongside Lane 1's continuation, and it OWNS the J2 terminal wait-for-all barrier ledger at TRANSCRIPT_EVIDENCE_CLAIM over ALL FIVE producers {TEP (E5), TAML (E6), SAB (E7), TTM (E8), TSM (E12)}. The consumer is invoked by whichever feeding caller finds the ledger COMPLETE, never by a caller on its own arrival, and the count is never narrowed below five. Calls the atomic skills unchanged; adds no async parameter to them."
---

# async_edge_fanout_f1_join_j2_invocation_skill

Caller skill owning **fan-out F1** and **join J2** — the second half of this composite's concurrency, and
its terminal barrier. It does not modify any atomic skill: it dispatches an independent lane and it holds
the barrier that lane reconverges at.

**Guarantee: `independent_dispatch_then_join`.**

## What F1 dispatches

F1 is a fan-out **by divergence**: one member's finalized output is read by consumers that then never meet
again until J2. Its producer is [TRANSCRIPTION_ENGINE_PROFILE](../../../TRANSCRIPTION_ENGINE_PROFILE/SKILL.md),
out-degree 3.

| out-edge | what it does | dispatched through |
|---|---|---|
| **E3** | **opens Lane 3 — `accuracy-bound`** at [TRANSCRIPT_ACCURACY_METRIC_LIMIT](../../../TRANSCRIPT_ACCURACY_METRIC_LIMIT/SKILL.md) | [sync_edge_engineprofile_to_metriclimit_invocation_skill](../sync_edge_engineprofile_to_metriclimit_invocation_skill/SKILL.md) |
| **E4** | **continues Lane 1** into [TRANSCRIPTION_TIMING_MODE](../../../TRANSCRIPTION_TIMING_MODE/SKILL.md) | [sync_edge_engineprofile_to_timingmode_invocation_skill](../sync_edge_engineprofile_to_timingmode_invocation_skill/SKILL.md) |
| **E5** | **opens no branch** — it runs straight to the terminal barrier and fills slot `J2.a` | [sync_edge_engineprofile_to_evidenceclaim_invocation_skill](../sync_edge_engineprofile_to_evidenceclaim_invocation_skill/SKILL.md) |

**F1 therefore opens exactly ONE new lane**, not three. Out-degree 3 is not fan-out width 3.

**The widest moment of the composite is immediately after F1** — `TRANSCRIPTION_TIMING_MODE` (Lane 1),
`ZOOM_TRANSCRIPT_ARTIFACT` (Lane 2, if still outstanding) and `TRANSCRIPT_ACCURACY_METRIC_LIMIT` (Lane 3)
are all runnable at once, exactly the unique maximum antichain `{ZTA, TAML, TTM}`. **Three is a ceiling, not
an observation**: anything in flight together is pairwise incomparable, i.e. an antichain, and no antichain
here has size 4. This caller may never dispatch a fourth concurrent member.

Lane 3's obligations are *after `TRANSCRIPTION_ENGINE_PROFILE`* and *before `TRANSCRIPT_EVIDENCE_CLAIM`*,
and nothing else. Its freedom from `TSM` is not mere absence: the edge file records `TAML → TSM` as
**explicitly refused** — a per-segment instrument standing in for the bound is one of the two substitutions
that member refuses.

## J2 — the terminal wait-for-all barrier this caller OWNS

**Consumer: [TRANSCRIPT_EVIDENCE_CLAIM](../../../TRANSCRIPT_EVIDENCE_CLAIM/SKILL.md). Producers: 5. Slots: 5.**

| slot | edge | producer | lane | filled by | payload finalized then read |
|---|---|---|---|---|---|
| **J2.a** | E5 | [TRANSCRIPTION_ENGINE_PROFILE](../../../TRANSCRIPTION_ENGINE_PROFILE/SKILL.md) | 1 | [sync_edge_engineprofile_to_evidenceclaim_invocation_skill](../sync_edge_engineprofile_to_evidenceclaim_invocation_skill/SKILL.md) | the ***engine E at settings S* bound** |
| **J2.b** | E6 | [TRANSCRIPT_ACCURACY_METRIC_LIMIT](../../../TRANSCRIPT_ACCURACY_METRIC_LIMIT/SKILL.md) | **3** | [sync_edge_metriclimit_to_evidenceclaim_invocation_skill](../sync_edge_metriclimit_to_evidenceclaim_invocation_skill/SKILL.md) | the **bound on the aggregate figure** |
| **J2.c** | E7 | [SPEAKER_ATTRIBUTION_BASIS](../../../SPEAKER_ATTRIBUTION_BASIS/SKILL.md) | 1 | [sync_edge_speakerbasis_to_evidenceclaim_invocation_skill](../sync_edge_speakerbasis_to_evidenceclaim_invocation_skill/SKILL.md) | the **acoustic-only / externally-bound distinction** and the `[source]` requirement |
| **J2.d** | E8 | [TRANSCRIPTION_TIMING_MODE](../../../TRANSCRIPTION_TIMING_MODE/SKILL.md) | 1 | [sync_edge_timingmode_to_evidenceclaim_invocation_skill](../sync_edge_timingmode_to_evidenceclaim_invocation_skill/SKILL.md) | the **mode and the designation** — which emission the record IS |
| **J2.e** | E12 | [TRANSCRIPT_SEGMENT_MODEL](../../../TRANSCRIPT_SEGMENT_MODEL/SKILL.md) | 1 | [sync_edge_segmentmodel_to_evidenceclaim_invocation_skill](../sync_edge_segmentmodel_to_evidenceclaim_invocation_skill/SKILL.md) | the **citable unit** — one utterance, its `text`, its stable handle, its `start_ms`/`end_ms` interval |

### why this is a REAL barrier

Of the `C(5,2) = 10` producer pairs, **7 are comparable** along the chain `TEP → TTM → TSM → SAB`
(E4, E10, E11) and **3 are incomparable, every one of them involving
`TRANSCRIPT_ACCURACY_METRIC_LIMIT`**: `TAML ∥ TTM` (#6), `TAML ∥ TSM` (#7 — the explicitly refused edge),
`TAML ∥ SAB` (#8). `TAML` therefore **cannot share a lane with three of its four fellow producers under any
minimum chain cover**. **Where it concretely bites:** `TRANSCRIPT_ACCURACY_METRIC_LIMIT` may still be in
flight when `SPEAKER_ATTRIBUTION_BASIS` finalizes, and vice versa. Without the wait, the claim could be
composed against a bound that has not been settled — a per-line claim reading as a per-unit guarantee, with
nothing in the record to mark it.

### THE COUNT IS FIVE, AND IT IS NOT NARROWED

Four of the five (`TEP`, `TTM`, `TSM`, `SAB`) lie on one lane and are ordered among themselves, so waiting
for `SAB` does imply the other three have **run**. **The barrier is still stated over all five.**

**Ran is not read.** Dropping `J2.a` (E5), `J2.d` (E8) or `J2.e` (E12) as "implied" would substitute an
inference about **payload** for a read — and the consumer's own step 3 forbids exactly that inference:

> *"Gather the bounds in force BY NAME. Compute none of them."*

Four distinct bounds plus the unit the claim attaches to, **none substitutable for another**. E5, E8 and E12
are moreover forward **skips**: several members run between producer and consumer, and the intervening
members do not carry those payloads forward on the consumer's behalf. **A caller of this composite may not
reduce this ledger below five slots for any reason.**

### the barrier rule, binding on all five feeding callers

1. A feeding caller discharges its own `finalize_then_read_before_proceed` guarantee: the producer's output
   must be **FINALIZED**, and the caller must **READ** it BY NAME. Nothing else fills a slot.
2. The caller marks its slot **discharged**, carrying its read payload.
3. The caller **evaluates the whole ledger**.
   - **If any of the five slots is outstanding → the caller STOPS.** It does not invoke
     `TRANSCRIPT_EVIDENCE_CLAIM`, does not partially start it, and does not delegate its payload to another
     producer to carry.
   - **If and only if ALL FIVE slots are discharged → this caller invokes the consumer exactly once**,
     passing all five payloads together.
4. Fill-mark, ledger-evaluate and invoke are **one indivisible step** per caller, so exactly one caller can
   observe the transition to complete and the consumer is invoked exactly once.

**Arrival is not the trigger. Completeness is.** No feeding caller may reason "my producer has finalized, so
the claim may be composed", and none may reason "I am last in the sequence file's linear extension".
Position is not satisfaction.

### precedent explicitly not imported

`meeting_open_and_invite` had in-degree-2 nodes whose producers were **mutually comparable**, so it was
sound there to designate **statically, in advance**, which caller would invoke the shared consumer. Its own
files recorded those nodes as join-**SHAPED**, not join-behaved, and stated that they imported no barrier.
**Here both in-degree-≥2 nodes are join-BEHAVED**, and the invoking caller is **not** designatable in
advance because lane arrival order is genuinely undetermined. Reporting these as join-shaped to match
precedent would have been false.

## Procedure

1. **Dispatch F1**, on the strength of `TRANSCRIPTION_ENGINE_PROFILE`'s finalized attribution tuple:
   open Lane 3 through
   [sync_edge_engineprofile_to_metriclimit_invocation_skill](../sync_edge_engineprofile_to_metriclimit_invocation_skill/SKILL.md);
   continue Lane 1 through
   [sync_edge_engineprofile_to_timingmode_invocation_skill](../sync_edge_engineprofile_to_timingmode_invocation_skill/SKILL.md);
   and register the engine bound through
   [sync_edge_engineprofile_to_evidenceclaim_invocation_skill](../sync_edge_engineprofile_to_evidenceclaim_invocation_skill/SKILL.md).
   The first two are dispatched **independently** (`TAML ∥ TTM`); the third opens no branch.
2. **Open the J2 ledger** with all five slots outstanding.
3. **Accept slot fills** only from the five named callers, and only on a finalized-and-read-by-name
   discharge.
4. **Hold the barrier.** `TRANSCRIPT_EVIDENCE_CLAIM` may not begin while any of the five is outstanding.
5. **Release exactly once.** The caller that completes the ledger invokes
   [TRANSCRIPT_EVIDENCE_CLAIM](../../../TRANSCRIPT_EVIDENCE_CLAIM/SKILL.md) UNCHANGED, passing all five
   payloads. The consumer's step 4 then composes the claim *"over exactly those bounds"*.
6. **Close Lane 3.** Lane 3 has reconverged into Lane 1 and has no further obligation.
7. **Stop.** `TRANSCRIPT_EVIDENCE_CLAIM` has out-degree 0 and is the composite's sink; the composite ends
   before any judgment. No caller follows.

## what this caller does NOT do

- **It does not weaken E3, E6, or any other edge.** The cross-lane edges are still sync finalize-then-read.
  Concurrency lives between lanes, never on an edge.
- **It does not supply the claim's missing bound.** The channel bound's owner (`CAPTURE_CHANNEL_ORIGIN`) is
  a non-member held at ManualReview; the consumer's own step 8 handles it — *"write the absence where the
  bound would have stood."* No thirteenth handoff is invented here.
- **It does not add an async parameter to any member.** The barrier lives in this caller.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [TRANSCRIPTION_ENGINE_PROFILE](../../../TRANSCRIPTION_ENGINE_PROFILE/SKILL.md), [TRANSCRIPT_ACCURACY_METRIC_LIMIT](../../../TRANSCRIPT_ACCURACY_METRIC_LIMIT/SKILL.md), [SPEAKER_ATTRIBUTION_BASIS](../../../SPEAKER_ATTRIBUTION_BASIS/SKILL.md), [TRANSCRIPTION_TIMING_MODE](../../../TRANSCRIPTION_TIMING_MODE/SKILL.md), [TRANSCRIPT_SEGMENT_MODEL](../../../TRANSCRIPT_SEGMENT_MODEL/SKILL.md), [TRANSCRIPT_EVIDENCE_CLAIM](../../../TRANSCRIPT_EVIDENCE_CLAIM/SKILL.md)
- reads -> transcribe_captured_audio_async.md, transcribe_captured_audio_sync.md, transcribe_captured_audio_edge.md, transcribe_captured_audio_mode.md
- writes -> the **J2 barrier ledger** (5 slots, owned here) and the single invocation of [TRANSCRIPT_EVIDENCE_CLAIM](../../../TRANSCRIPT_EVIDENCE_CLAIM/SKILL.md)
- nextSkill -> none — [TRANSCRIPT_EVIDENCE_CLAIM](../../../TRANSCRIPT_EVIDENCE_CLAIM/SKILL.md) is the sink (out-degree 0) and this is the composite's terminal barrier
- nextInput -> [TRANSCRIPT_EVIDENCE_CLAIM](../../../TRANSCRIPT_EVIDENCE_CLAIM/SKILL.md)'s finalized claim — consumed outside this composite, by the purpose-judgment stage
- sourceInvocation -> transcribe_captured_audio_invocation.md
- fanOutPoint -> **F1** (at `TRANSCRIPTION_ENGINE_PROFILE`, fan-out by divergence; opens Lane 3 only)
- join -> **J2** (wait-for-all over **5** producers; 3 of 10 producer pairs incomparable, all involving `TAML`)
- consumerInvokedHere -> **by the caller that COMPLETES the ledger, never on a caller's own arrival**
- atomicSkillsUnchanged -> true
