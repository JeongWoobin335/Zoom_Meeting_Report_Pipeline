---
name: sync_edge_meetingopen_to_delivery_invocation_skill
description: "Edge invocation caller for sync edge E5, meeting_open_and_invite -> approve_and_deliver_report (positions 2 -> 8, forward shortcut, span 6). Carries the address-keyed invitees map — THE RECIPIENT SET — read from the durable per-meeting run record on disk. THE READ IS THE WHOLE POINT: IT IS NOT RE-ELICITED. Six positions of span change nothing, because the record is durable and the read is a read. Discharges and STOPS. Calls both composites UNCHANGED."
---

# sync_edge_meetingopen_to_delivery_invocation_skill

Caller skill owning the sync calling behavior of edge **E5** — positions **2 → 8**, forward shortcut, span
6. It does not modify either composite; it sequences them and preserves
`finalize_then_read_before_proceed`.

## THE READ IS THE WHOLE POINT — `IT IS NOT RE-ELICITED`

This is one of the two facts the composite exists to stop throwing away, and it is the edge the hard
regression criterion is about: ***"the recipient set is never re-elicited at delivery time; it was settled
when the meeting opened."***

The consumer says so four separate times in its own file: *"**The recipient set** — 통합 스킬 2a's
address-keyed `invitees` map, **already on disk** at `<skill>/_runs/run_<meeting>_<stamp>.json`. **It is not
re-elicited.**"* · its `core/` holds *"**reading the recipient set** from 통합 스킬 2a's durable per-meeting
run record"* · `MEETING_RUN_DIR` is *"where 통합 스킬 2a's run records live"* · `--list-runs` reports *"which
runs 통합 스킬 2a settled — the recipient set is **READ** from these, never re-elicited."*

> **SIX POSITIONS OF SPAN CHANGE NOTHING.** The requirement is **PERSISTENCE, not concurrency**: the record
> is durable and the read is a read. **The long span is a read of a durable artifact, never a value held in
> a variable across the run.**

**What the record actually holds at that key:** `invitees` is address-keyed, each entry carrying `key`,
`status`, `at`, `detail`, `acceptance` and `claim`. **The addresses are the recipient set.** The per-invitee
outcome vocabulary is `accepted` / `refused` / `no_acknowledgement` / `failed` / `bounced` — ***not one of
which means arrival***; there is no `delivered` field to read and none to set.

## THIS CALLER ASKS NOBODY FOR AN ADDRESS

**Not the operator, not the reviewer, not a prompt, not a default, not a fallback.** If the run record
cannot be read, that is a **stop to report** — *"an unreadable store is said to be unreadable rather than
treated as an empty one"* — **never a licence to ask again.** Re-eliciting would be the exact regression
this edge exists to prevent.

## this caller DISCHARGES AND STOPS

Position 8's five producers are **totally ordered**, so its in-degree-6 fan-in is **join-SHAPED, not
join-BEHAVED** — **no barrier, no ledger, no slot**, wait-for-all discharged **by the order**, invoker
designated **statically**.
**[sync_edge_compose_draft_to_delivery_invocation_skill](../sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md)
(E13) invokes.** This caller discharges before that invocation; **its payload's USE POINT is later — when
destinations are resolved at `--deliver`, inside the still-open span.** **A read landing inside a span
another caller opened is nesting, not a second entry.**

## Procedure (sync: finalize_then_read_before_proceed)

1. **Do not invoke the producer.** `meeting_open_and_invite` was invoked exactly once by the E1 caller, and
   its record was already read by the E4 caller **for a different payload** (the resume handle across the
   break). **E4 and E5 are two guarantees over one record; neither absorbs the other.**
2. **Confirm the record is still FINALIZED and READABLE at position 8's time**, at
   `<MEETING_RUN_DIR>/run_<meeting>_<stamp>.json`. `python -m core.run --list-runs` reports which runs
   position 2 settled.
3. **READ the address-keyed `invitees` map. That is the recipient set. Do not extend it, do not narrow it,
   and do not re-derive it.**
4. **Discharge and STOP.** Hand the record's readable location to the E13 caller, for destination resolution
   inside position 8's own invocation. **Do not invoke position 8 here.**

## Bounds this caller holds

- **The delivery-claim ceiling is INHERITED and may not be raised.** `delivered` in the strong sense is
  **unrepresentable**; an acceptance is the receiving server's **OPEN two-branch obligation**; **a claim's
  subject is an ADDRESS, never a person**; and HTTP 200 is not evidence of arrival.
- **It sends nothing and opens no transport.** Delivery stays **held CLOSED by default** and opens only on
  an explicit approval from a NAMED reviewer.
- **It resolves no credential.** The send credentials travel on E3 and are drawn at send time.
- **It writes no run-state record of its own.** The composite stores nothing of its own.

## Guarantee

`finalize_then_read_before_proceed`, discharged by **PERSISTENCE across six positions**, ***and the read is
ALL IT IS: never re-elicited.*** Payload: the address-keyed `invitees` map — the recipient set. **Producer
not invoked here; consumer not invoked here.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [meeting_open_and_invite](../../../meeting_open_and_invite/SKILL.md), [approve_and_deliver_report](../../../approve_and_deliver_report/SKILL.md)
- reads -> [meeting_open_and_invite](../../../meeting_open_and_invite/SKILL.md)'s finalized durable per-run record at key `invitees`; guarantee **E5** in zoom_meeting_report_pipeline_sync.md; payload **E5** and finding **F1(a)** / **G1** in zoom_meeting_report_pipeline_edge.md
- writes -> the run record's readable location, handed to [sync_edge_compose_draft_to_delivery_invocation_skill](../sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md) for destination resolution
- nextSkill -> [sync_edge_credential_to_delivery_invocation_skill](../sync_edge_credential_to_delivery_invocation_skill/SKILL.md)
- nextInput -> the send-credential draw point at position 8's `--deliver`
- sourceInvocation -> zoom_meeting_report_pipeline_invocation.md
- edge -> **E5** `meeting_open_and_invite -> approve_and_deliver_report` (sync, shortcut, 2 -> 8, span 6)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_credential_to_meetingopen_invocation_skill](../sync_edge_credential_to_meetingopen_invocation_skill/SKILL.md)
- consumerInvokedHere -> false (discharge-and-stop)
- consumerInvokedBy -> [sync_edge_compose_draft_to_delivery_invocation_skill](../sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md)
- siblingGuaranteeOverSameRecord -> [sync_edge_meetingopen_to_capture_invocation_skill](../sync_edge_meetingopen_to_capture_invocation_skill/SKILL.md) (E4 — **not merged**)
- settledNonEdge -> `meeting_open_and_invite -> compose_report_content` is **REFUSED and settled**. The invitee list has exactly ONE consumer: this one, as the recipient set. **No caller exists for the refused pair and none may be created.**
- feedsJoin -> none (join-SHAPED, not join-BEHAVED; no barrier, no ledger)
- memberSkillsUnchanged -> true
