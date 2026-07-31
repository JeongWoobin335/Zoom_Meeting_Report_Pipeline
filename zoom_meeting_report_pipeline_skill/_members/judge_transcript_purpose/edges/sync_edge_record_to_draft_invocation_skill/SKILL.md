---
name: sync_edge_record_to_draft_invocation_skill
description: "Edge invocation caller for the sync edge E4 MEETING_MINUTES_RECORD -> TRANSCRIPT_DERIVED_MINUTES_DRAFT (Lane 1 forward skip past OUTPUT_PURPOSE_CLASSIFICATION; feeds barrier J2 as slot J2.a). E4 is TRANSITIVELY REDUNDANT for reachability — E4 = E1 composed with E7 — and NOT collapsible, because the intermediate node emits a DECISION and never held the prescribed-acts inventory: a node that emits a decision cannot forward a payload it never held. It does not re-invoke the producer, reads the FINALIZED record standard directly, fills its J2 slot, and STOPS unless the four-slot ledger is complete. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_record_to_draft_invocation_skill

Caller skill owning the sync calling behavior of edge **E4** — an intra-lane **forward skip** inside Lane 1,
past `OUTPUT_PURPOSE_CLASSIFICATION` — and **slot J2.a** of the composite's second wait-for-all barrier. It
does not modify the atomic skills; it sequences them and preserves `finalize_then_read_before_proceed`.

## E4 IS TRANSITIVELY REDUNDANT, AND IT IS NOT COLLAPSIBLE

`E4 = E1∘E7`. The transitive reduction of this DAG is the six edges `{E1, E2, E3, E7, E8, E10}`, and E4 is
not among them. **A caller generated from the ordering skeleton would not exist. It would be wrong.**

**Reachability redundancy is not payload redundancy.** What the reduction measures is *ordering* — whether
dropping the edge would change which member may run before which. It measures nothing about *what arrives*.

**The ground, stated by the members themselves.** `OUTPUT_PURPOSE_CLASSIFICATION` *"is the only node whose
output is a decision rather than a payload"*, and what travels on E7 is *"the decision, and only the
decision"* — because **a node that emits a decision cannot forward a payload it never held**. The
prescribed-acts inventory was never in the classifier's hands as a thing to pass on; it was in its hands as
a thing to check **against**.

**What is lost if this edge is folded away:** the consumer's step 6 field walk **has no inventory to walk**
for the one route that has no schema destination, and its step 3 has nothing to declare a defeater from.
Both endpoints fence the other's question out by name — the consumer: *"What the record itself must be is
not this skill's question; it is this chain's `follows`, and it was settled before this one was authored"*;
the producer: what a pipeline may emit *"is not this skill's: it is element 2's, and it is the reason
element 2 exists."* **Neither can reconstruct the other's payload, so the read is irreplaceable.**

**Position is not satisfaction.** Being ordered after `MEETING_MINUTES_RECORD` guarantees only that it
*ran*. *Ran* is not *was read*, and the intervening classifier does not carry the payload forward on the
consumer's behalf.

## this IS a join-feeding caller — it does not invoke its consumer on arrival

`TRANSCRIPT_DERIVED_MINUTES_DRAFT` has **in-degree 4**, the highest in the graph, and 3 of its 6 producer
pairs are incomparable. The barrier is **real**, and its content is **coverage, not delay**.

**What stops this caller invoking on its own arrival.** After discharging its read it marks slot `J2.a` in
the ledger owned by
[async_edge_join_j2_invocation_skill](../async_edge_join_j2_invocation_skill/SKILL.md) and **evaluates the
whole ledger**. If `J2.b` (E5), `J2.c` (E6) or `J2.d` (E7) is outstanding, **it stops**. It invokes **only
if it is the caller that completes the ledger**.

And the inverse trap, specific to a redundant edge: *"E7 already forces the ordering, so my slot is
implied"* — **refused.** That would substitute an inference about **payload** for a read, and in this
composite that inference is provably false.

## the producer is NOT re-invoked here

`MEETING_MINUTES_RECORD` was invoked exactly once, by
[sync_edge_record_to_classifier_invocation_skill](../sync_edge_record_to_classifier_invocation_skill/SKILL.md)
(E1), at fan-out F0. This caller reads the **same member's finalized output** for a **different payload**: a
gate input there, a **standard** here. One invocation, two reads.

