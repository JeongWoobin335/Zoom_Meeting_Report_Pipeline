---
name: sync_edge_credential_to_delivery_invocation_skill
description: "Edge invocation caller for sync edge E3, credential_access_foundation -> approve_and_deliver_report (positions 1 -> 8, forward shortcut, span 7 — the longest in the graph). Carries the outbound send credentials: SMTP BLOCKING, Telegram/Discord OPTIONAL. Discharged by RE-DRAW at SEND TIME, per destination, after the approval — never by a value held across seven positions. A missing optional channel credential is a NAMED GAP and blocks nothing. Discharges and STOPS. Calls both composites UNCHANGED and persists no secret."
---

# sync_edge_credential_to_delivery_invocation_skill

Caller skill owning the sync calling behavior of edge **E3** — positions **1 → 8**, forward shortcut, **span
7, the longest in the graph**. It does not modify either composite; it sequences them and preserves
`finalize_then_read_before_proceed`.

## THE PROCEED-POINT HERE IS THE OPPOSITE END — SEND TIME, AFTER THE APPROVAL

Every other payload converging on position 8 must be readable **at or before the decision**. **Not this
one.** The consumer states it from its own side: the credential reaches
`MEETING_OUTPUT_DELIVERY_DISPATCH` and `OUTBOUND_CHANNEL_ADAPTER` *"**independently, at their own send/call
time**, from the hub 통합 스킬 1 governs — runtime-injected, never embedded, **held nowhere**."*

> **This guarantee is discharged by RE-DRAW at send time, per destination — never by a value carried across
> seven positions.** *Nothing to draw is nothing to hold.*

**Span 7 is not spanned by a file, and that is the point.** Twelve of the fifteen edges are discharged by a
durable artifact re-opened later. **E1, E2 and E3 are the three that are not**, because their producer
*"writes no file, and silence is not a file"* and its discipline is *draw at call time, scope-minimal,
release, never persist*.

***NO SECRET IS WRITTEN TO DISK TO DISCHARGE THIS GUARANTEE, AND NO STORE IS CREATED TO MAKE E3 LOOK LIKE
THE OTHER TWELVE.***

**The recorded consequence, stated plainly rather than repaired (finding S1):** on a run **resumed days
later in a fresh process**, the send credentials must be present in **that** process's injection for
position 8 to draw them. **The run record cannot and must not carry them.** The operator-facing effect is
already covered by the producer's own reporting rule: a missing, expired or revoked credential is reported
as **one line naming what would unblock it**.

## SMTP BLOCKS. TELEGRAM AND DISCORD ARE NAMED GAPS.

| group | status | on absence |
|---|---|---|
| `SMTP_HOST` / `SMTP_USER` / `SMTP_PASSWORD` / `SMTP_FROM` | **BLOCKING** | without it there is **no destination this run can reach** — say so and stop |
| `TELEGRAM_BOT_TOKEN` · `DISCORD_BOT_TOKEN` | **OPTIONAL** | written as a **NAMED GAP**; ***it blocks nothing*** |

**This caller may not flatten the distinction in either direction** — it may not treat an absent optional
token as a block, and it may not treat absent SMTP as a gap. **A destination never attempted for want of a
credential is a continuity rupture, not a delivery state**, and only position 8's audit trail has vocabulary
for it. **This caller names the gap and hands it on; it invents nothing.**

## this caller DISCHARGES AND STOPS

Position 8's five producers are **totally ordered**, so its in-degree-6 fan-in is **join-SHAPED, not
join-BEHAVED** — **no barrier, no ledger, no slot**, wait-for-all discharged **by the order**, invoker
designated **statically**.
**[sync_edge_compose_draft_to_delivery_invocation_skill](../sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md)
(E13) invokes.** **This caller could not be the invoker even if span suggested it**: its read lands at
**send time**, after the approval, inside a span another caller opened. **That is nesting, not a second
entry.**

## Procedure (sync: finalize_then_read_before_proceed)

1. **Do not invoke the producer.** `credential_access_foundation` was invoked exactly once by the E1 caller.
   Confirm instead that its establishment is **FINALIZED and still in force in THIS process** at position
   8's time.
2. **Report the credential groups by PRESENCE ONLY, before delivery** — present or absent, never a value.
   **SMTP absent BLOCKS; Telegram/Discord absent are NAMED GAPS.** **No credential VALUE is read for
   reporting or printed.**
3. **Discharge and STOP.** Hand the draw point — not a value — to the E13 caller.
   **Do not invoke position 8 here.**
4. **At SEND TIME, inside position 8's own invocation and only after an explicit approval:** each
   destination adapter **draws independently, at its own send time, scope-minimal, and releases.** Nothing
   is retained, logged or echoed.

## Bounds this caller holds

- **A green line here is a convenience, never a permission.** Position 8's own **preflight-stop — which
  refuses dispatch entry when no approval record is READABLE — stays live**, and this caller does not
  swallow it.
- **Delivery stays held CLOSED by default.** A resolvable credential is not an approval. ***NOTHING IS SENT
  WITHOUT AN EXPLICIT APPROVAL FROM A NAMED REVIEWER.***
- **It creates no credential store, no cache and no run-state record.**
- **It does not re-elicit the recipient set** and does not decide any destination.

## Guarantee

`finalize_then_read_before_proceed`, **discharged by RE-DRAW at send time, per destination, and released.**
Payload: the outbound send credentials — SMTP (blocking), Telegram/Discord (optional). **Producer not
invoked here; consumer not invoked here.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [credential_access_foundation](../../../credential_access_foundation/SKILL.md), [approve_and_deliver_report](../../../approve_and_deliver_report/SKILL.md)
- reads -> [credential_access_foundation](../../../credential_access_foundation/SKILL.md)'s finalized establishment, re-drawn at send time; guarantee **E3** and finding **S1** in zoom_meeting_report_pipeline_sync.md; payload **E3** in zoom_meeting_report_pipeline_edge.md
- writes -> the send-time draw point and the named-gap report, handed to [sync_edge_compose_draft_to_delivery_invocation_skill](../sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md)
- nextSkill -> none — **this is the last caller to discharge, and position 8 is the TERMINUS**
- nextInput -> none
- sourceInvocation -> zoom_meeting_report_pipeline_invocation.md
- edge -> **E3** `credential_access_foundation -> approve_and_deliver_report` (sync, shortcut, 1 -> 8, span 7)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_credential_to_meetingopen_invocation_skill](../sync_edge_credential_to_meetingopen_invocation_skill/SKILL.md)
- consumerInvokedHere -> false (discharge-and-stop)
- consumerInvokedBy -> [sync_edge_compose_draft_to_delivery_invocation_skill](../sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md)
- siblingCredentialEdges -> [sync_edge_credential_to_meetingopen_invocation_skill](../sync_edge_credential_to_meetingopen_invocation_skill/SKILL.md) (E1) · [sync_edge_credential_to_capture_invocation_skill](../sync_edge_credential_to_capture_invocation_skill/SKILL.md) (E2) — **three distinct credential classes, never flattened into one handoff**
- feedsJoin -> none (join-SHAPED, not join-BEHAVED; no barrier, no ledger)
- memberSkillsUnchanged -> true
