---
name: zoom_meeting_report_pipeline_skill
description: "Run ONE meeting's whole report pipeline as ONE invocation — from credential readiness to the delivered report — by calling the eight sealed stage composites IN ORDER, knowing how far the run has got by READING what those stages already wrote to disk, and handing each stage what the earlier ones produced so no file path is carried by hand. It performs NONE of the stages' work: it records no meeting, joins nothing, transcribes nothing, judges nothing, writes no sentence of the report, renders nothing, and sends nothing. ONE command; no record on disk means start at the first stage, a record means resume at the first unfinished one — the same predicate evaluated the same way both times, so NOTHING branches on which case it was and a second invocation is not a design step. The only genuine break is the wait until meeting time (spanned by the durable run record, never by a held session); bot capture and transcription run in the BACKGROUND and notify — waits inside one run, never re-invocations, never held; human approval is a QUESTION inside the run. The five operator questions stay PER-STAGE and are only ANNOUNCED up front as a preview requiring no answer — the bot display name is NEVER defaulted, and redaction and target audience cannot honestly be answered before the meeting happened. Two facts stop being thrown away: the invitee list reaches delivery as the recipient set (never re-elicited) and the exclusion facts reach the reviewer BEFORE the decision. It SWALLOWS NOTHING — every member's preflight and every refusal stays live, a green line is a convenience and never a permission, and NOTHING IS SENT WITHOUT AN EXPLICIT APPROVAL FROM A NAMED REVIEWER. Use when a meeting must become a delivered report end to end, or when a stopped run must resume rather than restart. Runs 8 member composites UNCHANGED, each exactly once, as one deterministic SINGLE-CONTEXT orchestration over a TOTAL and UNIQUE order — 15 sync finalize-then-read edge invocation callers, ZERO async callers, ZERO barriers, ZERO ledgers, 13 ordered steps plus 2 NESTED mid-span reads. It STORES NOTHING of its own and has NO core/."
---

# zoom_meeting_report_pipeline_skill

One reusable interface over the **whole** Zoom meeting-AI report route — 통합 스킬 1 through 7+8. It does
**three things and nothing else**:

1. **CALLS the eight stage composites in order**, so the operator issues **one command instead of eight**;
2. **KNOWS how far the run has got**, read from **what the stages already wrote to disk**, so a run that
   stopped **resumes rather than restarting**;
3. **HANDS each stage what the earlier stages produced**, so **no file path is carried by hand**.

***It performs NONE of the stages' work.*** It records no meeting, joins nothing, transcribes nothing,
judges nothing, writes no sentence of the report, renders nothing, and sends nothing. Every one of those
acts happens **inside a member invoked UNCHANGED**. A composite that performed any stage's work would be a
ninth stage, not a route over eight.

**And a fourth thing, stated as an outcome because it is one: IT SWALLOWS NOTHING.** The route is not worth
having if it is bought at the cost of the stages' own refusals. **A green line at the top is a convenience,
never a permission** — so this composite emits no green line at all, and the stage that needs a thing keeps
the right to refuse it.

It runs as **one deterministic, single-context orchestration of 15 generated sync edge invocation callers**,
every one `finalize_then_read_before_proceed`, across **8 member composites, each invoked UNCHANGED and
EXACTLY ONCE**, in the **unique** topological order `1 → 2 → 3 → 4 → 5 → 6 → 7 → 8`.

**`asyncRequired` is FALSE as a verified structural value.** Seven of the fifteen edges — the span-1 edges
`E1 · E4 · E6 · E8 · E10 · E12 · E15` — form a **SPINE visiting all eight positions**, so **all 28 member
pairs are comparable**, `independentGroups` is **NONE**, and the largest antichain is **1**. *A single chain
has no parallelism.* **Async callers 0 · fan-out points 0 · barriers 0 · ledgers 0 · slots 0 · lanes 0.**
The background waits inside two members are **how one member waits**, never *two members having no edge
between them*.

**But the mode set is FIFTEEN, not seven.** The eight forward shortcuts (`E2 · E3 · E5 · E7 · E9 · E11 ·
E13 · E14`) are order-redundant and **NOT handoff-redundant** — they carry, among others, the three the
route exists for. ***A transitive shortcut in the ORDER is a full handoff in the DATA.***

## Interface

