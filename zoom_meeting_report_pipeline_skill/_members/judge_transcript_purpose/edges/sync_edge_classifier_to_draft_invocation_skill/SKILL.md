---
name: sync_edge_classifier_to_draft_invocation_skill
description: "Edge invocation caller for the sync edge E7 OUTPUT_PURPOSE_CLASSIFICATION -> TRANSCRIPT_DERIVED_MINUTES_DRAFT (Lane 1, adjacent; feeds barrier J2 as slot J2.d). It carries THE DECISION AND ONLY THE DECISION — the selected purpose with its confidence and evidence list and any unroutable mark, or which of the four declines fired — and deliberately NOT the menus, which arrive directly by E4/E5/E6 because a node that emits a decision cannot forward a payload it never held. Its slot may never be treated as standing in for the other three: J2 has four slots, not one. It does not re-invoke the producer, fills its J2 slot, and STOPS unless the four-slot ledger is complete. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_classifier_to_draft_invocation_skill

Caller skill owning the sync calling behavior of edge **E7** — Lane 1's adjacent handoff from the classifier
into the pre-emission field walk, and **slot J2.d** of the composite's second wait-for-all barrier. It does
not modify the atomic skills; it sequences them and preserves `finalize_then_read_before_proceed`.

## what this edge carries, and what it deliberately does NOT

**It carries the decision, and only the decision.** `OUTPUT_PURPOSE_CLASSIFICATION` *"is the only node whose
output is a decision rather than a payload"*.

**It does NOT carry the menus.** The three menus reach the consumer **directly**, by E4, E5 and E6, and this
caller must never be read as standing in for them: **a node that emits a decision cannot forward a payload
it never held.** The classifier held each menu only as the thing its confirm test ran **against** — never as
something to pass on.

## THIS SLOT MAY NEVER BE TREATED AS THE WHOLE LEDGER

This is the specific trap at J2, and it is this caller's job to refuse it.

**The true observation:** because `OUTPUT_PURPOSE_CLASSIFICATION` is a descendant of all three sources
(E1, E2, E3), waiting on E7 alone **already entails** that `MEETING_MINUTES_RECORD`,
`EDUCATION_MATERIAL_SCHEMA` and `DEVELOPMENT_DRAFT_SCHEMA` have finalized. J2 therefore adds **no temporal
delay** beyond what this edge already forces — which is exactly the sense in which E4, E5 and E6 are
reachability-redundant.

**The false conclusion, refused here:** *"so the other three slots are implied and the ledger reduces to
mine."* **Narrowing J2 to E7 alone would be a payload inference**, and payload is not a caller's to infer.
The barrier's content is **coverage, not delay**: four distinct, non-substitutable payloads — the record
standard's inventory, the ten-field form, the twelve-field form, and this decision saying **which** of them
is being walked. A ledger that dropped one as "implied" would assert that this producer hands on a menu it
never received. It does not.

**Ran is not read**, and this caller is where the difference is most tempting to lose.

## this IS a join-feeding caller — it does not invoke its consumer on arrival

`TRANSCRIPT_DERIVED_MINUTES_DRAFT` has **in-degree 4**, and 3 of its 6 producer pairs are incomparable.

**What stops this caller invoking on its own arrival.** After discharging its read it marks slot `J2.d` in
the ledger owned by [async_edge_join_j2_invocation_skill](../async_edge_join_j2_invocation_skill/SKILL.md)
and **evaluates the whole ledger**. If `J2.a` (E4), `J2.b` (E5) or `J2.c` (E6) is outstanding, **it stops**.

**And it is not designated the invoker in advance**, even though its producer necessarily finalizes last
among the four. Producer *finalization* order is not caller *discharge* order: the three menu callers may
read at any time after their producers finalize, and nothing compels them to read before this one does.
Static designation here would re-introduce arrival-triggered starting under another name and would make the
other three reads inferable rather than actual. **The ledger is what makes the four reads actual.**

## the producer is NOT re-invoked here

`OUTPUT_PURPOSE_CLASSIFICATION` was invoked exactly once — by whichever of the three J1-feeding callers
completed the **J1** ledger, which is not decidable in advance. This caller reads its finalized decision.

## why finalize-then-read is load-bearing here rather than bookkeeping

