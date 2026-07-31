---
name: sync_edge_jobstate_to_acceptance_invocation_skill
description: "Edge invocation caller for the sync CHORD MEETING_REPORT_JOB_STATE -> MAIL_ACCEPTANCE_COMMITMENT (3 -> 5, gap 2, stop-gated). Its guarantee is PERSISTENCE OF A FINALIZED OUTPUT ACROSS AN INTERVAL in which member 4 ran — member 3's record still open, writable and run-id-addressable at member 5, with a vocabulary that can say open distinctly from fine — read DIRECTLY from member 3's finalized output, never from whatever member 4 last wrote into it, because member 4 is the constraint's principal violator and cannot be its carrier. It then invokes the consumer — it is the single invoking caller at member 5. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_jobstate_to_acceptance_invocation_skill

Caller skill owning the sync calling behavior of the **CHORD** `edge_jobstate_to_acceptance` (member 3 →
member 5, **gap 2**, **stop-gated**). It does not modify the atomic skills — it sequences them and
preserves the finalize-then-read guarantee `finalize_then_read_before_proceed`.

## THIS IS NOT "READ WHAT THE PREVIOUS MEMBER JUST PRODUCED"

**Member 4 ran in between.** The producer finalized at position **3**; the consumer reads at position **5**.
What this caller guarantees is **persistence of a finalized output across an interval in which another
member ran**: the record member 3 finalized must still be **open**, still **writable** and still
**run-id-addressable** when member 5 writes its outcome state into it, one full member later — and the
capacity read must be **member 3's**, not whatever member 4 last wrote into the record.

**Position after member 3 is NOT satisfaction. Only the direct read is.** Member 5 being ordered fifth
guarantees that member 3 *ran*; it does not deliver the record capacity member 5's step 1 halts on. *Ran*
is not *was read*. This caller performs the read explicitly against member 3's own finalized output and
never substitutes sequence position for it.

**Why the intervening member cannot discharge it, and this is the cleanest case in the composite.** Member
4's terminal vocabulary is `sent / failed / bounced / refused` — settled terminals with **no place for
`open`**, which is exactly the row the consumer's step 1 rejects. The finding is on the record:
*"the dispatcher does not honour this constraint. **It is the constraint's principal violator**, and the
violation is invisible because it is a tense error."* **A member that is the payload's principal violator
cannot be its carrier.** A relay through member 4 would deliver the very defect the stop exists to catch.

## the STOP this edge is gated on

The consumer's ordered **step 1** is a halt, not a preference:

> *"confirm the record can say **open** distinctly from **fine**. If it cannot, **stop and fix the record's
> vocabulary first** — a store with no way to hold *open* does not fail loudly, it stores *done*, and that
> row reads like a success forever."*

That is why the read must be of member 3's finalized capacity: a record whose vocabulary was assessed from
member 4's terminals would pass a check it should fail, silently.

## consumer-invocation: THIS CALLER INVOKES MEMBER 5, AND IT IS THE ONLY ONE THAT DOES

Member 5 has in-degree 2 — this chord `3→5` and the spine `4→5`. A member must be invoked **exactly once**.

> **Decision: THIS caller invokes `MAIL_ACCEPTANCE_COMMITMENT`.
> [sync_edge_invitation_to_acceptance_invocation_skill](../sync_edge_invitation_to_acceptance_invocation_skill/SKILL.md)
> discharges its guarantee and STOPS without invoking.**

**Reason, applied uniformly at all three shaped nodes.** A chord's guarantee is *persistence across an
interval*, and persistence is only demonstrable by reading **after** the interval — a chord caller that read
member 3's record before member 4 ran would have performed an adjacent read and tested nothing. So the
chord caller runs **last** at this consumer, and the caller that runs last is the caller that invokes.
Placing the invocation here puts the direct read of member 3's finalized capacity **immediately before**
member 5 begins, past member 4's writes, with nothing in between. The spine caller runs first, immediately
after member 4's hand-off — which is where its own payload has to be read anyway — and stops.