- **Input** — what the run needs to start that no internal step supplies:
  - **The credential VALUES, runtime-injected into the process that is running** — Zoom OAuth
    (`ZOOM_ACCOUNT_ID` / `ZOOM_CLIENT_ID` / `ZOOM_CLIENT_SECRET`), the **Meeting SDK key/secret** (a
    **different credential class** — an S2S REST token does not authenticate a join and fails it in a way
    that mimics a bug), and the outbound send credentials (**SMTP BLOCKING**; Telegram/Discord **optional,
    and absent they are NAMED GAPS that block nothing**). **Never embedded. Held nowhere. Drawn at each
    consumer's own call time and released.** ***On an entry that resumes in a fresh process the injection
    must be present again in THAT process*** — an environmental precondition of re-entry, not a store this
    composite may create.
  - **The meeting** — one to create, or the one somebody else scheduled with its creation-time settings
    recovered — **and the named invitee list.** Both are settled once, when the meeting is opened.
  - **The IDENTIFIED, NAMED reviewer and their ONE explicit approve / reject / edit decision.** External,
    captured, never authored anywhere here.
  - **The five operator answers — each asked LATER, by the stage that needs it, never at entry:** the bot
    display name · the recognizer checkpoint and meeting language · the target audience · the consent basis
    and redaction · the reviewer name and decision.
  - **The human-review posture** set by ZOOM_SECURITY_CONSENT_POLICY — **enforced** at the last stage,
    owned nowhere here.
  - **The return-path posture** of DELIVERY_FAILURE_RETURN_PATH — an **ENTRY PRECONDITION**, not a member.
  - **The members' own `core/` values, supplied at DEPLOYMENT time** — `MEETING_RUN_DIR`,
    `MEETING_CAPTURE_DIR`, the transcript out-dir, the render stem directory. **They belong to the members.
    This composite has no `core/` of its own.**
  - **What is NOT an input, and is the whole point of this interface: no progress state · no file path ·
    no recipient set · no answer to any of the five questions · and no "which case is this."**
- **Outcome** — what the run produces as its final result:
  **ONE delivered report: ONLY what an IDENTIFIED, NAMED reviewer explicitly approved, reaching each named
  ADDRESS EXACTLY ONCE, with the run's continuity record CLOSED — by ONE command, resuming from what is on
  disk, with every file path handed over rather than carried.**
  **Plus the fourth clause: every member's preflight stays live, every member's refusals stay live, and
  *NOTHING IS SENT WITHOUT AN EXPLICIT APPROVAL FROM A NAMED REVIEWER*.**

## Members (invoked UNCHANGED, EXACTLY ONCE each, in the settled order)

**The eight are SEALED COMPOSITES. Not one is modified, renamed, re-sealed, or given a sync or async
parameter. Membership is CLOSED — there is no ninth, and `core/` is not one.**

1. [credential_access_foundation](_members/credential_access_foundation/SKILL.md) — 통합 스킬 1 — *in-degree 0;
   the route's entry.* Establishes credential custody and the app/MCP access surface. **It writes no file,
   and silence is not a file** — so E1/E2/E3 are discharged by **RE-DRAW at the consumer's own call time**,
   never by a stored secret.
2. [meeting_open_and_invite](_members/meeting_open_and_invite/SKILL.md) — 통합 스킬 2a — *the before-the-meeting
   half.* Opens the run, mints the run id, writes the **durable resumable per-run record BEFORE the run's
   first external act**, settles the **invitee set as a run-level fact**, and reaches each named person
   once. ***Resumability is a product this member builds; this composite only reads it.***
3. [bot_join_and_capture](_members/bot_join_and_capture/SKILL.md) — 통합 스킬 2b — *the during-the-meeting half,
   ENTERED BY RESUME.* Joins as a **VISIBLE participant bot** and captures. **It MUST ASK the bot display
   name** — the entire consent basis toward the other participants — and its capture is a **background task
   launched once and awaited by notification.**
4. [transcribe_captured_audio](_members/transcribe_captured_audio/SKILL.md) — 통합 스킬 3 — one closed transcript
   artifact with its evidentiary ceiling stated inside it. **Hand the `.json` forward, never the lossy
   `.md`.**
5. [judge_transcript_purpose](_members/judge_transcript_purpose/SKILL.md) — 통합 스킬 4 — settles **what kind of
   output this material should become**, or **declines by one of four separately named causes**. ***A
   named decline is a valid finalized payload, and a run in which nothing was refused should be read as a
   failure.***
6. [compose_report_content](_members/compose_report_content/SKILL.md) — 통합 스킬 5 — fills the one already-
   selected kind's form with actual content, and emits its **composition record** beside it. Consent
   linkage and the redaction decision are **BLOCKING**, and while either is unestablished the report is
   **SUPPRESSED — a suppression, not a warning.**
