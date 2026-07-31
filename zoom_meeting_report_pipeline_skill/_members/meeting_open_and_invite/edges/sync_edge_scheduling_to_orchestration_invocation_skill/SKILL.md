---
name: sync_edge_scheduling_to_orchestration_invocation_skill
description: "Edge invocation caller for the sync edge ZOOM_MEETING_SCHEDULING -> MEETING_REPORT_PIPELINE_ORCHESTRATION (1 -> 2, spine, gap 1). Invokes the producer once — this is the composite's single invocation point of ZOOM_MEETING_SCHEDULING — lets it finalize its gate-5 hand-off (the reference AND the settings, together, once), reads that finalized output, and only then invokes the consumer, which binds the minted run id to the meeting reference. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_scheduling_to_orchestration_invocation_skill

Caller skill owning the sync calling behavior of edge `edge_scheduling_to_orchestration` (member 1 →
member 2, the head of the composite). It does not modify the atomic skills — it sequences them and
preserves the finalize-then-read guarantee `finalize_then_read_before_proceed`.

## what this caller invokes, and what it must not invoke twice

- **It invokes `ZOOM_MEETING_SCHEDULING`, and it is the composite's ONLY invocation of that member.**
  Member 1 has out-degree 2 (`1→2` and the chord `1→4`), so **two** callers read its finalized output.
  Only this one starts it. The chord caller
  `sync_edge_scheduling_to_invitation_invocation_skill` reads the *same* finalized output later, from a
  producer that has long since finished; it does **not** re-run scheduling, and must not, because gate 5
  is *"once and outbound"* and a second creation act would produce a second meeting.
- **It invokes `MEETING_REPORT_PIPELINE_ORCHESTRATION`**, which has in-degree 1. No other caller reaches
  member 2, so there is no consumer-invocation contest here and no discharge-and-stop rule to state. The
  contest exists only at members 4, 5 and 6, and is resolved in those callers.

## why the read is load-bearing

The producer's **gate 5** *is* the hand-off — *"Hand on the reference AND the settings, together, once —
then stop"* — after which its involvement is over. The consumer's **step 2** is the receiving half and it
names the operand: *"Mint the run id, bind it to the meeting reference, fix the step order."* **Until the
producer has finalized there is nothing to bind a run id to**, and a run keyed to a half-settled reference
is keyed to a meeting that may not exist as described.

`together` is part of the finalization test, not a stylistic preference: the producer's own reason is that
*"a reference without its settings keys the run to a meeting whose collectability it cannot predict."* A
hand-off carrying the reference but not the settings is **not finalized** for this edge's purposes.

## Procedure (sync: finalize_then_read_before_proceed)

1. Invoke the producer [ZOOM_MEETING_SCHEDULING](../../../ZOOM_MEETING_SCHEDULING/SKILL.md) unchanged, and
   let it **finalize** its gate-5 hand-off. Finalized means the single outbound act is complete and carries
   **both** components: the meeting reference *and* the settings that travel with it. A reference handed
   without its settings, or an act still in progress, is not finalized and may not be read past.
2. Read that finalized output. The exact payload crossing this edge:
   - **the meeting reference** — `id` / `uuid` / `join_url` for a meeting that **now exists** — as *the
     thing a run can be keyed to*, and the one artifact in this chain *"that everything downstream is keyed
     to and nothing downstream can create"*;
   - **the settings that travelled with it in the same gate-5 act.**
3. Only then invoke the consumer
   [MEETING_REPORT_PIPELINE_ORCHESTRATION](../../../MEETING_REPORT_PIPELINE_ORCHESTRATION/SKILL.md)
   unchanged, passing the finalized reference and settings. It proceeds to its step 2 — mint the run id,
   **bind it to the meeting reference**, fix the step order — only on the strength of this read.
4. **Leave member 1's finalized output readable in place.** It is read a second time, directly and much
   later, by `sync_edge_scheduling_to_invitation_invocation_skill` at member 4. Nothing here may consume,
   move, summarise or overwrite it, and this caller does **not** relay it forward on member 1's behalf:
   only the settings component reaches member 3 and stops there, and the creation-time facts the chord
   carries have exactly one route, which is direct.

## Guarantee

`finalize_then_read_before_proceed` — the consumer proceeds only after the producer's output is finalized
and read. Payload: the meeting reference delivered in one complete outbound act, as the thing a run can be
keyed to, plus the settings that travel with it in the same gate-5 act. Adjacent pair, gap 1: the consumer
reads what the immediately preceding member just finalized.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> meeting_open_and_invite_invocation.md
- edge -> edge_scheduling_to_orchestration (1 -> 2, spine, gap 1, adjacent)
- producerSkill -> [ZOOM_MEETING_SCHEDULING](../../../ZOOM_MEETING_SCHEDULING/SKILL.md)
- consumerSkill -> [MEETING_REPORT_PIPELINE_ORCHESTRATION](../../../MEETING_REPORT_PIPELINE_ORCHESTRATION/SKILL.md)
- producerInvokedHere -> true (sole invocation point of member 1 in this composite)
- consumerInvokedHere -> true (member 2 has in-degree 1; no invocation contest)
- alsoReadsThisProducer -> [sync_edge_scheduling_to_invitation_invocation_skill](../sync_edge_scheduling_to_invitation_invocation_skill/SKILL.md)
- nextCaller -> [sync_edge_orchestration_to_jobstate_invocation_skill](../sync_edge_orchestration_to_jobstate_invocation_skill/SKILL.md)
- atomicSkillsUnchanged -> true
