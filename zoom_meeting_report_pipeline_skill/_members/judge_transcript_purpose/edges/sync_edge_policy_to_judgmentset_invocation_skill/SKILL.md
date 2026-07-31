---
name: sync_edge_policy_to_judgmentset_invocation_skill
description: "Edge invocation caller for the sync edge E10 AI_MEETING_JUDGMENT_POLICY -> AI_MEETING_JUDGMENT_SET_SCHEMA (Lane 1, adjacent; consumer is JOIN-SHAPED ONLY, so there is NO barrier and NO ledger — and NO J3). It reads the FINALIZED surviving judgments, the review_items each with the trigger that fired, and the dropped_claims each recorded against the clause it failed — and it is the SINGLE INVOKING CALLER at this consumer, invoking it once with BOTH payloads after the E9 caller has discharged and stopped. Static designation is sound here, and only here, because the two producers are COMPARABLE via E8. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_policy_to_judgmentset_invocation_skill

Caller skill owning the sync calling behavior of edge **E10** — Lane 1, adjacent, the composite's terminal
handoff, and the **single invoking caller** at `AI_MEETING_JUDGMENT_SET_SCHEMA`. It does not modify the
atomic skills; it sequences them and preserves `finalize_then_read_before_proceed`.

## the consumer is JOIN-SHAPED ONLY — NO barrier, NO ledger, NO J3

`AI_MEETING_JUDGMENT_SET_SCHEMA` has **in-degree 2** (E9 and this edge), so it is **join-SHAPED**. **It is
NOT join-BEHAVED.**

- **The clause — *two or more incoming edges from different groups* — FAILS on the merits.** Its single
  producer pair is **COMPARABLE**: `TRANSCRIPT_DERIVED_MINUTES_DRAFT → AI_MEETING_JUDGMENT_POLICY` is
  **E8**, a direct edge. Both producers lie on **one chain**, and a chain is one lane in every minimum
  cover.
- **A "wait for both" here would be VACUOUS, not merely redundant.** This edge's producer is the other
  producer's descendant, so **this producer's finalization entails the other's**. There is no event left to
  wait for.
- **Checked against the cover's non-uniqueness**, so the verdict does not rest on the cover chosen:
  splitting comparable members across lanes creates a lane boundary where no concurrency exists; it does not
  create a join.
- **This is a SUBSTANTIVE failure, not the unsatisfiable-clause case** of `credential_access_foundation`,
  `meeting_open_and_invite` and `bot_join_and_capture`, where only one group existed. **Three groups exist
  here.** The clause was asked and it failed.

**THERE IS NO J3. The composite has exactly TWO barriers — J1 and J2.** Barrier accounting:
`{E1,E2,E3}` at J1 (3) · `{E4,E5,E6,E7}` at J2 (4) · `{E8, E9, E10}` under **no** barrier (3).
`3 + 4 + 3 = 10`. **E9 and E10 are not a barrier pair and must not be mistaken for one.**

## no barrier does NOT mean fewer obligations

**E9 and E10 both remain dependencies, both remain ordered, and both remain full
`finalize_then_read_before_proceed` handoffs inside the count of ten.** And **E9 is not a transitive
shortcut of `E8 + E10`**: it carries the four-pair expressive-power requirement — *what the container must
be able to represent* — where this edge carries *what the container carries*. **Collapsing them would delete
the one requirement the suite records as having nowhere else to land.**

## consumer-invocation: THIS CALLER INVOKES, AND IT IS THE ONLY ONE THAT DOES

A member must be invoked **exactly once**, and there is **no ledger** here to decide the invoker
dynamically.

> **Decision: THIS caller invokes `AI_MEETING_JUDGMENT_SET_SCHEMA`.
> [sync_edge_draft_to_judgmentset_invocation_skill](../sync_edge_draft_to_judgmentset_invocation_skill/SKILL.md)
> discharges guarantee E9 and STOPS without invoking.**

**Why static designation is sound HERE, and only here.** It is sound precisely because the two producers are
**comparable**: `AI_MEETING_JUDGMENT_POLICY` cannot finalize before `TRANSCRIPT_DERIVED_MINUTES_DRAFT` has,
so this caller is by construction the later of the two and the ordering needs no discovery. **At J1 and J2
the producers are incomparable, arrival order is genuinely undetermined, and this pattern is refused there**
— those barriers release dynamically, to whichever caller completes the ledger. **The distinction is the
producers' comparability, and nothing else.**

**And the trap that comes with it, named:** the fact that this producer's finalization entails the other's
would tempt a reader into concluding that E9's guarantee is discharged for free. **It is not.** *Entails
that it ran* is not *was read*. E9's read is performed explicitly, by its own caller, and handed here.

## the producer is NOT re-invoked here

`AI_MEETING_JUDGMENT_POLICY` was invoked exactly once, by
[sync_edge_draft_to_policy_invocation_skill](../sync_edge_draft_to_policy_invocation_skill/SKILL.md) (E8).
This caller reads its finalized output.

## why finalize-then-read is load-bearing here rather than bookkeeping

Both endpoints fence the boundary. The producer's step 9: *"**Refuse to shape the container** —
`judgment_set_id`, `schema_version`, `judgments[]`, `review_items[]`, `dropped_claims[]` belong to the
judgment-set schema (22)."* The consumer is *"the box the judgment policy emits"* and *"can never validate
that a judgment is warranted — only that it arrived intact"*.