7. [format_and_render_report](_members/format_and_render_report/SKILL.md) — 통합 스킬 6 — applies a form and
   renders ONE PDF **without changing what the document says**. Its draft read is **WHOLE OR NOTHING**; a
   missing engine yields **HTML plus a recorded reason as a COMPLETE result**, never a degraded PDF.
8. [approve_and_deliver_report](_members/approve_and_deliver_report/SKILL.md) — 통합 스킬 7+8 — **the TERMINUS.**
   Holds delivery **CLOSED by default**, opens it only on an explicit approval from an identified reviewer,
   reaches each address once, and **CLOSES** the run's continuity record. `precedes` = `none` — a VALUE.

## Body

### the shape

**ONE owning context · step 0 (announce) · step 0.5 (probe) · 13 ordered caller steps + 2 NESTED mid-span
reads = 15 caller uses, 1:1 with `E1`–`E15`, all sync.** **Loops 0 · conditionals branching on which case it
was 0 · concurrency constructs 0 · context switches 0 · files written by this composite 0.**

### step 0 — the run's opening, the FIRST act of EVERY entry

Emitted **before the resume probe reads anything** and **before any caller is entered** — which is what
makes its content unable to vary by entry. It emits exactly three things:

1. **ONE whole-route flow statement**, naming the eight stages **BY SKILL NAME**, in order:
   `credential_access_foundation` (통합 스킬 1) → `meeting_open_and_invite` (통합 스킬 2a) →
   `bot_join_and_capture` (통합 스킬 2b) → `transcribe_captured_audio` (통합 스킬 3) →
   `judge_transcript_purpose` (통합 스킬 4) → `compose_report_content` (통합 스킬 5) →
   `format_and_render_report` (통합 스킬 6) → `approve_and_deliver_report` (통합 스킬 7+8).
   ***Made ONCE per run.*** It replaces the eight separate per-stage flow statements. **`통합 스킬 N` may
   follow a name in parentheses and NEVER stands alone.**
2. **THE FIVE-QUESTION PREVIEW — all five, always, requiring NO ANSWER**, each attributed to the stage that
   will ask it:

   | | question | asked LATER by | announced as |
   |---|---|---|---|
   | 1 | **the bot's display name** | position 3, immediately before the join | *"you will be asked, and it will never be defaulted"* |
   | 2 | **recognizer checkpoint and meeting language** | position 4 | *"you will be asked"* |
   | 3 | **target audience** | position 6 | *"you will be asked AFTER the meeting has happened"* |
   | 4 | **consent basis and redaction** | position 6, its own **BLOCKING** questions | *"you will be asked AFTER the meeting has happened"* |
   | 5 | **reviewer name and decision** | position 8 | *"you will be asked, and nothing is sent without it"* |

3. **The entry point the probe computed, as a VALUE** — *"this entry starts at `<stage skill name>`"* — in
   the same sentence shape whatever the value is.

**Nothing else is emitted. NO GREEN LINE, no readiness statement, no preflight result, no summary.** Step 0
**answers, defaults and front-loads nothing** — ***questions 3 and 4 cannot honestly be answered before the
meeting happened*** — **checks nothing, vouches for nothing, stops nothing, and writes nothing.**

### step 0.5 — the resume probe

`firstUnfinished` = **the lowest position `1..8` whose OWN finalized output is not readable on disk**:

| position | what the probe reads |
|---:|---|
| 1 | **none — it writes no file.** Witnessed only through position 2's record. |
| 2 | `<MEETING_RUN_DIR>/run_<meeting>_<stamp>.json` |
| 3 | `<MEETING_CAPTURE_DIR>/<number>/meeting_audio.wav` + `result.json` |
| 4 | the sealed `<artifact_id>.json` — **never the `.md`** |
| 5 | the judgment document emitted beside the artifact |
| 6 | `report.json` **AND** `*.composition.md` — **both** |
| 7 | `<stem>.html` · `<stem>.pdf` · `<stem>_render_record.json` |
| 8 | the approval record and the closed audit trail |

> ### The dispatch rule — ONE predicate, no case analysis: **run a caller IFF `position(its consumer) ≥ firstUnfinished`.**