**This is not a wait-for-all join and imports no barrier.** Member 5's two-producer requirement is a
**precondition** satisfied by **two independent sync handoffs**, not a reconvergence of concurrent
branches: the two producers are mutually comparable (`3 → 4`, so `3 < 4`), there is exactly one group, and
no two members are ever in flight at once. **The trap, named:** member 4's finalization implies member 3
*ran*, which never discharges this guarantee. Both are discharged separately, and the chord one is never the
redundant one.

## Procedure (sync: finalize_then_read_before_proceed, across an interval)

1. **Do not invoke the producer.** [MEETING_REPORT_JOB_STATE](../../../MEETING_REPORT_JOB_STATE/SKILL.md)
   was invoked exactly once, by
   [sync_edge_orchestration_to_jobstate_invocation_skill](../sync_edge_orchestration_to_jobstate_invocation_skill/SKILL.md).
   Confirm instead that its gate-1 record is **finalized** and that the finalized record is **still open,
   still writable and still run-id-addressable** now that member 4 has run and written into it. **That
   survival is the guarantee.**
2. **Read member 3's finalized record capacity DIRECTLY** — not member 4's terminal set, not a status
   summarised by the dispatcher. The exact payload:
   - **a durable record whose vocabulary can hold `open` distinctly from `fine`, per recipient, keyed to
     this run** — still open and writable when the acceptance is written. What travels is a **provisioned
     place with a required grammar**, not a value: an `unresolved` state distinct from any success value,
     so that a reply can be stored as an **undertaking**.
3. **If the record cannot say `open` distinctly from `fine`, STOP.** Do not invoke member 5 and do not let
   it proceed to store the reply. The record's vocabulary is fixed first; a store with no way to hold
   *open* stores *done*, and that row reads like a success forever.
4. Confirm that
   [sync_edge_invitation_to_acceptance_invocation_skill](../sync_edge_invitation_to_acceptance_invocation_skill/SKILL.md)
   has already discharged guarantee `4→5` — member 4's finalized attribution has been read — and has
   stopped without invoking.
5. Only then invoke the consumer
   [MAIL_ACCEPTANCE_COMMITMENT](../../../MAIL_ACCEPTANCE_COMMITMENT/SKILL.md) **exactly once**, unchanged,
   passing **both** payloads: this record capacity, and the attribution discharged by the spine caller. The
   consumer proceeds through its step 1 stop and its step 2 binding only on the strength of both.
6. **Member 5's write into the record is not a return edge.** It is classified **feedback** — the writers
   need the record; the record does not need the writers — and gets no guarantee here. Nor does the known
   `ACC`/`INV` tense divergence get repaired: member 4 is invoked UNCHANGED and member 5 repairs nothing;
   it is carried as an open feedback item.

## Guarantee

`finalize_then_read_before_proceed` — **across an interval, gap 2, stop-gated.** Payload: a durable record
whose vocabulary can hold `open` distinctly from `fine`, per recipient, keyed to this run — **still open,
writable and run-id-addressable** when member 5 writes into it, read **directly** from member 3's finalized
output after member 4 has run, because member 4 is *the constraint's principal violator* and cannot be its
carrier. **Position after member 3 is not satisfaction; only the direct read is.** This caller invokes
member 5; the paired spine caller does not.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> meeting_open_and_invite_invocation.md
- edge -> edge_jobstate_to_acceptance (3 -> 5, CHORD, gap 2, persistence across an interval, stop-gated)
- producerSkill -> [MEETING_REPORT_JOB_STATE](../../../MEETING_REPORT_JOB_STATE/SKILL.md)
- consumerSkill -> [MAIL_ACCEPTANCE_COMMITMENT](../../../MAIL_ACCEPTANCE_COMMITMENT/SKILL.md)
- producerInvokedHere -> false (member 3 is invoked once, by the orchestration -> jobstate caller)
- consumerInvokedHere -> true (this is the single invoking caller at member 5)
- pairedCallerAtThisConsumer -> [sync_edge_invitation_to_acceptance_invocation_skill](../sync_edge_invitation_to_acceptance_invocation_skill/SKILL.md)
- producerInvokedBy -> [sync_edge_orchestration_to_jobstate_invocation_skill](../sync_edge_orchestration_to_jobstate_invocation_skill/SKILL.md)
- atomicSkillsUnchanged -> true
