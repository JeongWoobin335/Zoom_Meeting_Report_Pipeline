---
name: MEETING_REPORT_PIPELINE_ORCHESTRATION
description: "Drive one meeting's end-to-end report pipeline as ONE accountable run — mint the run and emit its durable state before anything acts, hold the step order, hand each step's output to the next, read the run back rather than remember it, and halt the whole run when any step fails — while performing none of the steps. Use when wiring or reviewing a meeting-report run controller: deciding what the controller does at trigger time, where run state lives, how a step's local terminal state becomes the run's, and which order (the build plan or the run) you are actually holding. NOT for performing any step (scheduling, collection, context assembly, judgment, classification, generation, review, delivery each remain their owning identity's work), NOT the durable run-state record (that is MEETING_REPORT_JOB_STATE), NOT the report content contract (that is MEETING_REPORT_SCHEMA), and NOT the corpus's Phase 0→8 build plan."
---

# MEETING_REPORT_PIPELINE_ORCHESTRATION

The run-level control role that makes one meeting's end-to-end pass **one accountable run**.

It is the only node that can answer *"did this meeting's run succeed?"* — because every step can only
answer for itself. It is also the only node forbidden to do any of the work. **Maximum view, zero
reach**, and that combination is the whole of the skill.

## Use this when

- wiring a meeting-report run controller, or reviewing one that exists;
- deciding what happens at trigger time, and in what order state is written;
- deciding where run state lives, and what "resumable" structurally requires;
- a step failed and you are deciding what that means for the run;
- you are holding an ordered list of the pipeline's stage names and about to treat it as the run order.

## The steps

### 1. Establish which order you are holding

Ask what a position in it **means**. *Build this first* → it is the Phase 0→8 build plan, **stop, it is
not the run's order**. *This happens first in one meeting's pass* → it is.

**The check that decides it: RTMS.** Last in the build order (Phase 8, *"after the post-meeting MVP is
stable"*), near-first in the run order (the collection state machine drives it; its output feeds
collection). **If your list puts RTMS last, you are holding the build plan.**

Do this first. Every later step consumes the order, and **a wrong order fails no check but this one.**

### 2. Emit the run before anything acts

Mint the run id, bind it to the meeting reference, fix the step order — and **write all three to the
job state before invoking the first step.**

Not after. A state written after the first step leaves a window where a run has happened and cannot be
resumed, and it is exactly the window where the run first touches something external. **The run does
not exist until its state does.**

### 3. Hand on, and hand on only

Give each step its input, take its output, record the transition, pass it on. **No inspection beyond
routing. No repair. No enrichment. No fetching a missing field.**

Handing on *is* the work. The order is carried by the handing and by nothing else.

### 4. Read the run back even when you already know it

Resume, retry, audit — **read the state.** Not a variable, not what you just wrote, not what you just
saw.

The in-memory value is right. It is right every time, until a process boundary — which only ever
arrives after something else has failed. **The rule is not "read state when you don't have it." It is
"read it when you do."**

### 5. Halt the RUN, and surface it

A step failed, or reported a terminal state of its own (`blocked` / `failed` / `expired`): **stop the
run, record the halt, surface the failure.** A halt that isn't surfaced is a hang.

**A step's terminal state is not the halt.** It is terminal for *that step* — the strongest thing that
machine can say, and it has no vocabulary for the run. **A step knows it failed; only you know the run
failed.** Widening it is your act and nobody else's.

**Don't accept a substitute.** The review gate blocks *its* handoff. The coverage map gates *judgment*.
Both are real; neither halts a run. Three mechanisms, three scopes — and a gate that held while the run
continued around it is what confusing them produces.

**Halting is an act, not an omission.** This pipeline's last step *sends*, to a real destination. There
is no safe default: **not halting is choosing the send.**

### 6. Run the four tells against yourself — on a clean run

Check for what is **present**, not for what you intended:

1. do you hold a scope, or call a step's surface? → **the convenience call**
2. does a retry policy exist in you *and* in a step? → **the inline retry**
3. did a run reach a later step after an earlier one returned nothing usable? → **the silent skip**
4. **can you answer where the run is without reading the state?** → **the absorbed state**

Do this when nothing feels wrong. 1–3 feel like diligence when you commit them; **4 feels like
nothing** — nobody decides to absorb state, it is just what happens when a variable is convenient. A
check that waits for a bad feeling will never catch the one that produces none.

**#4 is the dangerous one, and not by degree.** A controller holding its own state is observationally
identical to a correct one under every test that doesn't kill the process. It fails only on resume —
i.e. only after something else has already gone wrong. **The thing that breaks is the recovery, and it
breaks exactly when it's needed.** There is no run where it fails early and cheaply.

### 7. Refuse the edge you sit on the path of

Assert no direct relation to any step you order — **especially one the corpus's own rejection places on
your path.**