**A FILTER over one fixed sequence, not a branch between two plans.** No record → `firstUnfinished = 1` →
**all 15 callers run in one entry, carrying the pipeline from position 1 to position 8.** A record → the
finished positions' callers are skipped and the rest run **in the same order, with the same guarantees,
using the same caller files.** ***The same predicate is evaluated the same way in both cases; the number
differs, the procedure does not.*** There is **no `if immediate … else …`** anywhere, **no notion of a
"second invocation"**, and **no step that exists in one case and not the other.**

**Five bounds:** `firstUnfinished` is **recomputed at every entry and NEVER persisted** — *a second
run-state record above the stages is exactly what this composite refuses to have*; the probe **knows about
a stage the operator ran alone**, because it reads that stage's own artifact rather than a ledger of what
this composite did; ***it GRANTS NOTHING*** — a position it judged *finished* is not vouched for, and every
entered position runs **its own preflight with its full right to refuse**; **an unreadable artifact is a
STOP TO REPORT**, never a break to wait out and never a licence to re-elicit anything; and it **asks the
operator nothing.**

### the 15 caller steps, in execution order

| # | caller | edge | invokes |
|---:|---|---|---|
| 1 | [sync_edge_credential_to_meetingopen_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_credential_to_meetingopen_invocation_skill/SKILL.md) | **E1** 1→2 | **positions 1 THEN 2** |
| 2 | [sync_edge_meetingopen_to_capture_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_meetingopen_to_capture_invocation_skill/SKILL.md) | **E4** 2→3 | — *discharge-and-stop; **THE BREAK*** |
| 3 | [sync_edge_credential_to_capture_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_credential_to_capture_invocation_skill/SKILL.md) | **E2** 1→3 | **position 3, BY RESUME**; asks the bot display name |
| 4 | [sync_edge_capture_to_transcript_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_capture_to_transcript_invocation_skill/SKILL.md) | **E6** 3→4 | **position 4** — the background task's **EXIT is the finalize** |
| 5 | [sync_edge_transcript_to_judgment_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_transcript_to_judgment_invocation_skill/SKILL.md) | **E8** 4→5 | **position 5** — the sealed `.json`, **never the `.md`** |
| 6 | [sync_edge_transcript_to_compose_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_transcript_to_compose_invocation_skill/SKILL.md) | **E9** 4→6 | — the same artifact **as citable units** |
| 7 | [sync_edge_judgment_to_compose_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_judgment_to_compose_invocation_skill/SKILL.md) | **E10** 5→6 | — **a named decline included** |
| 8 | [sync_edge_capture_to_compose_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_capture_to_compose_invocation_skill/SKILL.md) | **E7** 3→6 | **position 6** — the meeting's moment, read directly |
| 9 | [sync_edge_compose_to_render_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_compose_to_render_invocation_skill/SKILL.md) | **E12** 6→7 | **position 7** — the draft **WHOLE**, seven named fields |
| 10 | [sync_edge_render_to_delivery_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_render_to_delivery_invocation_skill/SKILL.md) | **E15** 7→8 | — **ATTACHED WHOLE**, read at message shaping |
| 11 | [sync_edge_judgment_to_delivery_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_judgment_to_delivery_invocation_skill/SKILL.md) | **E11** 5→8 | — **the judgment's exclusion facts, PRE-DECISION** |
| 12 | [sync_edge_compose_record_to_delivery_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_compose_record_to_delivery_invocation_skill/SKILL.md) | **E14** 6→8 | — **the composition record's exclusion facts, PRE-DECISION** |
| 13 | [sync_edge_compose_draft_to_delivery_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md) | **E13** 6→8 | **position 8, EXACTLY ONCE** — `report.json` **AS FIELDS** |
| 13a | [sync_edge_meetingopen_to_delivery_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_meetingopen_to_delivery_invocation_skill/SKILL.md) | **E5** 2→8 | — **NESTED** at destination resolution — **THE RECIPIENT SET** |
| 13b | [sync_edge_credential_to_delivery_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_credential_to_delivery_invocation_skill/SKILL.md) | **E3** 1→8 | — **NESTED** at send time — **RE-DRAWN**, held nowhere |

***Steps 13a and 13b are NESTED inside step 13's single still-open invocation, NOT sequenced after it.
Position 8 is entered EXACTLY ONCE.*** The `13a`/`13b` numbering is deliberate: a flat fifteen-step list
would read as fifteen entries and license the one misreading position 8 cannot survive.

