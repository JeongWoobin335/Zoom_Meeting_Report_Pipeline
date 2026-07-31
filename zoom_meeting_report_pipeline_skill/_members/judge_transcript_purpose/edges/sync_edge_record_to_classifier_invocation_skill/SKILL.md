---
name: sync_edge_record_to_classifier_invocation_skill
description: "Edge invocation caller for the sync edge E1 MEETING_MINUTES_RECORD -> OUTPUT_PURPOSE_CLASSIFICATION (Lane 1 opener, feeds barrier J1 as slot J1.a). It invokes the producer once at fan-out F0, reads the producer's FINALIZED subject answer and prescribed-acts inventory, fills its J1 slot — and then STOPS unless the whole three-slot ledger is complete. It never invokes the consumer on its own arrival: its two co-producers are incomparable with it, so its own finalization tells it nothing about theirs. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_record_to_classifier_invocation_skill

Caller skill owning the sync calling behavior of edge **E1** — Lane 1's opening handoff, and **slot J1.a**
of the composite's first wait-for-all barrier. It does not modify the atomic skills; it sequences them and
preserves `finalize_then_read_before_proceed`.

## this IS a join-feeding caller — it does not invoke its consumer on arrival

`OUTPUT_PURPOSE_CLASSIFICATION` has **in-degree 3**, and its three producers are **pairwise incomparable** —
they are the composite's entire incomparability set and its unique maximum antichain. The barrier is
**REAL**, not an in-degree formality: **no producer's finalization tells you anything whatsoever about any
other's**.

**What stops this caller invoking on its own arrival.** After discharging its read it marks slot `J1.a` in
the ledger owned by
[async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md)
and **evaluates the whole ledger**. If `J1.b` (E2) or `J1.c` (E3) is outstanding, **it stops** — it does not
invoke, does not partially start the consumer, and does not hand its payload to another lane to carry. It
invokes **only if it is the caller that completes the ledger**.

Three inferences are refused by name here:

- *"my producer has finalized, so the classifier may start"* — the trigger is ledger completeness, not
  arrival.
- *"mine is the only source whose payload is a standard rather than a schema, so I lead"* — that is why
  `MEETING_MINUTES_RECORD` heads Lane 1 in the written cover; it is not a claim about arrival order, and the
  cover is not unique.
- *"my producer sits at position 1 in the sequence file's recorded linear extension"* — that extension is
  **one of exactly six**, a property of an arbitrary choice. The structure orders none of the three sources
  against each other.

## the producer is invoked HERE, exactly once

`MEETING_MINUTES_RECORD` has **in-degree 0** — fed only by the composite's boundary input, the sealed
transcript artifact with its stated evidentiary ceiling, which is **not an edge** and gets no guarantee.
This caller is the one that dispatches it at fan-out **F0**.

Its second out-edge, **E4** (`MMR → TRANSCRIPT_DERIVED_MINUTES_DRAFT`), is held by
[sync_edge_record_to_draft_invocation_skill](../sync_edge_record_to_draft_invocation_skill/SKILL.md), which
**does not re-invoke the producer** — it reads the same member's finalized output for a **different**
payload. One invocation, two reads, two distinct payloads.

## why finalize-then-read is load-bearing here rather than bookkeeping

The consumer's question 2 asks *"can that destination's required fields be filled from the `ctx_` this node
was given?"* — and for `meeting_minutes` the destination is `none`, so the question is answerable **only**
if some member supplies the field set. This producer supplies exactly it.

And the producer's step 1 is stated **one-way**: *"Ask this late and the honest outcome is rebuild, not
revise."* **A subject answer read while still in motion is a selection made against a subject that could
still change** — which is the rebuild case, not the revise case. Without this read the consumer can decline
only by a global confidence comparison; this handoff is what gives `meeting_minutes` a refusal on the
material's own merits.

## Procedure (sync: finalize_then_read_before_proceed; join-feeding)

