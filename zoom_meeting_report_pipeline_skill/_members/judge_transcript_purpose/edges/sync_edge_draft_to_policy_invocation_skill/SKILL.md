---
name: sync_edge_draft_to_policy_invocation_skill
description: "Edge invocation caller for the sync edge E8 TRANSCRIPT_DERIVED_MINUTES_DRAFT -> AI_MEETING_JUDGMENT_POLICY (Lane 1, adjacent; under NO barrier). It invokes the producer's downstream consumer directly, because AI_MEETING_JUDGMENT_POLICY has in-degree 1 — no barrier applies and none is imported. It reads the FINALIZED marked section walk, with every required field marked ungroundable BEFORE emission, and delivers it at the point of assertion, because afterwards an invented value and a derived value are the same string. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_draft_to_policy_invocation_skill

Caller skill owning the sync calling behavior of edge **E8** — Lane 1, adjacent, and the first of the three
edges that sit under **no barrier**. It does not modify the atomic skills; it sequences them and preserves
`finalize_then_read_before_proceed`.

## this is NOT a join-feeding caller

`AI_MEETING_JUDGMENT_POLICY` has **in-degree 1**. E8 is its only inbound edge, so **this caller invokes its
own consumer directly** on the strength of its own single discharged read. **No barrier applies, and none is
imported.**

E8 is unbarriered because Lane 1 is internally **totally ordered** — not because it carries less. Barrier
accounting for the composite: `{E1, E2, E3}` at J1 (3) · `{E4, E5, E6, E7}` at J2 (4) · `{E8, E9, E10}`
under no barrier (3). **`3 + 4 + 3 = 10`.**

## the producer is NOT re-invoked here

`TRANSCRIPT_DERIVED_MINUTES_DRAFT` was invoked exactly once — by whichever of the four J2-feeding callers
completed the **J2** ledger, which is not decidable in advance. This caller reads its finalized output.

Its second out-edge, **E9** (`TDMD → AI_MEETING_JUDGMENT_SET_SCHEMA`), is held by
[sync_edge_draft_to_judgmentset_invocation_skill](../sync_edge_draft_to_judgmentset_invocation_skill/SKILL.md),
which **does not re-invoke the producer** and carries an entirely different payload — a requirement on a
form, not claims about this material. One invocation, two reads.

## why finalize-then-read is the whole point of this edge

The consumer is *"PART B — APPLICATION (at the point of assertion, per judgment)"*, and *"it must be present
at the moment of assertion, because afterwards there is only the claim, its citation, and no way back."*

Each **required** section arrives as an **assertion about this material** for the clause test — requiring a
`결정사항` section asserts that a decision was recorded. Each **ungroundable mark** arrives as the fact that
the assertion has **no warrant**. The marks are what let the consumer's *"No evidence ⇒ dropped, or
`open_note` + `needs_review`"* fire instead of a value being invented.

**Read them late and the producer's own rule bites:** *"after emission an invented value and a derived value
are the same string."* This producer is the **only** member that produces claims about this material — the
others produce a standard, two menus, gate verdicts and a decision — so there is no second source for what
the clause test rules on.

## Procedure (sync: finalize_then_read_before_proceed; no barrier)

1. **Do not invoke the producer.**
   [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../../../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md) was invoked
   exactly once already, by whichever J2-feeding caller completed the J2 ledger. Confirm instead that its
   output is **FINALIZED**.
2. **READ that finalized output.** The exact payload:
   - the **marked section walk** — for the selected kind, which sections and fields the material requires;
   - **every required field marked ungroundable BEFORE emission**, each *required* section standing as an
     assertion about this material and each mark standing as the fact that the assertion has no warrant.
3. **Deliver it at the point of assertion.** The read must land before the clause test runs, not after —
   this is the only moment the marks can do anything, and there is no way back afterwards.
4. **Invoke the consumer exactly once**, UNCHANGED:
   [AI_MEETING_JUDGMENT_POLICY](../../../AI_MEETING_JUDGMENT_POLICY/SKILL.md). In-degree 1: no ledger, no
   slot, no wait.
5. **Do not widen anything.** The consumer *"Refuse[s] to rewrite content. The nine categories, the bands,
   the triggers are given"*, and refuses *"to widen the set to fit a claim worth keeping — that lets the
   output choose its own permission, which is no rule at all."* This caller passes claims; it edits no cell
   of the table.
6. **No return edge.** `AI_MEETING_JUDGMENT_POLICY -> TRANSCRIPT_DERIVED_MINUTES_DRAFT` was **refused**
   (R9): the expressive-power requirement is stated of the **FORM, not of the text**, so whether a
   `decisions` judgment survived this run does not change what the form must be able to say. No judgment
   output crosses back.
7. **No gate verdict or menu enters here.** `EDUCATION_MATERIAL_SCHEMA` / `DEVELOPMENT_DRAFT_SCHEMA` /
   `MEETING_MINUTES_RECORD -> AI_MEETING_JUDGMENT_POLICY` were all **refused** (R8): a gate verdict is a
   **routing** verdict and never enters the report, and *"Reading that menu is not filling it."* The
   assertions appear only when a menu is walked — which is this edge's payload and nothing else's.

## Guarantee

`finalize_then_read_before_proceed` — the producer finalizes the marked section walk with its ungroundable
marks intact; this caller reads it finalized and delivers it **at the point of assertion**; the consumer
proceeds to its clause test only afterwards. **In-degree 1: this caller invokes its consumer directly, and
no barrier is imported.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> judge_transcript_purpose_invocation.md
- reads -> judge_transcript_purpose_edge.md (payload E8), judge_transcript_purpose_sync.md (guarantee E8), judge_transcript_purpose_async.md (barrier accounting), judge_transcript_purpose_mode.md
- edge -> E8 TRANSCRIPT_DERIVED_MINUTES_DRAFT -> AI_MEETING_JUDGMENT_POLICY (sync, Lane 1, adjacent; in the transitive reduction; under NO barrier)
- producerSkill -> [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../../../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md)
- consumerSkill -> [AI_MEETING_JUDGMENT_POLICY](../../../AI_MEETING_JUDGMENT_POLICY/SKILL.md)
- producerInvokedHere -> false
- producerInvokedBy -> whichever J2-feeding caller COMPLETED the J2 ledger (not decidable in advance)
- consumerInvokedHere -> true (in-degree 1; no barrier)
- feedsJoin -> none
- sameProducerOtherEdge -> [sync_edge_draft_to_judgmentset_invocation_skill](../sync_edge_draft_to_judgmentset_invocation_skill/SKILL.md) (E9; different payload, no re-invocation)
- atomicSkillsUnchanged -> true