**Member invocations: 8 of 8, EXACTLY ONCE each** — `1←E1 · 2←E1 · 3←E2 · 4←E6 · 5←E8 · 6←E7 · 7←E12 ·
8←E13`. **Producers restarted 0 · consumers double-invoked 0.** The three fan-ins (positions 3, 6, 8) are
**join-SHAPED, NOT join-BEHAVED**: their producers are **totally ordered among themselves**, the
wait-for-all is **discharged BY THE ORDER**, and the sole invoker at each is fixed by **STATIC
DESIGNATION** — sound because **no antichain of size 2 exists in this graph.** **What the fan-ins need is
PERSISTENCE, not concurrency**, and the persistence is the stages' own finalized files.

### the three waits — named apart, because collapsing them is the one way this becomes unrunnable

1. ***THE ONLY GENUINE BREAK IS THE WAIT UNTIL MEETING TIME*** — edge **E4**, between steps 2 and 3,
   **expressed as a FILE and never as a wait primitive.** Position 2 finalizes the durable run record before
   the run's first external act and **ends**; step 2 confirms it is closed and readable and **stops**; step
   3 re-draws the SDK credential at its own call time and enters position 3 **BY RESUME**. **Between them
   NOTHING is held** — no session, no timer, no poll, no scheduled wake, no secret, no run-state record.
   **The process may exit. The session may end.** On re-entry, step 0 and step 0.5 run again exactly as
   written and the dispatch resumes. ***Four seconds and four days are the same read.*** **A second
   invocation is NOT a design step** — it is only what happens when the meeting is days away, and this
   composite cannot tell the two apart because it never asks. **The interruption is of the run's lifetime,
   never a division of it.**
2. **THE TWO BACKGROUND-AND-NOTIFY WAITS**, inside positions 3 and 4: **launched ONCE, awaited BY
   COMPLETION NOTIFICATION, and read from the artifact the wait produced — *exit is the finalize*.** They
   are **waits INSIDE one run — not polls, not held calls, not re-invocations, and not a second entry into
   anything.** ***Holding either synchronously would kill the session on a long meeting, and no step here
   does.*** **Held calls 0 · polling loops 0 · scheduled wakes 0.**