The consumer's use trigger is *"the moment somebody proposes calling the output **the minutes**"* — the
moment a kind name has been proposed — and its step 6 walk is scoped to *the* form, **singular**. It needs
to know **which** of the menus it is walking, or that there is none to walk.

**A decision still in motion would have it walking a form that may not be the selected one, and a decline
that has not finalized is indistinguishable from a selection that has not happened.**

## Procedure (sync: finalize_then_read_before_proceed; join-feeding)

1. **Do not invoke the producer.**
   [OUTPUT_PURPOSE_CLASSIFICATION](../../../OUTPUT_PURPOSE_CLASSIFICATION/SKILL.md) was invoked exactly once
   already, by whichever J1-feeding caller completed the J1 ledger. Confirm instead that its output is
   **FINALIZED**.
2. **READ that finalized decision.** The exact payload — **the decision, and only the decision**:
   - **either** one selected purpose from the six declared (`meeting_minutes` · `executive_report` ·
     `education_material` · `development_draft` · `action_item_brief` · `follow_up_email`) with its
     **confidence** and **evidence list**, and — where its destination is `none` — its **unroutable mark
     with a reason**;
   - **or** which of the four separately named declines fired: `needs_user_choice` · sub-`0.75` · partial
     coverage · external delivery.
3. **Do not enrich the decision.** No menu is attached here, no field set is inferred from the purpose name,
   and the `meeting_minutes → none` row is not rewritten. `meeting_minutes` is routable to a **standard**,
   not to a schema, and that standard arrives by E4.
4. **Fill slot `J2.d`** in the J2 ledger, carrying the decision just read.
5. **Evaluate the whole ledger.** If `J2.a`, `J2.b` or `J2.c` is outstanding, **STOP here** — including in
   the case where all three producers have demonstrably finalized. *Finalized* is not *read*.
6. **Only if this caller completes the ledger**, invoke
   [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../../../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md) **exactly once**,
   UNCHANGED, passing **all four** payloads together.
7. **No return edge.** `TRANSCRIPT_DERIVED_MINUTES_DRAFT -> OUTPUT_PURPOSE_CLASSIFICATION` was examined and
   **refused**: the capture fact it would carry is a boundary fact already delivered by E1, and the
   increment is post-selection. It is not reinstated here, and no cycle is created.

## Guarantee

`finalize_then_read_before_proceed` — the producer finalizes the decision (or the decline that fired); this
caller reads it finalized; the consumer proceeds only afterwards. **This edge carries no menu, and this slot
is one of four.** Discharging this read entitles this caller to fill one slot, not to start the consumer,
and never to narrow the ledger.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> judge_transcript_purpose_invocation.md
- reads -> judge_transcript_purpose_edge.md (payload E7), judge_transcript_purpose_sync.md (guarantee E7), judge_transcript_purpose_async.md (J2), judge_transcript_purpose_mode.md
- edge -> E7 OUTPUT_PURPOSE_CLASSIFICATION -> TRANSCRIPT_DERIVED_MINUTES_DRAFT (sync, Lane 1, adjacent; in the transitive reduction)
- carries -> the decision and ONLY the decision; the three menus arrive directly by E4, E5, E6
- producerSkill -> [OUTPUT_PURPOSE_CLASSIFICATION](../../../OUTPUT_PURPOSE_CLASSIFICATION/SKILL.md)
- consumerSkill -> [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../../../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md)
- producerInvokedHere -> false
- producerInvokedBy -> whichever J1-feeding caller COMPLETED the J1 ledger (not decidable in advance)
- consumerInvokedHere -> only if this caller COMPLETES the J2 ledger; never on its own arrival, and never by static designation
- feedsJoin -> J2, slot J2.d
- barrierOwner -> [async_edge_join_j2_invocation_skill](../async_edge_join_j2_invocation_skill/SKILL.md)
- siblingSlotCallers -> [sync_edge_record_to_draft_invocation_skill](../sync_edge_record_to_draft_invocation_skill/SKILL.md), [sync_edge_eduschema_to_draft_invocation_skill](../sync_edge_eduschema_to_draft_invocation_skill/SKILL.md), [sync_edge_devschema_to_draft_invocation_skill](../sync_edge_devschema_to_draft_invocation_skill/SKILL.md)
- atomicSkillsUnchanged -> true
