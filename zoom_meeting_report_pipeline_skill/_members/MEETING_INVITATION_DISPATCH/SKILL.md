---
name: MEETING_INVITATION_DISPATCH
description: "Establish the named invitee set for one meeting run — the people the run is FOR, each with a reachable address — and get each of them the meeting access before the meeting starts, exactly once, with a per-invitee outcome recorded and the set left readable for the end of the run. Use after a meeting reference exists and the run's durable state is open, and before any collection. Clears a dependency-ordered ladder (record-before-send and window posture FIRST, then mechanism viability, then keys, then the set, then per-invitee sending) because sending is irreversible and the window closes — a retry that cannot tell 'already sent' from 'never sent' reaches a real person twice, and a late invitation is void, not late. Hands the set forward; it does not send the run's output, decide attendance, shape channel messages, or decide who is entitled to receive the report."
---

# MEETING_INVITATION_DISPATCH

Make a meeting run be **FOR someone**: settle the named invitee set and get each of them the meeting
access before the meeting starts. Without this step a run creates a meeting nobody was told about and
produces a report with nowhere to send it.

Sending is **irreversible** and the window **closes**. So this skill does not "resolve addresses and
send" — it **clears preconditions in order and records what held**, aiming at *exactly-once, in-window
reach over a set that outlives the send* rather than at sending.

## When to use it (and when NOT to)

- **Use** after the meeting reference exists and the run's durable state is open, and **before** the
  collection state machine and any source is touched — the invitation must go out well ahead of the
  moment anyone joins.
- **Do not use** to send the run's OUTPUT. That is the terminal delivery step, whose object is an
  artifact past the approval gate. Same verb family, different object, opposite end of the run.
- **Do not use** to decide who attended, or who is entitled to receive the report. This step makes the
  *invited* set knowable; attendance is observed later by a different arm and entitlement is policy's.

## Steps (ordered — posture first, sending late)

1. **Posture first.** Confirm the run's durable record is writable and the meeting exists and has **not
   yet started**. No durable place to key a send → **stop before sending**; a restart would reach a real
   person twice. Window already closed → **stop and say so**; a late invitation is void, not degraded.
2. **Right mechanism.** Choose among the three reaches — Zoom registrant API (per-registrant unique join
   URL, Zoom-sent), `settings.meeting_invitees` (delivery depends on the host account's notification
   settings), or a self-composed send (full control, needs a transport credential) — and **confirm the
   chosen one's precondition holds now, while an alternative is still choosable.** The registrant path
   requires registration to have been enabled **at meeting creation** and cannot be enabled from here.
3. **Window gate proper.** Confirm the access detail about to be sent is the **recoverable** reference —
   as scheduling actually left it, not as it was requested.
4. **Keys before acts.** Mint a **per-invitee idempotent key** into the durable record **before the
   first send**, and read it back. Not alongside; not after.
5. **Settle the set.** Write the invitee set as a **run-level fact** — named people with reachable
   addresses in the durable record, not held as a call argument, because the set is needed again at the
   end of the run.
6. **Class read, not decided.** Read the access/retention class of the addresses from the policy that
   owns it and honor it. Do **not** set it; unknown class is a question for the policy owner, not a
   default to pick.
7. **Per-invitee send under key.** Send each invitee the access, one key at a time. One failure does not
   stop the others. **Re-check the window before the last send** — it is the only condition here that
   can stop holding while the work runs.
8. **Record per-invitee terminal outcome** — sent / failed / bounced / refused, as each resolves. Per
   invitee, never per run: partial success is normal. And record what actually happened: **a mechanism
   reporting success is not a person being reached** (the `meeting_invitees` path can report success
   while delivering nothing).
9. **Leave the set readable.** Hand the settled set forward, addressable by the run, so the terminal
   delivery step can resolve its destinations from it. A step that consumes its own set breaks something
   that surfaces hours later as an absence.
10. **Hand off as the FRONT of the run.** Do not send the output, decide attendance, shape a channel's
    message, or decide entitlement.

## Worked instance

*Requirement: a 4-person design review next Tuesday; the four should get the link now and the report
afterward.*

- **Step 1 (posture):** run's durable record is open and writable; meeting is scheduled for Tuesday
  10:00, checked now (Sunday) → window open. Proceed.
- **Step 2 (mechanism):** registrant path checked first — the meeting was created **without**
  registration enabled, so it is unavailable and cannot be fixed from here. `meeting_invitees` rejected:
  cannot promise delivery. Self-composed send chosen; transport credential confirmed present at call
  time. **This check is the reason there is still a fallback** — discovering it at send time would have
  left none.
- **Step 3 (reference):** join URL + passcode read back as scheduling left them.
- **Step 4 (keys):** four per-invitee keys written to the durable record and read back — **before** any
  message.
- **Step 5 (set):** the four named people + addresses written as a run-level fact.
- **Step 6 (class):** policy states the address set is internal-retention, run-scoped → honored, not
  decided.
- **Step 7 (send):** four sends, one per key; window re-checked before the last → still Sunday, open.
- **Step 8 (outcomes):** three `sent`, one `bounced` (a stale address). The bounce is recorded against
  that invitee alone; the other three stand and the set is not invalidated.
- **Step 9 (set readable):** the set — including the bounced member and its outcome — left addressable
  by the run, so the terminal delivery step has an origin for its destinations.
- **Step 10 (hand off):** no output sent, no attendance judged, no channel message shaped, no
  entitlement decided.

## Boundary

This skill establishes and reaches; it does not define the invitation message template, the transport or
its credential, the idempotency-key format, the per-invitee state record's storage shape, the exact
endpoint request bodies, or the retention/access class values (dated ENTITIES). It does not create or
schedule the meeting, send an approved output artifact, shape per-channel messages, determine
attendance, or decide who is entitled to receive the run's output.

## Derivation

Generated LAST in the concept-to-skill closure for `MEETING_INVITATION_DISPATCH`, by reading each prior
stage's finalized file and deriving the next — no stage from memory, none skipped:

- Identity → `_identity/MEETING_INVITATION_DISPATCH.md`
  (the meaning: the run's named human recipients, settled once and actually reached)
- Goal → `_goal/meeting_invitation_dispatch_goal.md`
  (`definesGoal` — exactly-once, in-window reach over a set that outlives the send)
- Task → `_task/meeting_invitation_dispatch_task.md`
  (`requiresTask` — the I1–I6 precondition ladder, I1 uniquely re-checked)
- Knowledge → `_knowledge/meeting_invitation_dispatch_knowledge.md`
  (`requiresKnowledge` — K1–K5, K5 underneath)
- Method → `_method/meeting_invitation_dispatch_method.md`
  (`appliedThrough` → `developsSkill` — the T1–T10 ordered tests these 10 steps realize)
- Source → `zoom_identity_31_meeting_invitation_dispatch_2026_07_26.md`
  (the concept-minting source note, L6-L9 identity span; L21-L45 collected facts / relevance / boundary)
- Provenance chain (resolvable): Stage 3 `## CandidateSetForStage4`
  ← Stage 2 `## C1`
  ← Stage 1 `## C0 Roster`

This terminal skill carries `## Derivation` back to the identity and **no outgoing chain edge**.