3. **HUMAN APPROVAL is a QUESTION inside step 13's single unbroken frame** — `--show` → `--decide
   --reviewer "<name>"` → `--deliver`. **Not a workflow step, not a barrier, and not a break.** This
   composite's only contribution is that steps 11's and 12's records are **in the same pre-decision screen
   when it is asked.**

### what `sync` means here, and what it must never be read as

**`sync` = FINALIZE-THEN-READ: the producer's output is FINALIZED before the consumer reads it, and the
consumer proceeds only after that read.** ***It does NOT mean "hold a session open."*** Eleven of the
fifteen are discharged by a **durable file, re-opened**; **E1, E2 and E3 by RE-DRAW at the consumer's own
call time**, because their producer writes no file. ***No secret is written to disk to discharge a sync
guarantee, and no store exists here to make those three resemble the other twelve.***

### the two facts that stop being thrown away

- **The invitee list → step 13a (E5), and there only.** Read as **the recipient set**, address-keyed, from
  the durable run record on disk, **nested inside position 8's span at destination resolution.** ***No step
  of this composite asks anybody for an address*** — not the operator, not the reviewer, no prompt, no
  default. **The recipient set is NEVER re-elicited.** An unreadable record is a stop to report, never a
  licence to ask again. **And no step hands an invitee list to position 6**, which has nowhere to put one:
  its roster is a closed seven-key set, and `participants` is closed by that member's own rule — *only when
  the pipeline actually has them; never `unknown`, never an empty heading.*
- **The exclusion facts → steps 11 (E11) and 12 (E14) — TWO steps, and they are NOT merged.** Step 11
  carries the judgment's: which of the four named declines fired, the unroutable marks **with reasons that
  have content**, the ungroundable required fields, `dropped_claims[]` **each against the clause it
  failed**. Step 12 carries the composition record's: claims excluded from `sections`, `open_questions`,
  the four absences at **three states**, the two ungroundable prescribed acts left unfilled, each
  validation that **SUPPRESSED** and its ground, the consent and redaction state.
  ***Both are discharged only because steps 11 and 12 are ordered BEFORE step 13, and because step 13 puts
  their records in the SAME pre-decision screen as the member's own `--show`, before `--decide` — read AND
  SHOWN before the decision, not merely before the member is entered.*** **They travel as themselves, at
  their own grain, as readable paths on disk. No step summarizes them into a status line, a count or a
  reassurance. No member gained a flag. The gate is STRENGTHENED, never widened.**

## Usage

**ONE command. Invoke this skill once.** There is no second command, no `--resume` flag to pass, and no
mode to choose — **the entry procedure is identical every time.**

```text
# ONE invocation. It announces, probes, and dispatches.
#
# step 0    one whole-route flow statement (8 stages BY SKILL NAME)
#           + the five-question preview (all five, always, NO ANSWER REQUIRED)
#           + the entry point, as a VALUE.        <<< no green line, nothing written
# step 0.5  firstUnfinished = lowest position 1..8 whose OWN finalized output is unreadable
#                             (recomputed every entry, NEVER persisted, GRANTS NOTHING)
# dispatch  run a caller IFF position(its consumer) >= firstUnfinished
#
#   no record on disk -> firstUnfinished = 1 -> all 15 callers run, positions 1..8, ONE entry
#   a record on disk  -> resume at the first unfinished stage, same order, same guarantees
#
# The five questions are asked BY THE STAGE THAT NEEDS THEM, when it needs them.
# The bot display name is NEVER defaulted. Redaction and target audience are asked
# AFTER the meeting happened, by the stage that owns them, as its own BLOCKING questions.
#
# Nothing is sent until an IDENTIFIED, NAMED reviewer explicitly approves.
```

**The per-stage command surfaces belong to the members and are documented in their own sealed files.** This
composite invokes them; it does not re-document, wrap, shadow or replace them, and it adds no flag to any
of them.

**There is no execution layer and no `core/` here.** `core/` is settled at **DEPLOYMENT time**: it is not a
member, holds no position, is the endpoint of no edge, and **its absence is a VALUE, not a missing part.**
The members' own `core/` values (`MEETING_RUN_DIR`, `MEETING_CAPTURE_DIR`, the transcript out-dir, the
render stem directory) are theirs.

### WRITE NO SCRIPT. NOT EVEN A THROWAWAY ONE.

**This composite reads files. It does not write a program to read them.** Open the file, take what is
needed, move on — there is no counting, no aggregating, no summarising, and therefore nothing a script
could be for.

Everything this composite legitimately reads is a plain read of one file:

- **the resume probe** — whether a position's own finalized output is readable, and the step recorded
  inside the run record;
- **the invitee list**, out of the run record `meeting_open_and_invite` (통합 스킬 2a) finalized;
- **the exclusion facts**, out of the judgment document and the composition record.

**Not one of those needs a program.** So:

> **IF A SCRIPT SEEMS NECESSARY, THE COMPOSITE HAS STARTED DOING SOMETHING THAT IS NOT ITS WORK.** The
> script is not the fault — it is the symptom. Stop and ask what is being computed, because the answer
> is always that a member already computed it and already said so.

Observed in a real run: a throwaway script was written to open the sealed transcript artifact, and the
composite then reported its unit count, its engine attribution, its speaker-attribution state and its
evidence ceiling — **every one of which `transcribe_captured_audio` (통합 스킬 3) had already stated in
that same artifact.** Two accounts of one object, and nothing to arbitrate between them if they ever
diverge. **The stage that made a thing is the one that says what it is.** Name the file being handed
over and let its author speak.

Nothing about this narrows what may be read. It removes only the machinery, and with it the temptation
the machinery carries.

## Reporting

- **Stages are named by SKILL NAME.** `통합 스킬 N` may follow a name in parentheses; **it never stands
  alone.**
- **The whole-route flow statement is made ONCE per run**, at step 0 — replacing the eight per-stage
  statements.
- **The entry point is reported as a VALUE**, in the same sentence shape whatever it is. **Never as
  "resuming because the meeting was days away."**
- **An unreadable input is reported as one honest line naming what would unblock it, and is a STOP TO
  REPORT — never a new gate, never a licence to re-elicit.**
- **Nothing this composite reports is a permission.** It emits no readiness statement and no preflight
  result of its own.

## Boundary

- **It performs NONE of the stages' work.** All 15 steps are uses of callers; not one records, joins,
  transcribes, judges, composes, renders or sends.
- **It STORES NOTHING of its own and has NO `core/`.** No run-state record, no store, no cache, no marker.
  **Files written by this composite: 0.**
- **It owns no run-state.** Nobody on the route owns the run's live control state, and **no step, context or
  store was created to own it.** Progress is **READ** from what the stages already wrote.
- **It modifies no member.** All eight are invoked **UNCHANGED**, each exactly once, and none was given a
  sync or async parameter.
- **It adds no gate.** **Stops inserted 0 · stops removed 0 · QUESTIONs converted to BLOCKs 0.**
- **It swallows no preflight.** Positions 2, 3, 4, 7 and 8 run their own preflights inside themselves.
- **It holds no secret across any span**, and creates no credential store.
- **It answers, defaults and front-loads no operator question.** **Questions answered by this composite: 0.
  The bot display name defaulted: 0.**
- **It creates no path from draft to any channel that bypasses the delivery gate.** The gate stays
  **DEFAULT-CLOSED**; ***absence of a rejection is never approval.***
- **Membership is CLOSED — eight members, no ninth.** MEETING_REPORT_JOB_STATE,
  DELIVERY_FAILURE_RETURN_PATH, ZOOM_SECURITY_CONSENT_POLICY, MEETING_REPORT_SCHEMA and
  MEETING_REPORT_EVIDENCE_INDEX are **named NON-MEMBERS**: none is a node, none is the endpoint of an edge,
  and none may become one.
- **It hands nothing forward.** `nextSkill` = `none`, `nextInput` = `none` — **VALUES, not missing parts.**

## Regression criteria this composite satisfies

**The last end-to-end run BLOCKED NOWHERE — every stop was a QUESTION, never a BLOCK — and that is still
true.**

| criterion | how it holds |
|---|---|
| **blocked nowhere; every stop a QUESTION** | **No gate is added at any of the 15 steps, nor at step 0, nor at step 0.5.** The only stops are the members' own, plus the honest *"this input is not readable"* report. |
| **no member's preflight is swallowed** | **Step 0 emits no green line at all**, and the probe **grants nothing.** *The stage that needs the thing keeps the right to refuse.* |
| **every member's refusals stay live** | the partial-coverage **decline** · the **SUPPRESSION — a suppression, not a warning** · the **whole-or-nothing draft read** · the **default-closed delivery gate.** All inside members invoked UNCHANGED. |
| **all five operator questions survive, per-stage** | Announced once at step 0, answered there **never**; asked at positions 3, 4, 6 and 8. **Answered 0 · defaulted 0 · front-loaded 0.** |
| **the bot display name is NEVER defaulted** | Asked immediately before the join. **Step 0 announces it and supplies no value**; an environment variable is not an answer. |
| **redaction and target audience are not front-loaded** | Neither can honestly be answered before the meeting happened; both are position 6's own **BLOCKING** questions. |
| **NOTHING IS SENT WITHOUT AN EXPLICIT APPROVAL FROM A NAMED REVIEWER** | Step 13 is the **sole** entry to position 8 and enters it **once**, with steps 11 and 12's records in the same pre-decision screen, the preflight-stop live and the gate **default-closed**. |
| **the recipient set is NEVER re-elicited** | Step 13a reads it from disk and **only** reads it. **No step prompts for an address.** |
| **stores nothing of its own; no `core/`** | **Files written 0 · run-state records 0 · stores 0 · `core/` 0.** |
| **ONE command; resume from disk; a second invocation is not a design step** | One entry procedure, evaluated identically every time. **Branches on immediate-vs-later 0 · steps existing in only one case 0.** |
| **the only genuine break is the wait until meeting time** | Expressed as **a file on E4**, with **nothing held across it.** |
| **background waits stay background** | Launched once, awaited by notification, read from the artifact. **Held calls 0.** |
| **performs none of the stages' work** | Every such act is inside a member invoked UNCHANGED. |

## Reported, not repaired

**Open findings inherited from the authoring chain, sealed as they stand. None was given a step, a caller, a
context or a `core/` to make it look handled, and no sealed file was edited.**

- **Position 1 leaves no durable trace** — it writes no file, so it is witnessed only through position 2's
  record. A process that died after position 1 re-enters at step 1 and establishes again: ***a re-attempt
  of one invocation that never completed, not a second invocation of a completed one.*** **No store was
  invented to make it witnessable.**
- **The credential injection is an environmental precondition of re-entry.** The run record cannot and must
  not carry it, and **no top-level check was added** — that would be a green line. The stage that needs the
  credential reports its absence as one line naming what would unblock it, with **SMTP BLOCKING and
  Telegram/Discord absent as NAMED GAPS that block nothing.**
- **The meeting's moment is the SCHEDULED moment**, read from the run record's `meeting.start_time` (the
  capture stage's `result.json` carries no timestamp of any kind). **The scheduled-versus-actual residual is
  left honest and never silently upgraded**; where the key is absent the caller carries nothing and the
  consumer **omits BOTH** date fields.
- **The draft roster diverges across the compose → render boundary** — seven keys handed over, six named in
  the consumer's preflight, with `meeting_datetime` the omitted one that its own naming code consumes.
  **The producer's SEVEN are handed over. Neither sealed file is edited.**
- **A produced value with no consumer** (the render stage's font-embedding state) and **an unowned report
  contract envelope** (MEETING_REPORT_SCHEMA, a named non-member) both remain open. **No reader was invented
  for either.**
- **Nobody owns the run's live control state**, and nothing here was created to own it.

## Links

- identity -> COMPOSITE
- producedBy -> composite_sealing_skill
- usesSkill -> composite_sealing_skill
- compositeEntity -> zoom_meeting_report_pipeline_composite.md
- workflow -> zoom_meeting_report_pipeline_workflow.md
- members ->
  [credential_access_foundation](_members/credential_access_foundation/SKILL.md),
  [meeting_open_and_invite](_members/meeting_open_and_invite/SKILL.md),
  [bot_join_and_capture](_members/bot_join_and_capture/SKILL.md),
  [transcribe_captured_audio](_members/transcribe_captured_audio/SKILL.md),
  [judge_transcript_purpose](_members/judge_transcript_purpose/SKILL.md),
  [compose_report_content](_members/compose_report_content/SKILL.md),
  [format_and_render_report](_members/format_and_render_report/SKILL.md),
  [approve_and_deliver_report](_members/approve_and_deliver_report/SKILL.md)
- edges ->
  [sync_edge_credential_to_meetingopen_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_credential_to_meetingopen_invocation_skill/SKILL.md),
  [sync_edge_credential_to_capture_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_credential_to_capture_invocation_skill/SKILL.md),
  [sync_edge_credential_to_delivery_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_credential_to_delivery_invocation_skill/SKILL.md),
  [sync_edge_meetingopen_to_capture_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_meetingopen_to_capture_invocation_skill/SKILL.md),
  [sync_edge_meetingopen_to_delivery_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_meetingopen_to_delivery_invocation_skill/SKILL.md),
  [sync_edge_capture_to_transcript_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_capture_to_transcript_invocation_skill/SKILL.md),
  [sync_edge_capture_to_compose_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_capture_to_compose_invocation_skill/SKILL.md),
  [sync_edge_transcript_to_judgment_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_transcript_to_judgment_invocation_skill/SKILL.md),
  [sync_edge_transcript_to_compose_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_transcript_to_compose_invocation_skill/SKILL.md),
  [sync_edge_judgment_to_compose_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_judgment_to_compose_invocation_skill/SKILL.md),
  [sync_edge_judgment_to_delivery_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_judgment_to_delivery_invocation_skill/SKILL.md),
  [sync_edge_compose_to_render_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_compose_to_render_invocation_skill/SKILL.md),
  [sync_edge_compose_draft_to_delivery_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md),
  [sync_edge_compose_record_to_delivery_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_compose_record_to_delivery_invocation_skill/SKILL.md),
  [sync_edge_render_to_delivery_invocation_skill](_members/zoom_meeting_report_pipeline_skill/edges/sync_edge_render_to_delivery_invocation_skill/SKILL.md)
- async -> **NONE, BY RULING.** Zero independent groups; every member consumes an earlier member's output.
  **No async entity exists, none is owed, and none is linked** — *deliberately not written as a Markdown
  link, because there is no file to resolve to and a dangling link would misrepresent it as missing.*
- nextSkill: none
- nextInput: none

_Provenance links (identity / producedBy / usesSkill) are **PLAIN TEXT**, not Markdown links, per the vault
convention — they would otherwise dangle out of the package at deploy time. **`.claude` appears in no
Markdown link anywhere in this file.** **Named NON-MEMBERS — DELIVERY_FAILURE_RETURN_PATH,
ZOOM_SECURITY_CONSENT_POLICY, MEETING_REPORT_SCHEMA, MEETING_REPORT_JOB_STATE,
MEETING_REPORT_EVIDENCE_INDEX — are PLAIN TEXT for a sharper reason: a Markdown link to a non-member is
followed by the deployment closure walk and would land a non-member inside this package.** The **eight
member links ARE Markdown links, because the eight ARE members** and belong in this composite's closure;
the fifteen edge-caller links are in-package links under `edges/`. `compositeEntity` and `workflow` are the
only `_entity/` references carried as Markdown links, following the on-disk form of the vault's prior
sealed composites, whose `_entity/` links deployed cleanly because their targets do not end in `SKILL.md`
and are accounted for by residue class `_entity`._
