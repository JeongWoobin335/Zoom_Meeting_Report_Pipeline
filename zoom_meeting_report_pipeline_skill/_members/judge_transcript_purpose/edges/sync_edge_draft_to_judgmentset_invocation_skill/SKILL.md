---
name: sync_edge_draft_to_judgmentset_invocation_skill
description: "Edge invocation caller for the sync edge E9 TRANSCRIPT_DERIVED_MINUTES_DRAFT -> AI_MEETING_JUDGMENT_SET_SCHEMA (Lane 1 forward skip past AI_MEETING_JUDGMENT_POLICY; consumer is JOIN-SHAPED ONLY, so there is NO barrier and NO ledger — and NO J3). E9 is TRANSITIVELY REDUNDANT for reachability — E9 = E8 composed with E10 — and NOT collapsible: it carries a requirement on the CONTAINER'S EXPRESSIVE POWER, asked of the FORM not of the text, where E8+E10 carry the judged claims. This caller discharges its read and STOPS WITHOUT INVOKING; the policy -> judgment-set caller invokes the consumer, passing both payloads. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_draft_to_judgmentset_invocation_skill

Caller skill owning the sync calling behavior of edge **E9** — an intra-lane **forward skip** inside Lane 1,
past `AI_MEETING_JUDGMENT_POLICY` — into the composite's **join-SHAPED-ONLY** consumer. It does not modify
the atomic skills; it sequences them and preserves `finalize_then_read_before_proceed`.

## the consumer is JOIN-SHAPED ONLY — there is NO barrier here, and NO J3

`AI_MEETING_JUDGMENT_SET_SCHEMA` has **in-degree 2** (E9 here, E10 from the policy), so it is
**join-SHAPED**. That is the whole of what its shape establishes.

**It is NOT join-BEHAVED, and this caller must never be written as if it were.**

- **The clause tested:** *two or more incoming edges **from different groups***, applied through the
  decomposition-independent reduction — *a lane is a chain; a chain can never hold two incomparable members;
  so "producers in different groups" ⟺ at least two producers are mutually incomparable.*
- **It FAILS on the merits.** The single `C(2,2) = 1` producer pair is **COMPARABLE**:
  `TRANSCRIPT_DERIVED_MINUTES_DRAFT → AI_MEETING_JUDGMENT_POLICY` is **E8**, a direct edge, so the policy's
  only producer is this edge's producer and an ancestor of it. Both lie on **one chain**.
- **A "wait for both" here would be VACUOUS, not merely redundant.** The policy is this producer's
  descendant, so it can never be in flight while this producer is still running, and **its finalization
  entails this producer's**. Waiting would be waiting for an event that has already happened.
- **Verified stable under the cover's non-uniqueness**, so the verdict does not rest on which minimum chain
  cover was written: a 3-cover exists that splits the two producers, and the verdict is unchanged under it,
  for a reason about the **order** rather than the cover. Splitting comparable members across lanes creates
  a lane boundary where no concurrency exists; **it does not create a join.**

**This is a SUBSTANTIVE failure, not a vacuous one, and it must not be paraphrased as "no groups, so no
join."** In `credential_access_foundation`, `meeting_open_and_invite` and `bot_join_and_capture` the second
clause was *unsatisfiable* — one group existed and "different groups" could not be asked. **That escape is
unavailable here: three groups exist.** The clause was asked, and it failed because this node's two
producers lie on one chain.

**Therefore: no ledger is opened at this consumer, no slot is defined, and no third barrier exists.
THERE IS NO J3. The composite has exactly TWO barriers — J1 and J2 — and a reader who counts three has
miscounted.** Barrier accounting: `{E1,E2,E3}` at J1 (3) · `{E4,E5,E6,E7}` at J2 (4) · `{E8, E9, E10}` under
**no** barrier (3). `3 + 4 + 3 = 10`.

## no barrier means NO BARRIER — it does NOT mean fewer obligations

**E9 and E10 both remain dependencies, both remain ordered, and both remain full
`finalize_then_read_before_proceed` handoffs inside the count of ten.** *Join-shaped-only* removes a
barrier; it removes nothing from either guarantee, and the two edges may not be reordered or merged.

## E9 IS TRANSITIVELY REDUNDANT, AND IT IS NOT COLLAPSIBLE

`E9 = E8∘E10`. The transitive reduction is `{E1, E2, E3, E7, E8, E10}`; E9 is not in it. **A caller
generated from the ordering skeleton would not exist. It would be wrong.**

**The ground, stated by the edge file directly:** *"E9 is not a transitive shortcut of E8+E10 — one
constrains what the container must be able to represent, the other supplies what it carries."*

- The requirement is asked **of the FORM, not of the text** — *"Run the pair test — and ask it of the FORM,
  not of the text"* — so it is **independent of which judgments happened to survive the policy**. Whether a
  `decisions` judgment survived this run does not change whether the form must be able to say *no decision
  was recorded*.
- **Routing it through the policy would change its category, not shorten its path**: it would become a fact
  about this run's output rather than a constraint on the container.
