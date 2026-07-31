---
name: sync_edge_credential_to_capture_invocation_skill
description: "Edge invocation caller for sync edge E2, credential_access_foundation -> bot_join_and_capture (positions 1 -> 3, forward shortcut, span 2). Carries the Meeting SDK key/secret and the minted join signature — a DIFFERENT credential class, explicitly not the S2S REST token — re-drawn at join time and held nowhere, then invokes bot_join_and_capture by resume against the run E4 resolved. The designated invoker of position 3. Calls both composites UNCHANGED and persists no secret."
---

# sync_edge_credential_to_capture_invocation_skill

Caller skill owning the sync calling behavior of edge **E2** — positions **1 → 3**, forward shortcut, span
2. It does not modify either composite; it sequences them and preserves
`finalize_then_read_before_proceed`.

## THE CREDENTIAL CLASS TRAVELS WITH THE PAYLOAD — this is not a copy of E1

`bot_join_and_capture` states it from its own side: the foundation supplies the **Meeting SDK key/secret
and the signature at call time** — ***"not the S2S REST token, which fails the join in a way that mimics a
bug."*** Its runtime preflight **STOPS** on a missing `ZOOM_MEETING_SDK_KEY` / `ZOOM_MEETING_SDK_SECRET`
rather than proceeding.

***E1 and E2 are two credential handoffs and may not be flattened into one.*** Handing the REST token here
produces a failure that reads as a defect in the join rather than as a wrong-class credential.

## why this caller reads LAST at position 3, and therefore invokes

Position 3 has **in-degree 2** (E2 · E4) and must be invoked exactly once. The two producers are **mutually
comparable** (`1 → 2` via E1), so the invoker is designated **statically** — the `meeting_open_and_invite`
precedent, **not** an undetermined-arrival ledger. There is no barrier: the fan-in is **join-SHAPED, not
join-BEHAVED**.

**This caller is the designated invoker**, and the reason is about the payload rather than about E4's
importance. This is a **span-2 shortcut across the pipeline's one genuine break**, and the payload is a
credential the producer forbids persisting — *"draw at call time, scope-minimal, release, never persist."*
**A caller that read it early and carried it across the break would have held a secret through the wait**,
which is exactly what the custody discipline exists to prevent, and would have tested nothing about
persistence. So the read must happen **after the interval, immediately before the join**. **The caller that
runs last is the caller that invokes.**

**Position after the producer is not satisfaction, and *ran* is not *was read*.** Position 2 having
finalized tells you position 1 ran; it does not put an SDK credential in this process. **On a run resumed
days later in a fresh process the injection must be present again** — the run record cannot and must not
carry it.

## Procedure (sync: finalize_then_read_before_proceed)

1. **Do not invoke the producer.** `credential_access_foundation` was invoked exactly once by
   [sync_edge_credential_to_meetingopen_invocation_skill](../sync_edge_credential_to_meetingopen_invocation_skill/SKILL.md)
   (E1). Confirm instead that its establishment is **FINALIZED and still in force in THIS process**.
2. **RE-DRAW at call time**, from the hub, the **Meeting SDK class** values only —
   `ZOOM_MEETING_SDK_KEY` / `ZOOM_MEETING_SDK_SECRET` — and the minted join signature. **Never the S2S REST
   token.** Hold nothing; do not write, log or echo any value.
3. **Take the resolved run id** from
   [sync_edge_meetingopen_to_capture_invocation_skill](../sync_edge_meetingopen_to_capture_invocation_skill/SKILL.md)
   (E4), which has already discharged.
4. **ASK the operator the bot's display name. Do not default it.** It is the entire consent basis toward the
   other participants. `$BOT_DISPLAY_NAME` is not an answer, and `report_bot` is a fallback only if the
   operator explicitly declines to choose.
5. **Only then invoke [bot_join_and_capture](../../../bot_join_and_capture/SKILL.md) UNCHANGED, exactly
   once, ENTERED BY RESUME:** `python -m core.preflight --resume <run id> --name "<the operator's answer>"`,
   then its background session runner. **Its own preflight STOP stays live — this caller does not swallow
   it**, and a green line from position 1 is a convenience, never a permission.
6. **The capture runs in the BACKGROUND and notifies on completion.** Launch it once as a background task
   and **wait for its completion notification — do not poll it, and do not hold the call open.** The wait
   is inside position 3's own procedure; this caller does not convert it into a held call.

## Bounds this caller holds

- **It persists no secret to discharge a sync guarantee**, on this edge or any other, and creates no store.
- **It does not branch on immediate-meeting versus meeting-days-away.** It draws, it asks, it resumes.
- **It converts the background-and-notify wait into nothing.** Holding it synchronously would kill the
  session on a long meeting.
- **It writes no run-state record.** Position 3 writes nothing at run grain and neither does this caller.

## Guarantee

`finalize_then_read_before_proceed`, **discharged by RE-DRAW at the consumer's own call time, never by a
value carried across two positions.** Payload: the Meeting SDK key/secret and the minted join signature —
a distinct credential class. **Producer not invoked here; consumer invoked here, exactly once.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [credential_access_foundation](../../../credential_access_foundation/SKILL.md), [bot_join_and_capture](../../../bot_join_and_capture/SKILL.md)
- reads -> [credential_access_foundation](../../../credential_access_foundation/SKILL.md)'s finalized establishment, re-drawn at join time; guarantee **E2** in zoom_meeting_report_pipeline_sync.md; payload **E2** in zoom_meeting_report_pipeline_edge.md
- writes -> the single invocation of [bot_join_and_capture](../../../bot_join_and_capture/SKILL.md), by resume
- nextSkill -> [sync_edge_capture_to_transcript_invocation_skill](../sync_edge_capture_to_transcript_invocation_skill/SKILL.md)
- nextInput -> [bot_join_and_capture](../../../bot_join_and_capture/SKILL.md)'s finalized `meeting_audio.wav` + `result.json`
- sourceInvocation -> zoom_meeting_report_pipeline_invocation.md
- edge -> **E2** `credential_access_foundation -> bot_join_and_capture` (sync, shortcut, 1 -> 3, span 2)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_credential_to_meetingopen_invocation_skill](../sync_edge_credential_to_meetingopen_invocation_skill/SKILL.md)
- consumerInvokedHere -> true (statically designated invoker at position 3)
- coProducerCaller -> [sync_edge_meetingopen_to_capture_invocation_skill](../sync_edge_meetingopen_to_capture_invocation_skill/SKILL.md) (E4, discharge-and-stop)
- feedsJoin -> none (join-SHAPED, not join-BEHAVED; no barrier, no ledger)
- memberSkillsUnchanged -> true
