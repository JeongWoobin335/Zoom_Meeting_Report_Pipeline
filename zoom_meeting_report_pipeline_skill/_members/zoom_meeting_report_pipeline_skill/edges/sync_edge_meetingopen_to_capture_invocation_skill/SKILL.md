---
name: sync_edge_meetingopen_to_capture_invocation_skill
description: "Edge invocation caller for sync edge E4, meeting_open_and_invite -> bot_join_and_capture (positions 2 -> 3, spine, span 1). THE PIPELINE'S ONE GENUINE BREAK SITS ON THIS EDGE — the wait until meeting time. It is discharged BY A DURABLE FILE and never by holding a session: position 2 finalizes the run record before its first external act and ends; this caller confirms that record is closed and readable and resolves the run id, then discharges and STOPS. The E2 caller draws the Meeting SDK credential at call time and performs the entry by resume. Calls both composites UNCHANGED."
---

# sync_edge_meetingopen_to_capture_invocation_skill

Caller skill owning the sync calling behavior of edge **E4** — positions **2 → 3**, spine, span 1. It does
not modify either composite; it sequences them and preserves `finalize_then_read_before_proceed`.

## THE ONE GENUINE BREAK IS ON THIS EDGE — and it is spanned by a FILE, not by a session

The only genuine break in this pipeline is **the wait until meeting time**, and it falls on this boundary.

> **`sync` here means FINALIZE-THEN-READ. It does NOT mean "hold a session open until the meeting starts."**
> Reading it that way would **kill the session on a long meeting** and is refused here explicitly.

1. **FINALIZE.** `meeting_open_and_invite` writes the opened run — the minted run id, the **durable
   resumable per-run record** at `<MEETING_RUN_DIR>/run_<meeting>_<stamp>.json`, and the meeting reference
   (join URL / passcode / `start_time` **as scheduling actually left them**) — **BEFORE the run's first
   external act**, by its own discipline, and that write completes and is read back. **Position 2 then
   ends. Nothing is held.**
2. **THE BREAK.** Whatever time passes, passes. **The process may exit. The session may end. The machine
   may reboot.** The guarantee survives because what carries it is a file.
3. **READ.** Position 3 is **ENTERED BY RESUME** against that already-open run — *"by a process sharing no
   continuity with the one that opened it."*

**NOTHING BRANCHES ON WHICH CASE IT WAS.** Immediate meeting: this caller's read follows the write by
seconds. Meeting days away: positions 1–2 completed in an earlier invocation and this caller resolves the
same record from disk. ***The finalize is the same write, the read is the same read, and the guarantee is
one guarantee.*** **A second invocation is not a design step, and no branch on it exists in this file.**

## this caller DISCHARGES AND STOPS — it does not invoke position 3

Position 3 has **in-degree 2** (E2 · E4) and must be invoked **exactly once**. The two producers are
**mutually comparable** (`1 → 2` via E1), so arrival order is known and the invoker is designated
statically — the `meeting_open_and_invite` precedent, **not** an undetermined-arrival ledger. There is no
barrier here: the fan-in is **join-SHAPED, not join-BEHAVED**, because `independentGroups` is NONE and no
fan-in draws from two different groups.

**[sync_edge_credential_to_capture_invocation_skill](../sync_edge_credential_to_capture_invocation_skill/SKILL.md)
(E2) invokes position 3.** Its payload — the Meeting SDK key/secret — is **drawn at call time and held
nowhere**, so its read must be the act immediately before the join; carrying it across this break would be
the one thing the credential discipline forbids. **This caller therefore discharges its own guarantee and
stops**, handing the resolved run id forward. **Discharge-and-stop weakens nothing**: the content of this
guarantee is that position 2's record is finalized and read before position 3 begins, and that is fully
accomplished. Nothing runs between the two callers.

## Procedure (sync: finalize_then_read_before_proceed)

1. **Do not invoke the producer.** `meeting_open_and_invite` was invoked exactly once by
   [sync_edge_credential_to_meetingopen_invocation_skill](../sync_edge_credential_to_meetingopen_invocation_skill/SKILL.md)
   (E1).
2. **Confirm the record is FINALIZED and READABLE.** Open
   `<MEETING_RUN_DIR>/run_<meeting>_<stamp>.json`. It must be a closed, read-back record carrying the
   minted `run_id`, `meeting` (number · passcode · join_url · topic · start_time · duration · timezone,
   as scheduling left them), `step_order`, `step`, and the address-keyed `invitees` map. **A record that
   cannot be read is not a break to wait out — it is a stop; say so and do not proceed to a join.**
3. **Read the payload:** the **run id**, the durable record itself, and the meeting reference.
4. **Discharge and STOP.** Hand the resolved run id to
   [sync_edge_credential_to_capture_invocation_skill](../sync_edge_credential_to_capture_invocation_skill/SKILL.md),
   which draws the Meeting SDK credential at call time and performs `--resume <run id>`.
   **Do not invoke position 3 here.**

## Bounds this caller holds

- **It holds no session across the break** and creates no polling loop, no scheduled wake, and no wait
  primitive. **The interval is not this caller's to occupy.**
- **It writes no second run-state record.** How far the run has got is read from what position 2 already
  wrote. The composite stores nothing of its own.
- **It does not ask, answer or default the bot display name.** That question belongs to position 3 and is
  the entire consent basis toward the other participants.
- **It converts no QUESTION into a BLOCK** and swallows neither composite's preflight.

## Guarantee

`finalize_then_read_before_proceed`, discharged **by durability rather than by co-presence** — identically
at four seconds and at four days. Payload: the opened run — minted run id, durable resumable per-run
record, meeting reference. **Producer not invoked here; consumer not invoked here.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [meeting_open_and_invite](../../../meeting_open_and_invite/SKILL.md), [bot_join_and_capture](../../../bot_join_and_capture/SKILL.md)
- reads -> [meeting_open_and_invite](../../../meeting_open_and_invite/SKILL.md)'s finalized durable per-run record; guarantee **E4** and *THE E4 BREAK* in zoom_meeting_report_pipeline_sync.md; payload **E4** in zoom_meeting_report_pipeline_edge.md
- writes -> the resolved run id, handed to [sync_edge_credential_to_capture_invocation_skill](../sync_edge_credential_to_capture_invocation_skill/SKILL.md)
- nextSkill -> [sync_edge_credential_to_capture_invocation_skill](../sync_edge_credential_to_capture_invocation_skill/SKILL.md)
- nextInput -> the resolved run id and the finalized run record path
- sourceInvocation -> zoom_meeting_report_pipeline_invocation.md
- edge -> **E4** `meeting_open_and_invite -> bot_join_and_capture` (sync, spine, 2 -> 3, span 1, **THE BREAK**)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_credential_to_meetingopen_invocation_skill](../sync_edge_credential_to_meetingopen_invocation_skill/SKILL.md)
- consumerInvokedHere -> false (discharge-and-stop)
- consumerInvokedBy -> [sync_edge_credential_to_capture_invocation_skill](../sync_edge_credential_to_capture_invocation_skill/SKILL.md)
- feedsJoin -> none (join-SHAPED, not join-BEHAVED; no barrier, no ledger)
- memberSkillsUnchanged -> true
