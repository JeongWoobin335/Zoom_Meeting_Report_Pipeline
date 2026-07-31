---
name: meeting_open_and_invite
description: "Open ONE accountable meeting-report run and get its named people in — before the meeting starts. Create the meeting (or retrieve the one somebody else scheduled, RECOVERING the creation-time settings that fix what will ever be collectable), mint the run id and bind it to that meeting, write durable resumable state BEFORE the run's first external act, settle the invitee set as a run-level fact, reach each named person exactly once while the invitation window is still open, and then RECORD HONESTLY what that reaching actually established — acceptance as the receiver's OPEN two-branch obligation, and the per-invitee outcome as a claim whose subject is an ADDRESS, bounded by a time, carrying its limit, with `delivered` and 'the person was reached' unrepresentable in the record. Use after the credential-and-access foundation exists (credential_access_foundation, 통합 스킬 1) and a specific meeting must become an opened, invited run — the before-the-meeting half of the pipeline. It ENDS before any collection: nothing is collected, no source is touched, no meeting is joined, no mailbox is held; joining and capturing belong to the separate bot_join_and_capture composite (통합 스킬 2b), and holding the return-path mailbox belongs to DELIVERY_FAILURE_RETURN_PATH, which is an ENTRY PRECONDITION here and not a member. Runs 6 member skills UNCHANGED as one deterministic single-context orchestration of EIGHT sync finalize-then-read edge invocations — a full spine scheduling -> orchestration -> job state -> invitation dispatch -> mail acceptance -> reachability claim, plus THREE non-adjacent chords whose guarantee is persistence across an interval."
---

# meeting_open_and_invite

One reusable interface over the **before-the-meeting** half of the Zoom meeting-AI report pipeline: it
turns *a meeting and a list of names* into **an opened, invited, honestly-recorded run**. It runs as one
deterministic, single-context orchestration of **eight** synchronous finalize-then-read handoffs across
**six** member skills, each invoked UNCHANGED.

**Why this sealing exists.** The prior sealing of this composite asserted that **four** members were what
this act needs. That boundary assertion has been falsified. Three identities that are part of what this
composite actually does did not exist when it was sealed: they were minted by the `20260726_183557`
pipeline run from mail-delivery reference material, and they own exactly the question the four-member
composite could not answer — **what a send actually establishes.** That gap was **observed, not
theorised**: a real invitation sent on 2026-07-26 recorded `verified: false`, because the composite had
per-invitee outcome slots and **no concept that could say what filling them licensed anyone to claim**.
`MAIL_ACCEPTANCE_COMMITMENT` and `RECIPIENT_REACHABILITY_CLAIM` now own that, and
`MEETING_INVITATION_DISPATCH` is no longer the last word on its own send.

The order is not a preference; it is **forced**, with **zero ordering freedom** — the spine is a directed
Hamiltonian path, Kahn's ready set is a singleton at all six iterations, and all `C(6,2) = 15` member
pairs are comparable. Each position earns its place:

- **Scheduling goes first** because a run must be keyed to something that exists. Its output is what the
  meeting *returned*, not what was requested, and its creation-time settings **fix what will ever be
  collectable** — recovered at minute zero, because *gate 4 late is not gate 4*. It is invoked **exactly
  once**: its gate 5 is *once and outbound*, and re-invoking it would **create a second meeting**.
- **Orchestration then job state**, because the run id must be minted and bound before there is anything
  to make durable — and **durable state must be written BEFORE the run's first external act**. The memory
  opens two caller positions before anything irreversible can happen. **Resumability is a product this
  composite builds, not a property conferred on it**, and that window is the one no later gate repairs.
- **Invitation dispatch** is the composite's **only irreversible external act**, which is why the handoff
  before it is a **HARD STOP**: no durable, run-id-addressable place to key a send means *halt before
  sending*, because a restart would reach a real person twice. The halt lands before dispatch has been
  invoked at all — halting there costs nothing; halting after the send is not available.