## why finalize-then-read is load-bearing here rather than bookkeeping

The consumer's step 6 walks a field set it does not own and cannot supply — it is explicitly *not* a schema.
For the `meeting_minutes` route there is no schema destination at all, so the field set is a **standard**,
and this producer is the only member that declares it. The producer's standing/fixity fact — *"no writer can
produce approved minutes"* — is what the consumer's step 3 declares its defeater from: *official of
nothing*, the defeater being **standing**, not accuracy.

## Procedure (sync: finalize_then_read_before_proceed; join-feeding, forward skip)

1. **Do not invoke the producer.** [MEETING_MINUTES_RECORD](../../../MEETING_MINUTES_RECORD/SKILL.md) was
   invoked once already, by the E1 caller. Confirm instead that its output is **FINALIZED**.
2. **READ that finalized output DIRECTLY** — not the classifier's decision, not a purpose name. The exact
   payload:
   - the **record standard**: the prescribed-acts inventory as the **field set the consumer's step 6
     walks** for the route that has no schema destination;
   - the **prohibition list welded to its ground** — never the secretary's opinion · **do not summarize a
     speaker's remarks** · not the seconder's name;
   - the **subject answer**;
   - the **standing/fixity fact** *"no writer can produce approved minutes"*.
3. **Fill slot `J2.a`** in the J2 ledger, carrying the payload just read.
4. **Evaluate the whole ledger.** If `J2.b`, `J2.c` or `J2.d` is outstanding, **STOP here.**
5. **Only if this caller completes the ledger**, invoke
   [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../../../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md) **exactly once**,
   UNCHANGED, passing **all four** payloads together — three menus and the decision.
6. **No return edge.** `TRANSCRIPT_DERIVED_MINUTES_DRAFT -> MEETING_MINUTES_RECORD` was **refused** (R1):
   the producer fences the successor's question out — *"Do NOT use to decide what a system may emit, or what
   an emission's standing is"* — so nothing crosses back. This caller writes nothing into the standard.

## Guarantee

`finalize_then_read_before_proceed` — **transitively redundant for reachability, payload-distinct, and its
own guarantee.** The producer finalizes the record standard; this caller reads it **directly**, not through
the classifier; the consumer proceeds only afterwards. **NOT discharged by `E1 + E7`.** Discharging this
read entitles this caller to fill one slot, not to start the consumer.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> judge_transcript_purpose_invocation.md
- reads -> judge_transcript_purpose_edge.md (payload E4), judge_transcript_purpose_sync.md (guarantee E4), judge_transcript_purpose_async.md (J2), judge_transcript_purpose_mode.md
- edge -> E4 MEETING_MINUTES_RECORD -> TRANSCRIPT_DERIVED_MINUTES_DRAFT (sync, Lane 1 forward skip past the classifier; transitively redundant, payload-distinct; NOT in the transitive reduction)
- transitivelyRedundant -> true (E4 = E1 o E7) — and NOT collapsible; a node that emits a decision cannot forward a payload it never held
- producerSkill -> [MEETING_MINUTES_RECORD](../../../MEETING_MINUTES_RECORD/SKILL.md)
- consumerSkill -> [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../../../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_record_to_classifier_invocation_skill](../sync_edge_record_to_classifier_invocation_skill/SKILL.md)
- consumerInvokedHere -> only if this caller COMPLETES the J2 ledger; never on its own arrival
- feedsJoin -> J2, slot J2.a
- barrierOwner -> [async_edge_join_j2_invocation_skill](../async_edge_join_j2_invocation_skill/SKILL.md)
- siblingSlotCallers -> [sync_edge_eduschema_to_draft_invocation_skill](../sync_edge_eduschema_to_draft_invocation_skill/SKILL.md), [sync_edge_devschema_to_draft_invocation_skill](../sync_edge_devschema_to_draft_invocation_skill/SKILL.md), [sync_edge_classifier_to_draft_invocation_skill](../sync_edge_classifier_to_draft_invocation_skill/SKILL.md)
- atomicSkillsUnchanged -> true