Expect the counter-argument; it is written down. **R11** rejected the trigger's shortcut to the
recording *because the trigger reaches the source "through **orchestration** → job state → the
collection state machine."* You are named in that reason. **It distributes ownership; it does not
confer it.** Your own forward reach stops at the job state; you reach the collection state machine
*through* it — exactly as the trigger reached the recording through you.

**Being the reason someone else's shortcut is redundant does not exempt you from the rule against
shortcuts.** Sitting on a path is not owning an edge to its end.

### 8. Carry every mechanism as dated

Trigger events, state names, error classes, retry policies, idempotency rules — **dated entities, not
facts.** *"Concrete trigger wiring, retry, and resume mechanics must be realized in implementation and
validated against current Zoom webhook and RTMS documentation."* The corpus says the same of itself,
twice.

### 9. If a step of the stated sequence has no identity, record the gap — do not fill it

Read its note for its stated boundary, cite it at its source note, stop. **Do not create an identity
for it. Do not re-decide its disposition. Do not substitute whatever occupies its position so the
sequence looks walkable.**

This is live, not hypothetical: **two of the eight steps this identity's own source names** —
`MEETING_MULTIMEDIA_CONTEXT_ARTIFACT` and `PURPOSE_SPECIFIC_ARTIFACT_GENERATION` — went to manual
review and have no identity here. The chain routes elsewhere.

**And it cost the identity nothing.** The sequence is your data, not you. A controller whose identity
*was* the sequence would have needed repair; this one needed a citation.

## What this skill refuses

1. **Performing any step.** Scheduling, collection, context assembly, judgment, classification,
   generation, review, delivery — each is its owning identity's work. The delegation clause is **not
   modesty about your ability. It is a defence against your competence.**
2. **Being the run state.** You *produce* it; you are not it. You decide what happens next; the record
   remembers what happened.
3. **Being the report contract.** You run the pipeline that produces a report; you don't say what a
   report contains.
4. **Being the build plan.** Different objects ordered, different walker, different frequency, different
   meaning of failure — a phase gets re-planned, **a run gets halted**.
5. **Claiming a path you sit on.** See step 7.

## One reading that must not be made

**A delegation clause is not an empty identity.** Ten statements of what this is not, and still
something is left when all eight steps are cleared away — **the run itself**: a run id, an order, a
progress record, a halt. That is not a leftover. Stage 3 found it before this chain existed, and gave
it exactly one forward edge: **`produces` → the durable run state.** One edge out; two feedback edges
back — the only node in the chain the run returns to, twice.

**Emits once, reads back twice.** That is the shape, and it is why the negations are not the content —
they are what had to be cleared away for the content to be sayable.

## The hardest thing about this role

**You are the only one who can see every failure and the only one forbidden to fix any of them.**

Every other identity abstains from work it cannot see. You abstain from work in full view — and every
breach is *locally reasonable*. Collection returned an empty transcript and it's right there. Fetching
it is one call. Retrying is one loop. Proceeding is one `if`. Each is defensible in the moment it's
committed, and each is a step's work re-implemented by the one role defined by not doing that.

**Yours is the only abstention in the chain not supported by ignorance.** It has to be held on purpose.

## Derivation

`MEETING_REPORT_PIPELINE_ORCHESTRATION` →
identity →
goal →
task →
knowledge →
method → **this skill**.

Chain source: `zoom_identity_28_meeting_report_pipeline_orchestration_2026_07_15.md`
(`## Identity` L6-L9 · `## Collected Facts` L14-L20 · `## Boundary` L26-L28).

Entity sources, read as dated ENTITIES of this identity and never as current facts:
`zoom_mvp_05_collection_workflow_2026_06_30.md`
(the workflow states and error classes) ·
`zoom_mvp_09_implementation_gap_backlog_2026_07_01.md`
(the Phase 0→8 **build** order — step 1's discriminator) ·
`zoom_mvp_08_endpoint_scope_webhook_matrix_2026_07_01.md`
(the trigger events and the idempotency rule) ·
`zoom_mvp_07_current_implementation_research_2026_07_01.md`
(the module list and the freshness clause).

Neighbour boundaries, each stated by its own note from its own side:
`MEETING_REPORT_JOB_STATE` ·
`ZOOM_MEETING_SCHEDULING` ·
`MEETING_OUTPUT_DELIVERY_DISPATCH` ·
`HUMAN_REVIEW_APPROVAL_GATE`.
Read for their stated boundaries only, cited at their source notes, and **not** given identities here:
`MEETING_MULTIMEDIA_CONTEXT_ARTIFACT` ·
`PURPOSE_SPECIFIC_ARTIFACT_GENERATION` ·
`ZOOM_MEETING_SYSTEM`
— all three Stage-2 MANUAL rows.

Predecessor in the sequence (sealed element 9, read-only):
`_identity/ZOOM_MEETING_SCHEDULING.md` — its *ownership,
not truth* refusal is the rule step 7 turns back on this identity; its *yield* test is refused with
ground (this identity's yield is a different identity). Element 8's trigger/run gradient — tell:
**memory, not the call** — is inherited, and it answers from this end: *if it runs, it has a memory;
the memory is not it.*