- The producer is explicitly **not a schema** (*"The requirement is that the form be **able to say** four
  things; which form, and how, is not fixed here"*), and the consumer is **the only declared container in
  the suite** — so the requirement has **nowhere else to land**.
- The producer's own refusal of the substitute closes it: relying on human review fails because *"review
  reads the emitted form, so whatever the form could not represent is already gone."*

**Collapse this edge and the four-pair expressive-power requirement is deleted** — the one thing the suite
records as having nowhere else to land.

## this caller DISCHARGES AND STOPS — it does not invoke the consumer

A member must be invoked **exactly once**, and `AI_MEETING_JUDGMENT_SET_SCHEMA` has two inbound edges with
**no ledger** to decide the invoker dynamically. So the invoker is **designated by construction**:

> **Decision: THIS caller discharges guarantee E9 and STOPS without invoking.
> [sync_edge_policy_to_judgmentset_invocation_skill](../sync_edge_policy_to_judgmentset_invocation_skill/SKILL.md)
> invokes `AI_MEETING_JUDGMENT_SET_SCHEMA`, passing BOTH payloads.**

**Why static designation is sound HERE and unsound at J1 and J2.** It is sound precisely because the two
producers are **comparable**: the policy cannot finalize before this producer has, so the two reads can be
ordered by construction and no ledger is needed to discover the last arrival. At J1 and J2 the producers are
**incomparable**, arrival order is genuinely undetermined, and designating an invoker in advance would
re-introduce arrival-triggered starting under another name — which is why those two barriers release
dynamically instead. **This is the `meeting_open_and_invite` pattern, applied at the one node in this
composite where its precondition actually holds.**

## the producer is NOT re-invoked here

`TRANSCRIPT_DERIVED_MINUTES_DRAFT` was invoked exactly once, by whichever J2-feeding caller completed the J2
ledger. This caller reads the **same member's finalized output** for a **different payload** than E8's: a
requirement on a **form** here, claims about **this material** there. One invocation, two reads.

## Procedure (sync: finalize_then_read_before_proceed; no barrier, discharge-and-stop)

1. **Do not invoke the producer.**
   [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../../../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md) was invoked
   exactly once already. Confirm instead that its output is **FINALIZED**.
2. **READ that finalized output DIRECTLY** — not through
   [AI_MEETING_JUDGMENT_POLICY](../../../AI_MEETING_JUDGMENT_POLICY/SKILL.md), which carries judged claims
   and not this. The exact payload — **a requirement on the container's expressive power, not a value**:
   - the **four pairs**, each state sayable AND distinguishable from the state it would collapse into —
     *no decision was recorded* ≠ *no decision section was produced* · *no identified owner* ≠ *omitting the
     item* · *this speaker could not be identified* ≠ a named speaker · *attendance is not derivable from
     the audio* ≠ an attendance list — at **three states, not two**;
   - the **per-entry standing-on** requirement, at the grain that survives *"lifting one entry out of the
     document and reading it alone"*;
   - the **ungroundable field sites**, to be carried **marked open rather than filled**;
   - the **standing declaration** — *official of nothing*; the defeater is **standing**, not accuracy.
3. **Mark guarantee E9 discharged**, carrying the payload just read, and hand it to
   [sync_edge_policy_to_judgmentset_invocation_skill](../sync_edge_policy_to_judgmentset_invocation_skill/SKILL.md).
4. **STOP. Do not invoke the consumer.** No ledger is evaluated, because none exists here. This caller is
   not the invoker.
5. **Do not open a barrier, and do not name a J3.** The consumer is join-shaped only, on the merits.
6. **No return edge.** `AI_MEETING_JUDGMENT_SET_SCHEMA -> AI_MEETING_JUDGMENT_POLICY` was **refused** (R10)
   and `AI_MEETING_JUDGMENT_SET_SCHEMA -> OUTPUT_PURPOSE_CLASSIFICATION` was **refused** (R2, with the
   contrary claim carried beside it and neither resolved). Nothing is reinstated here.

## Guarantee

`finalize_then_read_before_proceed` — **transitively redundant for reachability, payload-distinct, under no
barrier, and its own guarantee.** The producer finalizes the expressive-power requirement; this caller reads
it **directly**, never through the policy; the consumer proceeds to type its arrays and carry its fields
only afterwards. **NOT discharged by `E8 + E10`.** This caller discharges and stops; the paired caller
invokes.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> judge_transcript_purpose_invocation.md
- reads -> judge_transcript_purpose_edge.md (payload E9, Findings 4), judge_transcript_purpose_sync.md (guarantee E9), judge_transcript_purpose_async.md (join-SHAPED-ONLY verdict), judge_transcript_purpose_mode.md
- edge -> E9 TRANSCRIPT_DERIVED_MINUTES_DRAFT -> AI_MEETING_JUDGMENT_SET_SCHEMA (sync, Lane 1 forward skip past the policy; transitively redundant, payload-distinct; NOT in the transitive reduction; under NO barrier)
- transitivelyRedundant -> true (E9 = E8 o E10) — and NOT collapsible; it constrains what the container must be able to REPRESENT, where E8+E10 supply what it CARRIES
- consumerJoinStatus -> JOIN-SHAPED ONLY, NOT join-BEHAVED; producers comparable via E8; NO barrier, NO ledger, NO J3
- producerSkill -> [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../../../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md)
- consumerSkill -> [AI_MEETING_JUDGMENT_SET_SCHEMA](../../../AI_MEETING_JUDGMENT_SET_SCHEMA/SKILL.md)
- producerInvokedHere -> false
- producerInvokedBy -> whichever J2-feeding caller COMPLETED the J2 ledger (not decidable in advance)
- consumerInvokedHere -> false (discharge-and-stop; the paired caller invokes)
- pairedCallerAtThisConsumer -> [sync_edge_policy_to_judgmentset_invocation_skill](../sync_edge_policy_to_judgmentset_invocation_skill/SKILL.md)
- feedsJoin -> none (join-shaped only)
- sameProducerOtherEdge -> [sync_edge_draft_to_policy_invocation_skill](../sync_edge_draft_to_policy_invocation_skill/SKILL.md) (E8; different payload, no re-invocation)
- atomicSkillsUnchanged -> true
