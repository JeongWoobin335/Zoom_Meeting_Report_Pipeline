---
name: sync_edge_artifact_to_segmentmodel_invocation_skill
description: "Edge invocation caller for the sync edge E9 ZOOM_TRANSCRIPT_ARTIFACT -> TRANSCRIPT_SEGMENT_MODEL — the CROSS-LANE join edge L2 -> L1 and a J1-FEEDING caller. It is Lane 2's entry: it invokes the producer (in-degree 0), reads its FINALIZED artifact envelope, fills slot J1.a in the wait-for-all ledger, and then STOPS. It MUST NOT invoke TRANSCRIPT_SEGMENT_MODEL on its own arrival: the grain starts only when BOTH slots are discharged. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_artifact_to_segmentmodel_invocation_skill

Caller skill owning the sync calling behavior of edge **E9** — the whole of **Lane 2 `artifact-envelope`**,
opened at fan-out **F0** and closed at join **J1**. It does not modify the atomic skills; it discharges
`finalize_then_read_before_proceed` and then holds at the barrier.

**This caller is the entry of Lane 2**, dispatched by
[async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md)
at **F0**. `ZOOM_TRANSCRIPT_ARTIFACT` has in-degree 0 and is reached by no other caller, so **this caller
invokes the producer**.

## THIS CALLER FEEDS A REAL WAIT-FOR-ALL JOIN AND MUST NOT INVOKE ITS CONSUMER

**Slot: `J1.a` of the ledger owned by
[async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md).**

[TRANSCRIPT_SEGMENT_MODEL](../../../TRANSCRIPT_SEGMENT_MODEL/SKILL.md) is **join-BEHAVED**: its two
producers are **incomparable** (`ZTA ∥ TTM`, pair #5), so neither waits on the other and **neither one
finalizing tells you anything about the other**.

- **`J1.b` (E10, `TTM`) outstanding → STOP.** Do not invoke the consumer, do not partially start it, do not
  hand the envelope to Lane 1 to carry.
- **Both slots discharged → invoke the consumer exactly once**, passing envelope **and** designated emission
  together.

**Arrival is not the trigger. Completeness is.** And in particular: **the fact that this producer sits at
position 2 in the sequence file's linear extension, while `TTM` sits at position 6, is NOT a licence to
assume `J1.b` is discharged.** That ordering is a property of one arbitrary linearization, not of the
structure. It is not used here.

## the deferral this lane is entitled to, and what it costs

Lane 2's **single** ordering obligation is to finalize before `TRANSCRIPT_SEGMENT_MODEL` begins. It is
incomparable with `APL`, `VAD`, `TEP` and `TTM` — five of the eight incomparable pairs are this member's —
so it may be run eagerly at composite entry or **deferred anywhere across the whole `APL → VAD → TEP`
spine**, and either schedule violates nothing.

**That freedom is exactly why the consumer's obligation must be stated as a read of a FINALIZED output
rather than as a position in a reading order. Position is not satisfaction.**

## why the read must be of a FINALIZED envelope

A `segment_id` is a handle **only relative to a fixed artifact**. The written citation the consumer runs its
insertion test against is `{"evidence_ref_id", "artifact_id": "trn_…", "segment_ids": [...]}` — an
`artifact_id` whose role is *"one field wide, and the whole citation chain rests on it."* **Cutting the
grain against an identifier that could still change would produce handles that resolve to nothing.**

**The seam crosses one way only.** The producer's procedure completes with the slot empty and the gap
recorded — *"`\"segments\": [],` — **empty**, four lines from the span's end"*, *"Do not fill the slot. Do
not sketch it"*, *"hop 2 is not yours to guarantee. Record the gap. Do not close it"* — and its step-10
re-run returns **1** pointed-at key. The inverse `TSM → ZTA` was tested and failed. **So the producer never
waits on the consumer and nothing is owed back.**

*(Reading note carried forward, not re-litigated: the suite's prose calls this member the composite's
"closing act" while E9 makes it an in-degree-0 source. The edge file answered that — the prose describes the
run-time JSON payload, the edge is between the members' records — and this caller takes E9 at face value.)*

## Procedure (sync: finalize_then_read_before_proceed, cross-lane, barrier-gated)

1. **Invoke the producer** [ZOOM_TRANSCRIPT_ARTIFACT](../../../ZOOM_TRANSCRIPT_ARTIFACT/SKILL.md)
   UNCHANGED, **exactly once**. Let it **finalize** the envelope. Finalized means the identifier's role is
   fixed, the origin recorded, the consent linkage and redaction representation settled, and
   `"segments": []` left **empty** with the gap recorded.
2. **Read that finalized envelope.** Payload: the **artifact envelope** — ONE identifier whose *role* is
   fixed, the recorded origin, the consent linkage and redaction representation, and the empty
   `"segments": []` slot.
3. **Fill slot `J1.a`** in the J1 ledger with this payload, marking it discharged.
4. **Evaluate the whole ledger.**
   - If `J1.b` (E10, the designated emission) is still outstanding → **STOP here.** Lane 2 waits; it does
     not proceed into Lane 1's work.
   - If and only if both slots are discharged → invoke
     [TRANSCRIPT_SEGMENT_MODEL](../../../TRANSCRIPT_SEGMENT_MODEL/SKILL.md) UNCHANGED, **exactly once**,
     passing **both** payloads. Steps 3–4 are one indivisible step, so the consumer is invoked once.
5. **Lane 2 closes.** Nothing further is owed in either direction.

## Guarantee

`finalize_then_read_before_proceed` — **cross-lane (L2 → L1), barrier-gated.** Payload: the artifact
envelope with its role-fixed identifier, origin, consent linkage, redaction representation and empty
`"segments": []` slot. **Feeds J1 (2 slots). This caller does not invoke the consumer on its own arrival,
and does not read its own early position as satisfaction.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [ZOOM_TRANSCRIPT_ARTIFACT](../../../ZOOM_TRANSCRIPT_ARTIFACT/SKILL.md), [TRANSCRIPT_SEGMENT_MODEL](../../../TRANSCRIPT_SEGMENT_MODEL/SKILL.md)
- reads -> [ZOOM_TRANSCRIPT_ARTIFACT](../../../ZOOM_TRANSCRIPT_ARTIFACT/SKILL.md)'s finalized envelope; guarantee E9 in transcribe_captured_audio_sync.md; join J1 in transcribe_captured_audio_async.md
- writes -> slot **`J1.a`** of the barrier ledger owned by [async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md)
- nextSkill -> [async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md) (barrier evaluation)
- nextInput -> the **J1 ledger** held by [async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md), with slot `J1.a` discharged
- sourceInvocation -> transcribe_captured_audio_invocation.md
- edge -> **E9** `ZOOM_TRANSCRIPT_ARTIFACT -> TRANSCRIPT_SEGMENT_MODEL` (sync, **cross-lane L2 → L1**, closes Lane 2)
- dispatchedBy -> [async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md) (fan-out **F0**)
- producerInvokedHere -> true (in-degree 0; Lane 2's only member, reached by no other caller)
- consumerInvokedHere -> **only if this caller completes the J1 ledger; never on its own arrival**
- feedsJoin -> **J1** (slot `J1.a` of 2)
- atomicSkillsUnchanged -> true
