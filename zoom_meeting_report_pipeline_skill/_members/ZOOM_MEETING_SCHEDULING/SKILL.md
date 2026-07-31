---
name: zoom_meeting_scheduling_skill
description: "Settle claims about the Zoom meeting-scheduling act — the single operational act that creates one meeting and, in the same act, fixes what will ever be collectable from it, yielding the meeting reference a report run is keyed to. Identify the act by what it RETURNS (a meeting reference — never by the word 'schedule', which the Zoom corpus also gives to a different product, Zoom Scheduler); establish who scheduled before assuming it was you; decide recording/consent settings recoverably, or find out what somebody else chose BEFORE the run spends its window discovering there is nothing to collect; hand the reference and its settings on in one outbound act and stop. Use when placing, bounding, or judging a claim about scheduling/creating a Zoom meeting in a meeting-report pipeline — whether the system makes the create call or (as the corpus's own MVP plan specifies) only ever consumes meetings somebody else scheduled."
---

# ZOOM_MEETING_SCHEDULING

**The scheduling act is the first act of a report run, and a setting it omits is omitted for good.**

The call succeeds. The reference is real. The join_url works. The meeting happens. An hour later,
collection reaches `expired` — *"Source did not become available within allowed window"* — because
recording was never enabled, and **nothing downstream can go back**. That is the identity: not an act
that might be done wrong, but **the only place a choice can be made, whose failure appears in a
different identity's terminal state, after the meeting is over.**

Its mirror is its predecessor. `ZOOM_MCP_PLUGIN` is the **last** layer before a person, so a constraint
it drops is dropped for good — there is nobody after it. This is the **first** act of the run, so a
setting it omits is omitted for good — there is nothing before it, and nothing after that can return.
**Irreversibility is what both ends of a chain have in common; neither inherits it from the other.**

## When to use

When placing, bounding, or judging any claim about creating or scheduling a Zoom meeting inside a
meeting-report pipeline: deciding whether some act *is* this identity, what it must decide, what it must
hand on, and — most often in this system — **what it must find out about a meeting somebody else
scheduled.**

## The gates, in order

### 1. Settle the yield first — what did it RETURN?

- a **meeting reference** (id / uuid / join_url — a meeting that now exists) → **this identity**;
- an **arrangement** (booking link, availability, event type — a meeting that does not exist yet) →
  **Zoom Scheduler, a different Zoom product.** Stop.
- **nothing new** (addressed, listed, retrieved) → the meeting **surface**. Not an act. Stop.

**A name may never answer this.** The corpus documents a `## Scheduler` section and a 21-scope
`scheduler:*` family whose `scheduler:write:insert_schedule` reads *"Create a schedule"*. Names collide;
**yields do not touch.** Look at what came back.

### 2. Establish who scheduled. Do not assume it was you.

**In this system the answer is always "somebody else."** Both MVP paths trigger on `meeting.started` /
`meeting.ended` / `recording.completed` — every one presupposes a meeting already scheduled elsewhere.
If the actor cannot be established, gate 4 applies, never gate 3.

### 3. If you schedule: decide the settings, recoverably

**Considered · chosen · recoverable.** Then check the four impersonators literally — *"it's obviously
deliberate" is not a check*, because **all four return `200`**:

1. the **unset field** — the account default applied;
2. the **copied payload** — values chosen for a different meeting;
3. the **default that is currently correct** — right by coincidence, and it changes with no diff and no
   deploy;
4. **the deliberate choice nobody wrote down** — **the dangerous one, because it is real.** It passes any
   review conducted by asking the person, and fails an hour later when the run needs the value and they
   are not there.

**If the run cannot read what was chosen, it was not decided.**

### 4. If somebody else scheduled: find out what they chose — before the run proceeds

Retrieve the meeting metadata, past-meeting details, the instances of a recurring series, whether a
recording exists, whether a transcript can be fetched (`can_download` / `download_restriction_reason`).

> **Whether the setting was right is recoverable. What the setting cost is not.**

This recovers **knowledge, never content**. Nothing returns what was never recorded; consent cannot be
back-filled onto a past hour.

**The gate is TIMING.** At minute zero it tells the run there is nothing to collect. Late, it tells the
run what `expired` already told it. **Gate 4 late is not gate 4.**

**In this system gate 4 is not the fallback — it is the act.**

### 5. Hand on the reference AND the settings, together, once — then stop

Together, because a reference without its settings keys the run to a meeting whose collectability it
cannot predict. Once and outbound, because B9's predicate is `invokes`. Then stop: the reference is
`MEETING_REPORT_JOB_STATE`'s to hold.

### 6. Run the gradient — has this act started running the run?

**trigger → wait → poll → retry → assemble → cache.**

> **The tell is MEMORY, not the call.**

The instant this act needs to remember something about a run, it has taken another identity's duty.
Waiting is orchestration's; polling is the collection state machine's; caching the reference is job
state's. **Nobody decides to cross this.**