- **Mail acceptance, then the reachability claim**, because a send that is not honestly recorded is worse
  than one not made. Acceptance is the **receiver's OPEN two-branch obligation**, not a result; the claim
  is composed with its **subject bound to an address**, its **time**, and its **limit** — and its honesty
  is a property of the record's **grammar**, not of its author's care.

**`DELIVERY_FAILURE_RETURN_PATH` is an INPUT, not a member.** Its own skill says its work does not finish
when the send does: holding and reading a mailbox for minutes to days is a **standing capability on a
different clock**, entered by resume, consuming this composite's output. Its *posture* — a mailbox bound
to the envelope sender, read, coverage clock started before the first send — is an **entry precondition**;
its *reading life* is a separate downstream act. That is exactly the relation `bot_join_and_capture` has
to this composite, and no edge was manufactured to or from it.

**One known-open item, stated plainly rather than hidden.** `MEETING_INVITATION_DISPATCH`'s sealed
identity asserts that *"a late invitation is not late, it is void."* **That claim is wrong.** This
pipeline creates meetings with `join_before_host` on, and an invitation arriving ten minutes into a
sixty-minute meeting still buys a seat — **the real far edge is the meeting's END**, not its start. In
practice the overclaim refused a legitimate send. It is **not repaired here**: correcting a minted
identity's content is a retraction-and-re-mint of its whole chain, a separate act. The member is sealed
**UNCHANGED**, the runtime honours the honest rule, and the overclaim is carried as an **open feedback
item for the next pipeline run** so the next reader does not mistake the divergence for an accident. The
`ACC`/`INV` tense divergence (dispatch's `sent / failed / bounced / refused` has no place for `open`) is
carried on the same terms.

This composite **ends before any collection**. Nothing is collected, no source is touched, no meeting is
joined, nothing is captured, no mailbox is held, and no send's open branch is resolved. The
**during**-the-meeting half — joining as a bot and capturing — is the separate composite
`bot_join_and_capture` (통합 스킬 2b), **entered by RESUME** against the run this composite opens, possibly
days later, by a process sharing no continuity with the one that opened it.

## Write no throwaway script

**RUN `core/` — THIS IS NOT OPTIONAL AND IS NOT WHAT THIS RULE FORBIDS.** Every documented
`python -m core.*` command in this file is to be run exactly as written. `core/` IS the stage's work; it
was authored for it, it holds the refusals this stage is answerable for, and improvising around it is a
different and worse fault than the one below. **Running the commands is required. Writing new ones is
what is forbidden.**

**DO NOT WRITE A SCRIPT TO READ SOMETHING.** Open the file and read it. Where a shell is genuinely
needed — a registry value, an installed font, a process — one line is the whole of it.

Observed across real runs of this pipeline: small scripts were written to pretty-print a transcript,
to pull one timestamp out of a run record, to re-print a render record, to show a closed trail, and to
check an environment variable. **Not one of them was necessary.** Every answer was in a file that could
simply be read, or in a single shell line. They were convenience, and each was deleted afterwards —
which is exactly why the habit survives: it never leaves a trace to notice.

> **THE TEST IS NOT WHETHER THE SCRIPT WAS HARMLESS. IT IS WHY IT WAS WANTED.**
> A script to READ is unnecessary — read the file.
> A script to COUNT, AGGREGATE OR SUMMARISE means work is being done that this stage did not ask for,
> and the stage that produced the thing has already said what it is.

**And a script is never the fix for a gap.** If something genuinely needs doing that no command here
does, that is a finding about this pipeline and it is REPORTED — not quietly patched by a program
written on the spot and thrown away. A gap covered by hand once is a gap nobody knows about the next
time, because the next run has no memory of the hand that covered it.

**Never write into a skill folder.** Nothing this stage does creates a `.py` anywhere under
`_skill/` or under a deployed package — not a helper, not a patch, not a temporary file.

## Parameters

**This skill is a MODULE and these are its parameters.** `/meeting_open_and_invite` is already the call —
nothing further is needed to invoke it, and *"이 스킬을 실행해주세요"* is not a parameter. Values may be
supplied in the same line as the call, or left out.

> **THE RULE, and it is the whole reason this list exists: A VALUE SUPPLIED IS NOT ASKED FOR AGAIN.**
> Take it, say which parameter you took it as, and move on. Ask ONLY for what was not supplied. Never
> re-ask for something already given, and never default something that was not.

**The meeting — exactly ONE of these three, never a mixture:**

| parameter | standing | what it is |
|---|---|---|
| topic · start time · duration | **BLOCKING** as a group | creates a new meeting. Start time as ISO 8601 or in plain words ("10분 뒤"). **Duration defaults to 60 minutes and that default is stated, not silent** |
| a join URL or meeting number | **BLOCKING** as an alternative | uses a meeting somebody already scheduled. **Nothing is created**, and the creation-time settings are recovered as they stand |
| a run id | **BLOCKING** as an alternative | continues a run this skill already opened. Nothing is created and nothing is re-sent |

**And, always:**

| parameter | standing | what it is |
|---|---|---|
| the invitee list | **BLOCKING** | `name:address` or bare addresses, comma-separated, or a file that holds them |
| the run-record directory | optional | where the durable run record lands. Defaults inside this skill's own folder |

**THE INVITEE LIST IS THE ONLY IRREVERSIBLE PARAMETER IN THIS PIPELINE.** A message that went to a wrong
address cannot be recalled, and no bounce is ever read. **Supplied or asked for, it is READ BACK to the
operator verbatim and confirmed before a single send** — supplying it in the call line does not skip that
confirmation, and nothing else in this skill is confirmed twice.

## Reporting

> **Tell the operator only what they must DECIDE and what is BLOCKED. Everything else goes to the run
> record.** Do not narrate internal reasoning, do not explain checks that passed, do not justify what was
> not done, and do not volunteer a judgement that belongs to another stage. **A verdict nobody asked for is
> noise, and it buries the one line that mattered.**

**TWO CARVE-OUTS. The rule above does not suppress either of them.**

- **THE FLOW IS REPORTED — every run, in a few lines, BEFORE the work.** What this stage receives and
  from which skill (two or three lines), what it produces and which skill reads it next (one or two).
  `core/preflight.py` prints exactly those lines under *WHAT THIS STAGE RECEIVES, AND FROM WHERE* and
  *WHAT THIS STAGE PRODUCES, AND WHO READS IT NEXT* — **pass them on.** They are neither a decision nor
  a block, and they are **not** narration about internal reasoning: they are the **orientation the
  operator needs in order to act**, and an operator who cannot see that `bot_join_and_capture` resumes
  from the record this stage writes cannot judge what any later line means. Keep it short — this is not
  a licence to recite the rest of the preflight.
- **NAME SKILLS BY THEIR SKILL NAME when speaking to the operator** — `meeting_open_and_invite`,
  `bot_join_and_capture`, `credential_access_foundation`, … That name is the thing they will actually
  type. **The `통합 스킬 N` numbers throughout this file are internal shorthand between the builder and
  the vault; they mean nothing to someone receiving this pipeline**, and they appear nowhere the person
  can act on. A number may follow a name in parentheses where it genuinely helps —
  `bot_join_and_capture (통합 스킬 2b)` — but **a bare number must never appear alone**: "통합 2b" names
  nothing.

- **A passed check needs no sentence.** A durable record that opened, an idempotent key that read back, a
  mechanism that was viable, a send the transport accepted — the run record holds all of it, and **none of
  it is reported to the operator**.
- **A HALT is reported** — one line naming what is blocked and what would unblock it. The HARD STOP before
  dispatch is exactly that: *no durable place to key a send → stop before sending.* Its ground goes to the
  run record.
- **The DECISIONS here keep their FULL grounding, because the send is irreversible and reaches real
  people.** Confirming the invitee list, and any choice that permanently forecloses a mechanism, are **not
  narration** — a question the operator must answer stays, with everything the answer requires. A short
  report is not a report that withholds what a decision needs.
- **Nothing else is reported.** Not the spine and its chords, not which caller discharged or invoked, not
  the mechanism-selection reasoning trail, not the grammar of the acceptance record. **The honesty of the
  record is a property of the record — not of how much of it is read aloud.**

## Interface

- **Input**:
  - **The meeting to open the run on** — the meeting to create, or the reference to the one somebody else
    already scheduled, whose creation-time settings are then **recovered rather than chosen**.
  - **The credential-and-access foundation** established by `credential_access_foundation` (통합 스킬 1),
    supplying the **OAuth/REST and outbound transport credentials at call time — runtime-injected, never
    embedded**. There is **no credential step inside this composite**.
  - **The named invitee set** — named people with reachable addresses.
  - **The coverage-qualified return-path report, or its silence**, from `DELIVERY_FAILURE_RETURN_PATH` —
    an **entry precondition, not a member**: a mailbox bound to the envelope sender, read, with its
    coverage clock started **before this composite's first send**. *In practice this input is always its
    silence: `DELIVERY_FAILURE_RETURN_PATH` has no implementation in this vault, so no such reader exists
    and none is asked for. See “What a send establishes, said plainly” below.*
  - Environmental: the bound runRoot.
- **Outcome**: one meeting turned into an opened, invited, honestly-recorded run — **a meeting created, or
  an existing one recovered with its creation-time settings**, identified by what it returned; **an
  accountable, resumable run opened**, the run id minted and bound, the step order fixed, and **durable
  state written before the run's first external act**; **the named invitee set settled as a run-level
  fact**, per-invitee idempotent keys minted and read back before the first send, and **each named person
  reached exactly once, in window**, the set left readable at the end of the run; and **each send recorded
  honestly** — acceptance stored as the receiver's **OPEN two-branch obligation** rather than as a settled
  result, and the per-invitee outcome written as a claim whose **subject is an address**, **bounded by a
  time**, **carrying its limit** (*no failure reported*), with **`delivered`** and ***the person was
  reached*** **unrepresentable in the record**. **Nothing is collected, no source is touched, no meeting
  is joined.**

## Members (invoked UNCHANGED, in dependency order)

All six are code-free concept/governance skills, called as-is; none was modified and none was given a sync
or async parameter.

1. [ZOOM_MEETING_SCHEDULING](../ZOOM_MEETING_SCHEDULING/SKILL.md) — create the meeting, or retrieve the
   one already scheduled and **recover its creation-time settings**. Its output is the meeting reference
   (`id` / `uuid` / `join_url`) **plus the settings that travel with it in the same act** — including
   whether registration was enabled at creation and the join URL/passcode **as scheduling actually left
   them, not as requested**. Gate 5 is *once and outbound*.
2. [MEETING_REPORT_PIPELINE_ORCHESTRATION](../MEETING_REPORT_PIPELINE_ORCHESTRATION/SKILL.md) — mint the
   run id, bind it to the meeting reference, fix the step order. It **may not enrich** what it routes and
   stops at the job state.
3. [MEETING_REPORT_JOB_STATE](../MEETING_REPORT_JOB_STATE/SKILL.md) — open the durable, run-id-addressable
   memory **before the run's first external act**. It supplies three *different* capacities to three
   different consumers: a place to key a send · a vocabulary that holds `open` distinctly from `fine` · a
   shape in which `delivered` has nowhere to be written. Its target-opening test bars meeting-derived
   attributes.
4. [MEETING_INVITATION_DISPATCH](../MEETING_INVITATION_DISPATCH/SKILL.md) — settle the invitee set as a
   run-level fact, mint and read back the per-invitee idempotent keys, and **actually send** — the
   composite's only irreversible external act. Sealed UNCHANGED, carrying the *"a late invitation is
   void"* overclaim as an open feedback item.
5. [MAIL_ACCEPTANCE_COMMITMENT](../MAIL_ACCEPTANCE_COMMITMENT/SKILL.md) — what the receiving server's
   acceptance **is**: an **OPEN two-branch obligation** with its grammatical subject bound as a value (the
   server that answered) and its second branch explicitly open as of time T. Its step 1 **stops** if the
   record cannot say `open` distinctly from `fine`.
6. [RECIPIENT_REACHABILITY_CLAIM](../RECIPIENT_REACHABILITY_CLAIM/SKILL.md) — compose the per-invitee
   claim honestly: **subject is an address**, bounded by a time, carrying its limit (*no failure
   reported*), consuming the coverage-qualified return-path report or its silence from outside. The
   claim's shape is fixed **at the moment the claim is composed, not afterwards**.

## Body

Deterministic, single owning context (`meeting_open_and_invite_chain_context`, whose `contextLifetime` is
**the run's front, by design** — it opens at member 1's create/retrieve act and closes when member 6's
last per-invitee claim is written); **eight** ordered sync finalize-then-read edge invocations; no
branches, no conditionals, no loops, no async fan-out, no wait-for-all join, no barrier. The topology is
the **full spine `1→2→3→4→5→6` with THREE chords** (`1→4`, `3→5`, `3→6`). **Caller firing order is not
member order** — it differs at positions 4, 6 and 8, and that difference is the whole content of the
chords. The callers run strictly in this order:

1. [sync_edge_scheduling_to_orchestration_invocation_skill](edges/sync_edge_scheduling_to_orchestration_invocation_skill/SKILL.md)
   — `1 → 2` (spine). **The sole invocation point of member 1.** Payload: the meeting reference delivered
   in one complete gate-5 outbound act, **plus the settings that travel with it**. Reads that FINALIZED
   hand-off, then **invokes member 2**. **Member 1's persistence obligation to caller 4 opens here.**
2. [sync_edge_orchestration_to_jobstate_invocation_skill](edges/sync_edge_orchestration_to_jobstate_invocation_skill/SKILL.md)
   — `2 → 3` (spine). Continues member 2's same invocation. Payload: the run as three values — the minted
   run id, its binding to the meeting reference, the fixed step order. **Invokes member 3**, whose gate 1
   opens the durable memory *before the run's first external act*. **Both of member 3's persistence
   obligations — to callers 6 and 8 — open here.**
3. [sync_edge_jobstate_to_invitation_invocation_skill](edges/sync_edge_jobstate_to_invitation_invocation_skill/SKILL.md)
   — `3 → 4` (spine, **HARD STOP**). Payload: a durable, run-id-addressable place to key a send — open,
   writable and read-back-capable **before the first send**. **Discharges and STOPS without invoking.**
   **On failure it HALTS the whole workflow**, before member 4 is invoked at all — *no durable place to
   key a send → stop before sending; a restart would reach a real person twice.*
4. [sync_edge_scheduling_to_invitation_invocation_skill](edges/sync_edge_scheduling_to_invitation_invocation_skill/SKILL.md)
   — **`1 → 4` CHORD, gap 3.** **Closes the persistence obligation opened at caller 1 — members 2 and 3
   ran in the interval.** Payload: whether registration was enabled **at meeting creation**, and the join
   URL and passcode **as scheduling left them**. Reads member 1's finalized output **directly, past
   members 2 and 3**, and does **not** re-invoke member 1. **Nothing runs between this read and the
   consumer's use of it.** Then **invokes member 4** — the composite's only irreversible external act runs
   behind this caller.
5. [sync_edge_invitation_to_acceptance_invocation_skill](edges/sync_edge_invitation_to_acceptance_invocation_skill/SKILL.md)
   — `4 → 5` (spine). Continues member 4's same invocation. Payload: the attribution — the outbound
   transport hand-off **as an event with a time**, this attempt's per-invitee idempotent key, and these
   envelope recipients; **not** the transport's reply, whose bytes are the transport's. **Discharges and
   STOPS without invoking**, because it must be read immediately after the hand-off, before any consumer
   reads the result.
6. [sync_edge_jobstate_to_acceptance_invocation_skill](edges/sync_edge_jobstate_to_acceptance_invocation_skill/SKILL.md)
   — **`3 → 5` CHORD, gap 2, STOP-GATED.** **Closes the obligation opened at caller 2 — member 4 ran in
   the interval, and member 4 is the constraint's PRINCIPAL VIOLATOR, so it could not have been the
   carrier.** Payload: a record whose vocabulary holds `open` distinctly from `fine`, per recipient, read
   as **member 3's** capacity — *not whatever member 4 last wrote into it*. If it cannot, the consumer's
   step 1 **stops**: *a store with no way to hold `open` does not fail loudly, it stores `done`, and that
   row reads like a success forever.* Then **invokes member 5**.
7. [sync_edge_acceptance_to_reachability_invocation_skill](edges/sync_edge_acceptance_to_reachability_invocation_skill/SKILL.md)
   — `5 → 6` (spine). Continues member 5's same invocation. Payload: the acceptance per named recipient,
   subject bound **as a value**, second branch explicitly **open as of time T** — **cited, explicitly not
   re-derived**. **Discharges and STOPS without invoking.**
8. [sync_edge_jobstate_to_reachability_invocation_skill](edges/sync_edge_jobstate_to_reachability_invocation_skill/SKILL.md)
   — **`3 → 6` CHORD, gap 3.** **Closes the longest obligation — caller 2 to caller 8, past two
   intervening WRITERS into the very record being handed on.** Payload: the durable per-invitee outcome
   record whose *shape* the claim's honesty is a property of — *no field for `delivered`, no default
   meaning it, no blank that reads as it*. Members 4 and 5 **write into** that record but neither *holds*
   it, and a writer cannot hand on a record it does not own. Then **invokes member 6**; **last caller.**

**Obligations the orchestration must not flatten.** **Eight guarantees, never five** — the transitive
reduction of this graph *is* the five-edge spine and the three chords are precisely the edges it deletes;
reduction is valid on the **ORDER** and invalid on the **DEPENDENCY SET**, and a five-caller reading would
be checkable-correct against the order and wrong in three places. **The three chords are PERSISTENCE
ACROSS AN INTERVAL, never adjacency and never a relayed copy** — each is discharged by a **direct read**
of the producer's own finalized output after the interval; ***position after the producer is NOT
satisfaction, and `ran` is not `was read`***; at each shaped node **both guarantees are discharged
separately and the chord one is never the redundant one**. **The three JOB-produced guarantees are not
collapsed** — `3→4`, `3→5` and `3→6` are three different capacities of one record, and collapsing them
would discharge one consumer's precondition and silently drop two. **Each member is invoked EXACTLY
ONCE** — 6 members, 6 invocations, 8 callers: at each of the three shaped nodes (members 4, 5, 6, all
in-degree 2) **the chord caller invokes and the spine caller discharges and stops**, because persistence
is only demonstrable by reading *after* the interval, so the chord caller runs last; the three
invoke/discharge pairs `(3,4)`, `(5,6)`, `(7,8)` are **indivisible**. Callers 2, 3, 5, 7 and 8 continue
producers already invoked and **never restart one**. **One context is the only assignment that exists** —
the three live intervals (callers 1–4, 2–6, 2–8) union to the entire sequence, so all seven candidate
boundaries fall inside an open interval and three additionally split an invoke/discharge pair: **7 of 7
cuts blocked**. **Async is skipped as a verified structural fact** — total order on six members, largest
antichain 1, singleton Kahn frontier at all six iterations, so no parallel group; and with exactly one
group the wait-for-all rule's *"from different groups"* clause fails at all three in-degree-2 nodes, which
are **join-SHAPED, not join-BEHAVED** — **a later reader should not go looking for a join determination.**
The rejected chord `4→6` (a transitive shortcut past member 5) and the five feedback relations (`4→3`,
`5→3`, `6→3`, `3→2`, `4→2`) are **settled non-edges, not missing steps**, and no caller exists for the
`DELIVERY_FAILURE_RETURN_PATH` seam — it is an interface input. There is **no credential step, no mailbox
step, no collection step, and no join-the-meeting step.**

## Execution layer

Runtime code lives in `core/` — added to this sealed composite folder by the caller AFTERWARD — and is
COMPLETE: it creates or retrieves the meeting, opens the run and writes its durable record before the
first external act, reaches each named invitee, and records what each send actually established. It
REUSES `credential_access_foundation` (통합 스킬 1) for every credential VALUE when that skill is present,
falling back to a local read only when it is not; nothing is embedded. The six member skills remain
deliberately code-free concept/governance skills.

**What the runtime enforces that a reader might otherwise assume away:**

- **The window closes at the meeting's END, not its start.** An invitation arriving mid-meeting still
  buys a seat — `join_before_host` is on. *(This diverges from `MEETING_INVITATION_DISPATCH`'s sealed
  identity, which asserts a late invitation is "void". That claim is wrong, the member is sealed
  UNCHANGED, and the overclaim is carried as an open feedback item. The runtime honours the honest rule;
  the divergence is deliberate and recorded, not an accident.)*
- **Per-invitee idempotent keys are written and read back BEFORE the first send**, so a re-run never
  reaches a person twice.
- **An acceptance is recorded as an OPEN two-branch obligation**, not as "done" — with the obligated
  party bound as a value and the second branch unresolved.
- **`delivered` is unrepresentable.** No status value in the record means arrival. The strongest thing
  written is *accepted, and no failure reported as of T*, whose subject is an **address**, carrying its
  limit and whether the silence is coverage-qualified.

### Files

```
meeting_open_and_invite/
├── SKILL.md
├── requirements.txt          # stdlib only — no pip install; Python 3.10+
└── core/
    ├── __init__.py
    ├── preflight.py          # RUN THIS FIRST: what this stage needs, present or absent
    ├── creds.py              # custody: Zoom OAuth (required) + SMTP (optional), both drawn from 통합 1
    ├── endpoints.py          # action -> endpoint + scopes, resolved from 통합 1's endpoint map
    ├── scheduling.py         # create the meeting (registration ON by default — see below)
    ├── runstate.py           # durable run record, per-invitee keys, acceptance + claim shapes
    ├── invite.py             # window, mechanism viability, per-invitee send, honest outcome
    └── run.py                # orchestrate with a RUNTIME PREFLIGHT-STOP
```

### Usage

**Run the preflight FIRST — before any of the commands below.** It prints, in one pass, what this
stage receives and from whom, what it produces and who reads it next, and EVERY required input
present or absent, each with what it is and what breaks without it. The absent ones additionally
say how to supply them — the operator can give a value in chat or name a file that holds it, and
each row names the flag or environment variable that carries it. It **reports only**: it creates
no meeting, sends nothing, writes no run record and stores no credential, and it never prints a
secret value.

```bash
python -m core.preflight                                   # nothing supplied yet: the full ask
python -m core.preflight --topic "설계 리뷰" --start-time 2026-07-28T10:00:00Z \
    --invite "이름:a@x.com,b@y.com"                          # measures exactly what you would run
```

Exit code `0` means every blocking item is present; `2` means at least one is absent and the last
lines name which. The invoking agent should run this and **ask the operator for exactly the absent
items** rather than improvising a command and reading a bare failure. The preflight also prints the
addresses that would be reached — **printing the list is not confirming it**; the confirmation
below still stands.

Secrets are injected at run time, never embedded — and all of them are governed by 통합 스킬 1:

```bash
export ZOOM_ACCOUNT_ID=...  ZOOM_CLIENT_ID=...  ZOOM_CLIENT_SECRET=...   # required
export SMTP_HOST=smtp.gmail.com  SMTP_USER=...  SMTP_PASSWORD=...  SMTP_FROM=...   # for the smtp reach
export MEETING_RUN_DIR=...                                              # where run records land
```

```bash
# CREATE a meeting, open the run, and invite:
python -m core.run --topic "설계 리뷰" --start-time 2026-07-28T10:00:00Z --invite "이름:a@x.com,b@y.com"

# USE a meeting somebody else scheduled (nothing is created):
python -m core.run --meeting "https://us06web.zoom.us/j/86882727305?pwd=..." --invite a@x.com

# RESUME: re-send only invitees still pending — already-terminal people are never reached twice
python -m core.run --resume run_86882727305_20260728_090000
```

**Reach mechanism — three, strongest first, and the runtime picks the strongest VIABLE one:**

| | strength | needs |
|---|---|---|
| `registrant` | Zoom mails each person a **unique** join URL; the registrant list reads back, so reaching is **checkable** | registration enabled **at meeting creation** (a Licensed-plan feature) + the registrant scopes |
| `smtp` | this system composes and sends the invitation itself — **works on any Zoom plan**; the transport answers per recipient | the mail transport credential |
| `zoom_invitees` | records the addresses on the meeting | `meeting:update:meeting` — but delivery depends on the host account's notification settings, so **success is not evidence anyone was reached** |

Pass `--mechanism` to force one, or let the runtime choose. The mechanism it picked is one line; **its
reasoning trail is produced in full and goes to the run record, not to the operator.**
`--no-registration` creates the meeting so attendees join straight in, at the cost of losing the
registrant mechanism for that meeting **permanently**.

**Before inviting, the invoking agent SHOULD confirm the invitee list with the user** — an invitation is
irreversible and reaches real people. The runtime refuses an empty list rather than opening a run nobody
was told about.

**What a send establishes, said plainly.** A send that succeeds means **a transport accepted the message
for that ADDRESS**. Whether it reached anyone **is not observable here** — and **no bounce monitoring
exists**: `DELIVERY_FAILURE_RETURN_PATH` is a concept skill with no implementation anywhere in this vault,
so **nothing reads a return-path mailbox** and **silence after a send guarantees nothing**. Do not ask the
operator for return-path coverage; there is no reader whose uptime they could state. Every claim
accordingly records its silence as **unqualified** — which is now simply the only honest value, not a
penalty for leaving something unanswered. The `--return-path-coverage` flag and everything behind it are
**kept**: if a reader is ever built, that is where its interval goes.

## Links

- identity -> COMPOSITE
- producedBy -> composite_sealing_skill
- usesSkill -> composite_sealing_skill
- compositeEntity -> meeting_open_and_invite_composite.md
- workflow -> meeting_open_and_invite_workflow.md
- members ->
  [ZOOM_MEETING_SCHEDULING](../ZOOM_MEETING_SCHEDULING/SKILL.md),
  [MEETING_REPORT_PIPELINE_ORCHESTRATION](../MEETING_REPORT_PIPELINE_ORCHESTRATION/SKILL.md),
  [MEETING_REPORT_JOB_STATE](../MEETING_REPORT_JOB_STATE/SKILL.md),
  [MEETING_INVITATION_DISPATCH](../MEETING_INVITATION_DISPATCH/SKILL.md),
  [MAIL_ACCEPTANCE_COMMITMENT](../MAIL_ACCEPTANCE_COMMITMENT/SKILL.md),
  [RECIPIENT_REACHABILITY_CLAIM](../RECIPIENT_REACHABILITY_CLAIM/SKILL.md)
- edges ->
  [sync_edge_scheduling_to_orchestration_invocation_skill](edges/sync_edge_scheduling_to_orchestration_invocation_skill/SKILL.md),
  [sync_edge_orchestration_to_jobstate_invocation_skill](edges/sync_edge_orchestration_to_jobstate_invocation_skill/SKILL.md),
  [sync_edge_jobstate_to_invitation_invocation_skill](edges/sync_edge_jobstate_to_invitation_invocation_skill/SKILL.md),
  [sync_edge_scheduling_to_invitation_invocation_skill](edges/sync_edge_scheduling_to_invitation_invocation_skill/SKILL.md),
  [sync_edge_invitation_to_acceptance_invocation_skill](edges/sync_edge_invitation_to_acceptance_invocation_skill/SKILL.md),
  [sync_edge_jobstate_to_acceptance_invocation_skill](edges/sync_edge_jobstate_to_acceptance_invocation_skill/SKILL.md),
  [sync_edge_acceptance_to_reachability_invocation_skill](edges/sync_edge_acceptance_to_reachability_invocation_skill/SKILL.md),
  [sync_edge_jobstate_to_reachability_invocation_skill](edges/sync_edge_jobstate_to_reachability_invocation_skill/SKILL.md)
- nextSkill: none
- nextInput: none

_Provenance links (identity/producedBy/usesSkill) are written as PLAIN TEXT, not Markdown links, per the
vault convention — they would otherwise dangle out of the package at deploy time. Member and edge-caller
links are in-package Markdown links that resolve within the sealed composite._
