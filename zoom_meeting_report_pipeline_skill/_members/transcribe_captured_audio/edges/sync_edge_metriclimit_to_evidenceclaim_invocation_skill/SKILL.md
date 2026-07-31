---
name: sync_edge_metriclimit_to_evidenceclaim_invocation_skill
description: "Edge invocation caller for the sync edge E6 TRANSCRIPT_ACCURACY_METRIC_LIMIT -> TRANSCRIPT_EVIDENCE_CLAIM — the CROSS-LANE join edge L3 -> L1 and a J2-FEEDING caller. It reads the producer's FINALIZED aggregate bound BY NAME, fills slot J2.b in the terminal wait-for-all ledger, and then STOPS. It MUST NOT invoke TRANSCRIPT_EVIDENCE_CLAIM on its own arrival: the consumer starts only when all FIVE slots are discharged. This is the producer whose incomparability makes J2 a real barrier. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_metriclimit_to_evidenceclaim_invocation_skill

Caller skill owning the sync calling behavior of edge **E6** — the **cross-lane join edge L3 → L1** at which
Lane 3 `accuracy-bound` reconverges and closes. It does not modify the atomic skills; it discharges
`finalize_then_read_before_proceed` and then holds at the barrier.

## THIS CALLER FEEDS A REAL WAIT-FOR-ALL JOIN AND MUST NOT INVOKE ITS CONSUMER

**Slot: `J2.b` of the ledger owned by
[async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md).**

- **Any of the five slots outstanding → STOP.** Do not invoke
  [TRANSCRIPT_EVIDENCE_CLAIM](../../../TRANSCRIPT_EVIDENCE_CLAIM/SKILL.md).
- **All five discharged → invoke the consumer exactly once**, passing all five payloads.

**Arrival is not the trigger. Completeness is.**

## this producer is the reason J2 is a barrier at all

`TRANSCRIPT_ACCURACY_METRIC_LIMIT` is the member whose incomparability makes the qualifying clause bite.
**All three** of the incomparable producer pairs at this consumer involve it:

| pair | ground |
|---|---|
| `TAML ∥ TTM` (#6) | siblings under `TRANSCRIPTION_ENGINE_PROFILE` (E3, E4); they meet only at the claim |
| `TAML ∥ TSM` (#7) | the edge file records `TAML → TSM` as **explicitly refused** — a per-segment instrument standing in for the bound |
| `TAML ∥ SAB` (#8) | the DER remark is citation, not consumption; neither derives the other |

So `TAML` **cannot share a lane with three of its four fellow producers under any minimum chain cover**, and
this is a cross-group reconvergence in *every* decomposition rather than an artefact of the cover the async
file happens to write.

**Where the concurrency actually bites, concretely:** this producer may still be in flight when
`SPEAKER_ATTRIBUTION_BASIS` finalizes, and vice versa. Without the barrier the claim could be composed
against a bound that has **not been settled** — a per-line claim reading as a per-unit guarantee, with
nothing in the record to mark it. **The independence is real; the response to it is this guarantee and the
barrier, not an exemption from either.**

## a CROSS-LANE edge is not a weaker edge

E6 crosses from Lane 3 back into Lane 1. It remains an **ordinary sync finalize-then-read handoff**.
Concurrency lives in the gaps between lanes, never on an edge. Being reachable from a different fan-out, or
having become runnable at a different moment, changes nothing about what the consumer must have in hand.

## Procedure (sync: finalize_then_read_before_proceed, cross-lane, barrier-gated)

1. **Do not invoke the producer.**
   [TRANSCRIPT_ACCURACY_METRIC_LIMIT](../../../TRANSCRIPT_ACCURACY_METRIC_LIMIT/SKILL.md) was invoked
   exactly once, by
   [sync_edge_engineprofile_to_metriclimit_invocation_skill](../sync_edge_engineprofile_to_metriclimit_invocation_skill/SKILL.md)
   (E3). Confirm its bound is **FINALIZED** — including the case where the finalized value is
   `ungradeable-as-recorded`, which is a settled answer and not an outstanding one.
2. **Read the bound BY NAME.** Payload: the **bound on the aggregate figure** — *what stops a per-line claim
   from being read as a per-unit guarantee*. The producer states the reciprocal: *"This skill supplies the
   bound. It does not state the claim."*
3. **Fill slot `J2.b`** in the J2 ledger with this payload, marking it discharged. **Lane 3 has reconverged
   and closes here.**
4. **Evaluate the whole ledger.**
   - If `J2.a` (E5, `TEP`), `J2.c` (E7, `SAB`), `J2.d` (E8, `TTM`) or `J2.e` (E12, `TSM`) is still
     outstanding → **STOP here.**
   - If and only if all five are discharged → invoke
     [TRANSCRIPT_EVIDENCE_CLAIM](../../../TRANSCRIPT_EVIDENCE_CLAIM/SKILL.md) UNCHANGED, **exactly once**,
     passing all five payloads. Steps 3–4 are one indivisible step.
5. **Do not narrow the count.** This slot is one of five and none is substitutable for another: four
   distinct bounds plus the unit the claim attaches to.

## Guarantee

`finalize_then_read_before_proceed` — **cross-lane (L3 → L1), barrier-gated.** Payload: the bound on the
aggregate figure, read by name from the producer's finalized output. **Feeds J2 (5 slots). This caller does
not invoke the consumer on its own arrival.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [TRANSCRIPT_ACCURACY_METRIC_LIMIT](../../../TRANSCRIPT_ACCURACY_METRIC_LIMIT/SKILL.md), [TRANSCRIPT_EVIDENCE_CLAIM](../../../TRANSCRIPT_EVIDENCE_CLAIM/SKILL.md)
- reads -> [TRANSCRIPT_ACCURACY_METRIC_LIMIT](../../../TRANSCRIPT_ACCURACY_METRIC_LIMIT/SKILL.md)'s finalized aggregate bound; guarantee E6 in transcribe_captured_audio_sync.md; join J2 in transcribe_captured_audio_async.md
- writes -> slot **`J2.b`** of the barrier ledger owned by [async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md)
- nextSkill -> [async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md) (barrier evaluation)
- nextInput -> the **J2 ledger** held by [async_edge_fanout_f1_join_j2_invocation_skill](../async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md), with slot `J2.b` discharged
- sourceInvocation -> transcribe_captured_audio_invocation.md
- edge -> **E6** `TRANSCRIPT_ACCURACY_METRIC_LIMIT -> TRANSCRIPT_EVIDENCE_CLAIM` (sync, **cross-lane L3 → L1**, closes Lane 3)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_engineprofile_to_metriclimit_invocation_skill](../sync_edge_engineprofile_to_metriclimit_invocation_skill/SKILL.md)
- consumerInvokedHere -> **only if this caller completes the J2 ledger; never on its own arrival**
- feedsJoin -> **J2** (slot `J2.b` of 5 — the slot whose producer makes J2 join-BEHAVED)
- atomicSkillsUnchanged -> true