*Inherited from `ZOOM_MCP_PLUGIN`, and stated as inherited rather than quietly reused: the gradient was
built for "where naming ends and doing begins", and this boundary is that same cut from the other side —
its first step is literally named `trigger`, Stage 3's own word for this role. Stage-3's R11 reached the
same line independently, by edge arithmetic. **Two methods, one line.** The predecessor's* direction *and*
backing *gates are **declined**: nothing composes this yield, and this act makes no offer.*

### 7. Refuse the direct reach to the source — and concede that it is true

Stage-3 **R11** rejected `ZOOM_MEETING_SCHEDULING -> ZOOM_CLOUD_RECORDING` as a **redundant transitive
shortcut** (`ChainNecessity`) — **not** as a contradiction.

- **Do not say the relation is false.** It is true. The run reaches the recording; this act starts the run.
- **Do say it is not this act's to own.** It arrives through orchestration → job state → the collection
  state machine.

> **A true relation you do not own is still not yours to assert. Ownership, not truth, is the test.**

The redundant edge is not merely redundant: asserted, a missing recording becomes **this act's** problem —
and to make good on it, this act must wait and poll. **Gates 6 and 7 are the same failure through
different doors.**

*The predecessor's R6 was a `StageContradiction` — a backwards edge, caught by any correctness check.
R11 tempts toward a truth, which correctness **accepts**. **The easier assertion to make is the one the
checks do not catch.***

### 8. Hold the four boundaries — four literal checks

1. **no credential is held** — drawn at call time from `INTEGRATION_SECRET_MANAGEMENT`, which names this
   identity from its own side while disclaiming the act;
2. **no meeting content is collected**;
3. **no report is generated**;
4. **the meeting surface is not absorbed** — this act acts **on** `ZOOM_MEETING_SYSTEM`; it is not it.

Three of this identity's five nearest neighbours are Stage-2 **MANUAL** rows with no identity files.
**Cite their source notes; create no identity for them; re-decide no MANUAL disposition.**

### 9. Date every concrete thing — on BOTH clocks

- **API clock** — `POST /users/{userId}/meetings`, `meeting:write:meeting`, id/uuid/join_url: what
  documents said on **2026-06-21** / **2026-07-15**, not facts about now. The source itself requires
  revalidation.
- **Plan clock** — whether this system performs the act reads **no**, on **2026-06-30** and again on
  **2026-07-01**.

**Never let one answer for the other.** An out-of-scope plan is not evidence the endpoint is gone; a live
endpoint is not licence to request the scope — unjustified scopes are a stated **production blocker**.

## The three refusals

1. **Never identify this act by its name.** The corpus gives the same word to a different product, with
   its own create-scope. Only the return decides.
2. **Never assume this system scheduled.** It does not. Its most consequential decision is made by a party
   it does not control, before it knows the meeting exists — which is why finding out is an act and not a
   courtesy.
3. **Never assert the reach to the source.** It is true, and it is not this act's. Correctness will not
   save you here; ownership is the test.

## What this skill never does

Never authors an endpoint call list, a request/response schema, a meeting record, or a recurrence
implementation as this identity's content. Never states a Zoom endpoint, scope, operation id or response
field as current. Never treats the `scheduler:*` scope family as this identity's vocabulary. Never holds
a credential. Never collects content or generates a report. Never claims the run it invokes. Never
creates an identity for a Stage-2 MANUAL neighbour, and never re-decides a MANUAL disposition.

## One reading that must not be made

Stage 2's row for this candidate opens *"No trigger."* Stage 3 calls it *"The trigger point that starts
one pipeline run."* **These do not conflict and must not be reconciled.** Stage-2's `trigger` is its
*fragmentation* vocabulary — a reason to split — answered in those same two words across **all 31** of its
non-spanning rows. Stage-3's `trigger` is the runtime predicate `invokes` (B9). One word, two vocabularies,
zero contradiction. **Read as one sense, Stage 2 would appear to deny exactly what Stage 3 asserts. It
denies nothing.**

## Derivation

This skill is the terminus of a chain, not a file written from memory:

- `_identity/ZOOM_MEETING_SCHEDULING.md` — the concept
- `_goal/zoom_meeting_scheduling_goal.md` — what it aims at
- `_task/zoom_meeting_scheduling_task.md` — the acts the aim requires
- `_knowledge/zoom_meeting_scheduling_knowledge.md` — what those acts presuppose
- `_method/zoom_meeting_scheduling_method.md` — the ordered gates
- chain source: `zoom_identity_24_zoom_meeting_scheduling_2026_07_15.md`
- entity sources, read as dated ENTITIES: `zoom_rest_api_core_catalog_2026_06_21.md` · `zoom_scopes_catalog_with_desc_2026_06_21.md` · `zoom_mvp_01_mvp_endpoint_scope_map_2026_06_30.md`

`IDENTITY` → `GOAL` → `TASK` → `KNOWLEDGE` → `METHOD` → **`SKILL`**.
