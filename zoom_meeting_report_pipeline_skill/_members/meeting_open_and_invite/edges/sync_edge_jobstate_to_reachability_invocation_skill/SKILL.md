---
name: sync_edge_jobstate_to_reachability_invocation_skill
description: "Edge invocation caller for the sync CHORD MEETING_REPORT_JOB_STATE -> RECIPIENT_REACHABILITY_CLAIM (3 -> 6, gap 3). Its guarantee is PERSISTENCE OF A FINALIZED OUTPUT ACROSS AN INTERVAL in which members 4 and 5 ran — member 3's record still open, writable and run-id-addressable at member 6, past TWO intervening writers who write into it but do not hold it — read DIRECTLY from member 3's finalized output, since a writer cannot hand on a record it does not own. It then invokes the consumer — it is the single invoking caller at member 6, and the composite's last caller. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_jobstate_to_reachability_invocation_skill

Caller skill owning the sync calling behavior of the **CHORD** `edge_jobstate_to_reachability` (member 3 →
member 6, **gap 3**). It does not modify the atomic skills — it sequences them and preserves the
finalize-then-read guarantee `finalize_then_read_before_proceed`. It is the **last caller** in the
composite.

## THIS IS NOT "READ WHAT THE PREVIOUS MEMBER JUST PRODUCED"

**Members 4 and 5 ran in between, and BOTH of them WROTE INTO the very record being handed on.** The
producer finalized at position **3**; the consumer reads at position **6**. What this caller guarantees is
**persistence of a finalized output across an interval in which other members ran**: member 3's finalized
record must still be **open**, **writable** and **run-id-addressable** when member 6 composes and writes its
claim into it, three positions later and after two intervening writers have added outcome state. **What
persists is the record and its shape — not a value passed along a line.**

**Position after member 3 is NOT satisfaction. Only the direct read is.** Member 6 being ordered last
guarantees that member 3 *ran*; it does not deliver the record whose grammar the claim's honesty is a
property of. *Ran* is not *was read*.

**Why neither intervening member can carry it.** Members 4 and 5 **write into** the record; neither *holds*
it, and **a writer cannot hand on a record it does not own.** (Those writes are classified **feedback** and
are not edges; no guarantee is invented for them here.) What travels `4→5→6` is attribution and then the
acceptance clause. **The record itself travels on no path but this one.**

## why the record, and not a value, is the payload

The consumer's demands are demands **on a record**:

- its **step 4** writes the subject *"beside the claim itself — not in documentation, a naming convention,
  or a reviewer's memory"*;
- its **step 6** requires the record's own shape to make the upgrade impossible — *"no field for it, no
  default meaning it, no blank that reads as it."*

Its load-bearing consequence is the same claim generalized: *the honesty of a delivery record is a property
of its **grammar**, not of its author's care* — **and a grammar needs a record to be the grammar of.**

**And the timing is why it cannot be deferred.** The claim's shape is fixed *"at the moment the claim is
composed, **not afterwards**. Afterwards there is nothing to fix: the record is true, and the substituted
noun is in the reader."* Member 4's step 9 leaves the set readable for the end of the run — read hours
later, by a different act, as evidence someone got something. **Here or never.**

## consumer-invocation: THIS CALLER INVOKES MEMBER 6, AND IT IS THE ONLY ONE THAT DOES

Member 6 has in-degree 2 — this chord `3→6` and the spine `5→6`. A member must be invoked **exactly once**.

> **Decision: THIS caller invokes `RECIPIENT_REACHABILITY_CLAIM`.
> [sync_edge_acceptance_to_reachability_invocation_skill](../sync_edge_acceptance_to_reachability_invocation_skill/SKILL.md)
> discharges its guarantee and STOPS without invoking.**

**Reason, the same one applied at members 4 and 5.** A chord's guarantee is *persistence across an
interval*, and persistence is only demonstrable by reading **after** the interval — a chord caller that read
member 3's record before members 4 and 5 ran would have performed an adjacent read and tested nothing. So
the chord caller runs **last** at this consumer, and the caller that runs last is the caller that invokes.
Placing the invocation here puts the direct read of member 3's finalized record **immediately before**
member 6 begins — past both writers, with nothing in between — which is exactly the moment the claim is
composed, and the only moment its shape can be fixed.