1. **Invoke the producer exactly once**, UNCHANGED:
   [MEETING_MINUTES_RECORD](../../../MEETING_MINUTES_RECORD/SKILL.md). This is its single invocation in the
   composite; no other caller invokes it.
2. **Confirm the producer's output is FINALIZED**, then **READ** it. The exact payload:
   - the **subject answer** — whether this material is a record of the body's *acts* or of what was *said* —
     as a **merits-based block on the `meeting_minutes` candidate**;
   - the **prescribed-acts inventory** (kind of meeting · body/date/time/place · main motions · the **maker**
     of each main motion · vote counts and the tellers' report · points of order and appeals with the chair's
     stated reasons · disorderly words), as the standard-side field set for the row whose destination is
     `none`;
   - the **named non-derivable elements** — the *maker* of a main motion, and *attendance* — which give the
     unroutable mark a reason with content rather than an absence.
3. **Fill slot `J1.a`** in the J1 ledger, carrying the payload just read. Nothing but a finalized-and-read
   discharge fills a slot.
4. **Evaluate the whole ledger.** If `J1.b` or `J1.c` is outstanding, **STOP here.**
5. **Only if this caller completes the ledger**, invoke
   [OUTPUT_PURPOSE_CLASSIFICATION](../../../OUTPUT_PURPOSE_CLASSIFICATION/SKILL.md) **exactly once**,
   UNCHANGED, passing all three payloads together. It then proceeds to step 7 — *"the only step that
   produces a fact"*.
6. **Do not edit the destination table.** The `meeting_minutes → none` row is not rewritten by this handoff.
   What travels is the row's **reason**, now with content. `meeting_minutes` is routable to a **standard**,
   not to a schema.
7. **No return edge.** `TRANSCRIPT_DERIVED_MINUTES_DRAFT -> OUTPUT_PURPOSE_CLASSIFICATION` was examined and
   **refused** — the capture fact it would carry is a boundary fact already delivered by this very edge, and
   the increment is post-selection. It is not reinstated here.

## Guarantee

`finalize_then_read_before_proceed` — the producer finalizes the subject answer, the prescribed-acts
inventory and the two named non-derivable elements; this caller reads them finalized; and the consumer
proceeds only afterwards. **Discharging this read entitles this caller to fill one slot, not to start the
consumer.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> judge_transcript_purpose_invocation.md
- reads -> judge_transcript_purpose_edge.md (payload E1), judge_transcript_purpose_sync.md (guarantee E1), judge_transcript_purpose_async.md (J1), judge_transcript_purpose_mode.md
- edge -> E1 MEETING_MINUTES_RECORD -> OUTPUT_PURPOSE_CLASSIFICATION (sync, Lane 1, adjacent; in the transitive reduction)
- producerSkill -> [MEETING_MINUTES_RECORD](../../../MEETING_MINUTES_RECORD/SKILL.md)
- consumerSkill -> [OUTPUT_PURPOSE_CLASSIFICATION](../../../OUTPUT_PURPOSE_CLASSIFICATION/SKILL.md)
- producerInvokedHere -> true (in-degree 0; Lane 1 opener at fan-out F0)
- consumerInvokedHere -> only if this caller COMPLETES the J1 ledger; never on its own arrival
- feedsJoin -> J1, slot J1.a
- barrierOwner -> [async_edge_fanout_f0_join_j1_invocation_skill](../async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md)
- siblingSlotCallers -> [sync_edge_eduschema_to_classifier_invocation_skill](../sync_edge_eduschema_to_classifier_invocation_skill/SKILL.md), [sync_edge_devschema_to_classifier_invocation_skill](../sync_edge_devschema_to_classifier_invocation_skill/SKILL.md)
- sameProducerOtherEdge -> [sync_edge_record_to_draft_invocation_skill](../sync_edge_record_to_draft_invocation_skill/SKILL.md) (E4; reads the same member, does not re-invoke it)
- atomicSkillsUnchanged -> true