**A judgment read before the clause test finishes is a claim whose survival is not yet decided, and the
container has no way to tell that from one that passed.** The drop records are the sharpest case: the array
must carry the clause each claim failed, because *"without it, the array records that something was dropped
and destroys the only fact that made it worth recording."*

## Procedure (sync: finalize_then_read_before_proceed; no barrier; single invoking caller)

1. **Do not invoke the producer.**
   [AI_MEETING_JUDGMENT_POLICY](../../../AI_MEETING_JUDGMENT_POLICY/SKILL.md) was invoked exactly once
   already, by the E8 caller. Confirm instead that its output is **FINALIZED** — that its clause test has
   finished, not merely started.
2. **READ that finalized output.** The exact payload:
   - the **judgment objects that survived** — one `category` from the nine, `evidence_refs` resolving to
     real units, the **claim's** `confidence` (never a transcription number), `inference_level` on the other
     axis, and a `review_status` from the emitter's **three**;
   - the **`review_items[]`, each with the trigger that fired**;
   - the **`dropped_claims[]`, each recorded against the clause it failed**;
   - `policy.policy_version`, as the container's policy stamp.
3. **Confirm that
   [sync_edge_draft_to_judgmentset_invocation_skill](../sync_edge_draft_to_judgmentset_invocation_skill/SKILL.md)
   has already discharged guarantee E9** — the expressive-power requirement has been read from
   `TRANSCRIPT_DERIVED_MINUTES_DRAFT`'s finalized output — **and has stopped without invoking.** Its
   producer having merely *run* does not discharge it; the read does.
4. **Invoke the consumer exactly once**, UNCHANGED:
   [AI_MEETING_JUDGMENT_SET_SCHEMA](../../../AI_MEETING_JUDGMENT_SET_SCHEMA/SKILL.md), passing **both**
   payloads — the expressive-power requirement discharged by the E9 caller, and this finalized judgment
   payload. **Either alone is insufficient: a container that carries the payload but cannot represent the
   four absences has already lost them.**
5. **Never widen the enum.** The consumer declares the emitter's **three** `review_status` values and
   **never widens to `approved`**, so nothing crossing this edge may carry an approval nothing performed. A
   widened enum is *"a well-formed lie, produced by a schema being helpful."*
6. **Nothing else enters the container.** `OUTPUT_PURPOSE_CLASSIFICATION -> AI_MEETING_JUDGMENT_SET_SCHEMA`
   was **refused** (R4): **nine in, nine out** is the invariant, and landing the purpose selection there
   would require inventing a tenth field. The selection travels in the composite's emitted judgment document
   **beside** the container, not inside it.
7. **The composite ends at the container's door.** `AI_MEETING_JUDGMENT_SET_SCHEMA` has **out-degree 0**;
   its consumer is `MEETING_REPORT_SCHEMA`, which the suite **dropped** and holds **outside**. That is a
   **boundary, not an edge**, and no caller is generated for it. The duty owed across it — the container
   must be resolvable *"by reading this file only"*, so *"node 24 must never have to open node 21's
   document"* — is discharged by the consumer's own procedure, not by this caller.
8. **No return edge.** `AI_MEETING_JUDGMENT_SET_SCHEMA -> AI_MEETING_JUDGMENT_POLICY` was **refused** (R10):
   the container *"ends when the payload is handed over"* and the policy *"refuse[s] to shape the
   container."* Both abstain; the payload runs one way.

## Guarantee

`finalize_then_read_before_proceed` — the producer finalizes the surviving judgments, the triggers and the
clause-stamped drops; this caller reads them finalized; the consumer proceeds to carry them only afterwards.
**Consumer join-SHAPED only: no barrier, no ledger, no J3.** This caller invokes the consumer exactly once,
with both payloads; the E9 caller discharges and stops.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> judge_transcript_purpose_invocation.md
- reads -> judge_transcript_purpose_edge.md (payload E10), judge_transcript_purpose_sync.md (guarantee E10), judge_transcript_purpose_async.md (join-SHAPED-ONLY verdict, barrier accounting), judge_transcript_purpose_mode.md
- edge -> E10 AI_MEETING_JUDGMENT_POLICY -> AI_MEETING_JUDGMENT_SET_SCHEMA (sync, Lane 1, adjacent; in the transitive reduction; under NO barrier)
- consumerJoinStatus -> JOIN-SHAPED ONLY, NOT join-BEHAVED; producers comparable via E8; NO barrier, NO ledger, NO J3
- producerSkill -> [AI_MEETING_JUDGMENT_POLICY](../../../AI_MEETING_JUDGMENT_POLICY/SKILL.md)
- consumerSkill -> [AI_MEETING_JUDGMENT_SET_SCHEMA](../../../AI_MEETING_JUDGMENT_SET_SCHEMA/SKILL.md)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_draft_to_policy_invocation_skill](../sync_edge_draft_to_policy_invocation_skill/SKILL.md)
- consumerInvokedHere -> true (the single invoking caller at this consumer; statically designated, sound because the producers are COMPARABLE)
- pairedCallerAtThisConsumer -> [sync_edge_draft_to_judgmentset_invocation_skill](../sync_edge_draft_to_judgmentset_invocation_skill/SKILL.md) (discharges E9 and stops)
- feedsJoin -> none (join-shaped only)
- downstreamBoundary -> MEETING_REPORT_SCHEMA, dropped by the suite and held OUTSIDE the composite; a boundary, not an edge, and no caller exists for it
- atomicSkillsUnchanged -> true