**This is not a wait-for-all join and imports no barrier.** Member 6's two-producer requirement is a
**precondition** satisfied by **two independent sync handoffs**, not a reconvergence of concurrent
branches: the two producers are mutually comparable (`3 → 4 → 5`, so `3 < 5`), there is exactly one group,
and no two members are ever in flight at once. **The trap, named:** member 5's finalization implies member 3
*ran*, which never discharges this guarantee. Both are discharged separately, and the chord one is never the
redundant one.

## Procedure (sync: finalize_then_read_before_proceed, across an interval)

1. **Do not invoke the producer.** [MEETING_REPORT_JOB_STATE](../../../MEETING_REPORT_JOB_STATE/SKILL.md)
   was invoked exactly once, by
   [sync_edge_orchestration_to_jobstate_invocation_skill](../sync_edge_orchestration_to_jobstate_invocation_skill/SKILL.md).
   Confirm instead that its gate-1 record is **finalized** and that the finalized record is **still open,
   still writable and still run-id-addressable** now that members 4 and 5 have both run and both written
   outcome state into it. **That survival, past two writers, is the guarantee.**
2. **Read member 3's finalized record DIRECTLY** — not member 4's per-invitee outcome set left readable for
   the end of the run, not member 5's commitment state, neither of which owns the record. The exact
   payload:
   - **the durable, run-id-addressable per-invitee outcome record** — the place the honest claim is
     written, and **whose *shape* the claim's honesty is a property of**: a shape in which `delivered` has
     nowhere to be written (no field for it, no default meaning it, no blank that reads as it), and in
     which the claim's grammatical subject can be written **beside the claim itself**.
3. Confirm that
   [sync_edge_acceptance_to_reachability_invocation_skill](../sync_edge_acceptance_to_reachability_invocation_skill/SKILL.md)
   has already discharged guarantee `5→6` — member 5's finalized acceptance has been read, to be **cited
   and not re-derived** — and has stopped without invoking.
4. Only then invoke the consumer
   [RECIPIENT_REACHABILITY_CLAIM](../../../RECIPIENT_REACHABILITY_CLAIM/SKILL.md) **exactly once**,
   unchanged, passing **both** payloads: this record and its shape, and the cited acceptance discharged by
   the spine caller. The consumer composes the honest sentence and writes it into the record **at the
   moment of composition**, on the strength of both.
5. **Two things this caller does not supply, and neither is a gap.** Member 6's coverage-qualified
   return-path input — the report, or its silence over a stated interval — is produced by **no member** and
   enters as an **interface input of the composite**; `DELIVERY_FAILURE_RETURN_PATH` is not a member and no
   edge is manufactured to or from it. And the rejected chord `4→6` is **not** re-derived here as missing:
   what member 6 would want from member 4 provably travels through member 5, whose step 3 *mandates*
   per-recipient granularity.
6. **Member 6's write into the record is not a return edge** — classified **feedback**, no guarantee. Its
   step 8, which hands entitlement, retry and destination selection back to member 4 by name, is a
   **declination, not a payload**, and this caller manufactures no edge for it.

## Guarantee

`finalize_then_read_before_proceed` — **across an interval, gap 3, past two intervening writers.** Payload:
the durable, run-id-addressable per-invitee outcome record — the place the honest claim is written and whose
*shape* the claim's honesty is a property of — **still open, writable and run-id-addressable** when member 6
composes its claim, read **directly** from member 3's finalized output because members 4 and 5 write into
that record but do not hold it. **Position after member 3 is not satisfaction; only the direct read is.**
This caller invokes member 6; the paired spine caller does not. It is the composite's last caller.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> meeting_open_and_invite_invocation.md
- edge -> edge_jobstate_to_reachability (3 -> 6, CHORD, gap 3, persistence across an interval)
- producerSkill -> [MEETING_REPORT_JOB_STATE](../../../MEETING_REPORT_JOB_STATE/SKILL.md)
- consumerSkill -> [RECIPIENT_REACHABILITY_CLAIM](../../../RECIPIENT_REACHABILITY_CLAIM/SKILL.md)
- producerInvokedHere -> false (member 3 is invoked once, by the orchestration -> jobstate caller)
- consumerInvokedHere -> true (this is the single invoking caller at member 6)
- pairedCallerAtThisConsumer -> [sync_edge_acceptance_to_reachability_invocation_skill](../sync_edge_acceptance_to_reachability_invocation_skill/SKILL.md)
- producerInvokedBy -> [sync_edge_orchestration_to_jobstate_invocation_skill](../sync_edge_orchestration_to_jobstate_invocation_skill/SKILL.md)
- atomicSkillsUnchanged -> true
