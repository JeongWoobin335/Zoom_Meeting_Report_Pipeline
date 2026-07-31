---
name: ZOOM_MEETING_BOT_CLIENT
description: "Collect a live Zoom meeting's raw media by joining it as a VISIBLE participant — the presence-based collection arm, distinct from RTMS server-push and post-meeting cloud recording. Use when the requirement genuinely needs in-room, live, per-participant raw audio/video/shared-screen. Clears a dependency-ordered precondition ladder (posture/entitlement/disclosure FIRST, then host build, SDK-JWT auth, admission, raw-data grant, then lifecycle-aware capture) because a correctly-built bot can still be blocked and a frame taken without the grant or disclosure is a liability, not evidence. Records what held and what was missed, and hands off as a SOURCE ARM — it does not model transcripts, generate reports, or settle consent policy."
---

# ZOOM_MEETING_BOT_CLIENT

Collect a live meeting's raw media by **joining it as a visible participant** and reading raw
audio/video/shared-screen from inside — the one collection arm where a participant is actually present
in the room. Presence buys media the sibling arms cannot reach, and charges for it: the bot can be
seen, refused at the door, and denied raw data, and **`declared` never means `will work`.** So this
skill does not "run a bot and read frames" — it **clears preconditions in order and records which
held**, aiming at *known-admissible* capture rather than capture.

## When to use it (and when NOT to)

- **Use** when the requirement genuinely needs **in-room, live, per-participant raw media**.
- **Do not use** when a sibling arm would do: post-meeting `ZOOM_CLOUD_RECORDING` (file retrieval, no
  presence) or `ZOOM_REALTIME_MEDIA_STREAMS` / RTMS (server-push, no visible participant). Presence has
  a cost; do not pay it by default.

## Steps (ordered — posture first, capture last)

1. **Posture first.** Confirm raw-data / local-recording entitlement is plausible for this account
   (not assumed from docs), the host/account recording policy is **known**, and **consent disclosure**
   to participants is arranged. If the posture is unknown, **stop before building** — an error here
   makes every later step confidently produce a liability, and the meeting cannot be re-asked.
2. **Right arm.** Confirm presence-based collection is actually required — not something a sibling arm
   would satisfy at lower cost.
3. **Host / build readiness.** Verify a long-lived host (typically a headless Linux container) runs a
   Meeting SDK client **built for this platform** and will outlive the meeting.
4. **SDK-JWT auth.** Authenticate with a valid signed **Meeting SDK JWT** (SDK Key/Secret). **Do not**
   substitute a Server-to-Server OAuth / REST token — a wrong-class credential fails the join in a way
   that mimics a bug.
5. **Admission.** Join *this* meeting; clear waiting room, join-before-host and passcode; survive the
   host or account **refusing the bot**. Presence and the display name shown to the room begin here.
6. **Raw-data grant.** Obtain the grant via host-granted local recording permission or
   `getRawdataToken`, then **verify media callbacks are actually populated** — do not infer the grant
   from admission. An admitted bot with no grant receives lifecycle events while every modality is
   silent.
7. **Disclosure holds at start.** Confirm the consent/disclosure precondition held **before** the first
   trusted frame — cleared before capture, never reconciled after.
8. **Lifecycle-aware capture.** Read raw media as a continuous, fault-tolerant stream across
   join/mute/active-speaker/share/leave; hold **per-participant streams** distinct; treat **partial
   data and reconnects** as gaps to record, not ends or new meetings.
9. **Record what held and what was missed** — *while capture runs*, since the meeting cannot be
   re-asked. This record is what lets a consumer separate evidence from liability.
10. **Hand off as a SOURCE ARM.** Normalize captured media for meeting content collection; do **not**
    generate reports, model transcripts, or settle consent policy here.

## Worked instance

*Requirement: capture a live 40-minute standup for downstream evidence modeling.*

- **Step 1 (posture):** account shows a local-recording entitlement; host has agreed to grant local
  recording; a disclosure line ("this meeting is being recorded by an assistant bot") is arranged →
  posture known, dated today. Proceed.
- **Step 2 (right arm):** the requirement is *live, per-participant* audio+video → cloud recording
  (post-hoc) and RTMS (no visible participant) are both rejected; presence is required. Proceed.
- **Step 3 (host):** headless Linux container up, Meeting SDK client built for linux, host lease
  exceeds 40 min. Ready.
- **Step 4 (auth):** signed Meeting SDK JWT presented; the tempting reuse of the working S2S REST token
  is refused. Authenticated.
- **Step 5 (admission):** join with passcode; waiting room admits the bot as "Report Bot". Present.
- **Step 6 (grant):** host grants local recording; `getRawdataToken` obtained; audio PCM and video YUV
  callbacks verified **non-empty** — the distinguishing check that separates real capture from an
  admitted-but-ungranted silence.
- **Step 7 (disclosure):** disclosure confirmed in place at capture start.
- **Step 8 (capture):** per-participant audio/video streams read; two reconnects and one 3-second
  active-speaker gap recorded as gaps, not ends.
- **Step 9 (record):** timeline written live — grants, the two reconnects, the gap.
- **Step 10 (hand off):** normalized media + the held/missed record handed to meeting content
  collection; no report generated, no transcript modeled, no consent policy decided here.

## Boundary

This skill collects; it does not define the SDK-JWT signing code, the raw-media payload schema, the
container orchestration, the exact SDK-version API calls, the `getRawdataToken` request shape, or the
consent-capture flow (dated ENTITIES). It does not model transcripts, generate reports, or own consent
policy — it is a SOURCE ARM feeding the same downstream its sibling arms feed.

## Derivation

Generated LAST in the concept-to-skill closure for `ZOOM_MEETING_BOT_CLIENT`, by reading each prior
stage's finalized file and deriving the next — no stage from memory, none skipped:

- Identity → `_identity/ZOOM_MEETING_BOT_CLIENT.md`
  (the meaning: presence-based raw-media collection)
- Goal → `_goal/zoom_meeting_bot_client_goal.md`
  (`definesGoal` — known-admissible capture, not capture)
- Task → `_task/zoom_meeting_bot_client_task.md`
  (`requiresTask` — the G1–G6 precondition ladder)
- Knowledge → `_knowledge/zoom_meeting_bot_client_knowledge.md`
  (`requiresKnowledge` — K1–K5, K5 underneath)
- Method → `_method/zoom_meeting_bot_client_method.md`
  (`appliedThrough` → `developsSkill` — the T1–T10 ordered tests these 10 steps realize)
- Source → `zoom_identity_30_zoom_meeting_bot_client_2026_07_24.md`
  (the concept-minting source note, L6-L9 identity span; L19-L37 collected facts / relevance / boundary)
- Provenance chain (resolvable): Stage 3 `## CandidateSetForStage4`
  ← Stage 2 `## C1`
  ← Stage 1 `## C0 Roster`

This terminal skill carries `## Derivation` back to the identity and **no outgoing chain edge**.
