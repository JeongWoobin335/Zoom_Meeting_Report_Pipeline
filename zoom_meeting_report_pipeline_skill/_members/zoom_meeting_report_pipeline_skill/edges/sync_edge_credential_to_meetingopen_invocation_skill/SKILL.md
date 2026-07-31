---
name: sync_edge_credential_to_meetingopen_invocation_skill
description: "Edge invocation caller for sync edge E1, credential_access_foundation -> meeting_open_and_invite (positions 1 -> 2, spine, span 1). Establishes the governed custody boundary and the action-to-endpoint map, confirms that establishment FINALIZED, and only then invokes meeting_open_and_invite, which draws its own Zoom OAuth credential from the hub at its own call time. The sole invocation point of position 1. Calls both composites UNCHANGED; adds no sync parameter to either; persists no secret."
---

# sync_edge_credential_to_meetingopen_invocation_skill

Caller skill owning the sync calling behavior of edge **E1** — positions **1 → 2**, spine, span 1. It does
not modify either composite; it sequences them and preserves `finalize_then_read_before_proceed`.

**This caller is the composite's entry point and the sole invocation point of position 1.** It invokes
[credential_access_foundation](../../../credential_access_foundation/SKILL.md) and then invokes
[meeting_open_and_invite](../../../meeting_open_and_invite/SKILL.md). Callers E2 and E3 read position 1's
finalized establishment later and **never re-invoke it**.

## the discharge here is NOT a file, and that is the point

`credential_access_foundation` states of itself: ***"THIS COMPOSITE WRITES NO FILE, AND SILENCE IS NOT A
FILE."*** Its custody discipline is **draw at call time, scope-minimal, release, never persist**.

> **What is FINALIZED on E1 is the ESTABLISHED FOUNDATION, never a stored secret.**
> `establish_foundation()` has completed and returned `ok`; the Zoom access relationship is verified against
> what Zoom answered on that call; the scope audit has run; the action-to-endpoint map resolves.
>
> **What is READ is a RE-DRAW.** Position 2's `core/creds.py` draws Zoom OAuth (required) and SMTP
> (optional) **from the hub, at its own call time**, and `core/endpoints.py` resolves **from the endpoint
> map**. No value is carried across the boundary by this caller.

***NO SECRET IS WRITTEN TO DISK TO DISCHARGE THIS GUARANTEE.*** A finalize-then-read guarantee is never a
licence to persist a credential, and this caller creates no store to make E1 resemble the twelve edges whose
discharge is a durable file.

## Procedure (sync: finalize_then_read_before_proceed)

1. **Invoke [credential_access_foundation](../../../credential_access_foundation/SKILL.md) UNCHANGED,
   exactly once.** Its own surface is `python -m core.setup` and `establish_foundation()`. Secrets are
   runtime-injected (`ZOOM_ACCOUNT_ID` / `ZOOM_CLIENT_ID` / `ZOOM_CLIENT_SECRET` required), never embedded.
2. **Confirm the establishment is FINALIZED before position 2 is entered:** `establish_foundation()`
   returned, the preflight is `ok`, the scope audit ran, and the endpoint map resolves. On failure the
   producer's own shape **stops early rather than growing** — report the one line naming what would unblock
   it and do not enter position 2.
3. **Only then invoke [meeting_open_and_invite](../../../meeting_open_and_invite/SKILL.md) UNCHANGED,
   exactly once.** It draws its own credential from the hub at its own call time; nothing is handed to it as
   a value.
4. Hand position 2's finalized durable run record on to
   [sync_edge_meetingopen_to_capture_invocation_skill](../sync_edge_meetingopen_to_capture_invocation_skill/SKILL.md)
   (E4) and
   [sync_edge_meetingopen_to_delivery_invocation_skill](../sync_edge_meetingopen_to_delivery_invocation_skill/SKILL.md)
   (E5). **Do not re-invoke position 2 there.**

## Bounds this caller holds

- **A GREEN LINE HERE IS A CONVENIENCE, NEVER A PERMISSION.** The producer says so in its own words: *"Every
  stage still checks its own prerequisites at run time, and the stage that needs a thing is the one entitled
  to refuse."* **This caller does not swallow position 2's preflight**, and a present credential is not an
  accepted one.
- **This caller answers none of the five operator questions and defaults none of them.** They stay
  per-stage, asked by the stage that needs them.
- **It writes no run-state record of its own.** The composite stores nothing of its own and has no `core/`.
- **It inserts no stop and removes none.** Every refusal of both composites stays live.

## Guarantee

`finalize_then_read_before_proceed`. Payload: the governed custody boundary and the action-to-endpoint map —
Zoom OAuth/REST token and the SMTP transport credential, **drawn at call time**. Producer invoked here;
consumer invoked here (in-degree 1 at position 2 — no barrier).

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [credential_access_foundation](../../../credential_access_foundation/SKILL.md), [meeting_open_and_invite](../../../meeting_open_and_invite/SKILL.md)
- reads -> [credential_access_foundation](../../../credential_access_foundation/SKILL.md)'s finalized establishment; guarantee **E1** in zoom_meeting_report_pipeline_sync.md; payload **E1** in zoom_meeting_report_pipeline_edge.md
- writes -> the single invocation of [meeting_open_and_invite](../../../meeting_open_and_invite/SKILL.md)
- nextSkill -> [sync_edge_meetingopen_to_capture_invocation_skill](../sync_edge_meetingopen_to_capture_invocation_skill/SKILL.md)
- nextInput -> [meeting_open_and_invite](../../../meeting_open_and_invite/SKILL.md)'s finalized durable per-run record
- sourceInvocation -> zoom_meeting_report_pipeline_invocation.md
- edge -> **E1** `credential_access_foundation -> meeting_open_and_invite` (sync, spine, 1 -> 2, span 1)
- producerInvokedHere -> true (sole invocation point of position 1)
- consumerInvokedHere -> true
- feedsJoin -> none
- memberSkillsUnchanged -> true
