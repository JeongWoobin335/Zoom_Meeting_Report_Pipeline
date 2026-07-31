---
name: ZOOM_COLLECTION_WORKFLOW_STATE_MACHINE
description: "Separate a collection-workflow state machine's IDENTITY from the dated enumeration that carries it, then check the separated graph for the invariants that make collection idempotent, retryable and terminal-state-explicit — apply the dating test first, build the transition graph, close the name set and report every undefined target, prove the policy state has no bypass by in-degree rather than intent, confirm no state names a source, and confirm a refusal and a failure are different terminals. Use when a corpus describes collection workflow states and something must be settled about them — which states exist, whether consent can be bypassed, whether a terminal may be replayed, whether the run's state record and the machine are one thing — and the dated state list must not be mistaken for the concept. Reports each invariant as HOLDS or a named break; never enumerates the 'correct' states, never fills a missing one, never performs collection, never holds the attempt's state, never defines the webhook ingress."
---

# Zoom Collection Workflow State Machine

Use this skill when a corpus puts a collection-workflow state list in front of you and something has
to be **settled** about it: which states there really are, whether consent can be bypassed, whether a
terminal may be tried again, or whether the run's durable record and the machine are the same thing.

**The state list is not the concept.** The concept is the state set and the legal transitions that
govern ONE collection attempt — a **type**, saying what is possible, never what happened. The list in
your hand is one dated attempt to enumerate it. Every failure this skill exists to prevent begins by
confusing the two.

## The procedure

Run the tests in order. **The order is not decorative** — the level test is first because nothing
downstream is repairable without it.

### 1. Apply the dating test to every element, before trusting any of it

> **Could this be renamed tomorrow without the identity changing?**

**Yes ⇒ ENTITY** — tag it with its document and date, and hold it as dated material. **No ⇒ IDENTITY.**

`waiting_for_source` renames to `awaiting_source` and nothing moves — entity. *"An attempt occupies
exactly one state, and no path reaches a source without passing the policy state"* survives renaming
every state — identity.

Typically ENTITY: the state table, the error-class mapping, the job-record JSON, the job-step list,
the workflow sketches, the suggested module. Typically IDENTITY: one state at a time; closed legal
moves; no bypass to a source; source-neutral states; terminals whose replayability is explicit.

**Do not run steps 3–8 on material that failed step 1 without tagging it first** — an entity checked
as if it were the identity produces findings about the wrong object.

### 2. Read the level-marks off the document; don't judge by feel

Check three, and record which fire:

1. **Does the document state its own level?** (*"defines workflow states and operational rules, not
   production code"*)
2. **Does the enumeration close?** (compare defined rows against every name used)
3. **Is any referent carrying two names?**

All three firing is **confirmation of level**, not a verdict on quality. Step 1's answer stands however
many fire.

### 3. Build the graph before reading the prose

Convert the next-state cells into a directed edge set. Do not reason about the machine from the
description column. Steps 4–7 are **arithmetic on this edge set**, and arithmetic beats intent.

### 4. Close the name set; report every undefined target

Collect every state named **anywhere** — rows and targets. Subtract the rows. **Each remainder is a
legal move to nowhere.**

**Report them. Never fill them.** Supplying rows manufactures the enumeration from downstream and
settles by side effect what the dated corpus has not. And note what the finding proves: an identity
whose own legal moves lead to states it does not define would be **incoherent** — so the gap is
evidence that the table is an entity, confirming step 1 rather than indicting the source.

### 5. Check the bypass by in-degree, not by intent

For the first source-touching state, enumerate **every** row naming it as a next state. Walk back
until you reach the entry state. If each hop has exactly the policy-checked in-edge, **no path reaches
a source without passing policy** — and the "never collect without consent" rule is *unreachable*
rather than forbidden.

**One in-edge from anywhere else defeats every consent sentence in the document.** Count; do not read.
Check the resume path specifically: an attempt resuming directly at the collecting state is the
plausible-looking edge that voids the guarantee, and it is the path least exercised in testing.

### 6. Check source-neutrality, state by state

Does any state's name or meaning commit to ONE source path? It must not. One machine drives every
source arm; the source is a **field** of the attempt, never a state of it. A state that named its
source would force one machine per arm, kept in step by hand.

Do not read the rendered chain order as structure: parallel source paths are **linearization
neighbours, not relations**.

### 7. Check terminals pairwise for replayability

For each terminal decide: **not permitted**, or **not able**? Confirm they are **different states** —
not one state with a reason field. Cross-check the error mapping: a class handled *"do not retry"*
must not share a terminal with one handled *"retry with backoff"*.

**A refusal and a failure are both endings, and only one may be tried again.** Retrying an inability
is diligence; retrying a refusal is the "no collection without authorization" non-goal reached by
persistence. Collapsing them puts that difference where a replay mechanism has to remember to look.

### 8. Refuse the neighbour's question on your own operand's facts

When material from an adjacent, unsettled neighbour is in reach — especially when it is *about your
own subject* — refuse it with a fact from your own span, not by citing a prohibition.

The classic case: a webhook receiver's idempotency key, keyed on event fields. If the entry state can
be produced by **webhook or poll**, and a poll has no event, the key's ingredients do not exist on a
path the machine must serve. **The receiver deduplicates deliveries; the machine deduplicates
attempts** — two grains, two owners.

> **A first state that two mechanisms can produce is owned by neither.**

Leave the neighbour's real boundary question where it was sent. Do not settle it by side effect.

### 9. Keep the type/instance joint in its given direction

**Durable state structures the machine, not the reverse.** When tempted to say the machine "makes
collection idempotent", split the claim:

| claim | owner |
|---|---|
| terminal-state-explicit | **the machine, outright** |
| idempotent / retryable | the machine supplies the vocabulary + legal moves; the durable per-run record supplies where **this** attempt is |

**A type cannot be idempotent.** A retry that cannot read the instance is not a retry — it is a second
first attempt; and a retry that reads the instance but has no legal move defined for it is not a retry
either — it is a guess.

Watch the near-identical shape: a collection job record's `status` field draws its **values** from the
state set. **The type of a field is not the record that carries it.**

### 10. Report each result as HOLDS or a named break

Name the specific state, edge or row. **Never a general impression, never "close enough".** A break in
a state graph is not a nuance — it is a move an implementation may legally make into nowhere.

## What this skill does not do

- **Does not enumerate the "correct" states**, and does not fill an undefined target (step 4).
- **Does not perform collection**, call an API, or process source material.
- **Does not hold the attempt's state** — that is the durable per-run record's (step 9).
- **Does not define the webhook ingress**, and does not answer an unsettled neighbour's boundary
  question (step 8).
- **Does not generate a report.** The machine's terminal hands off to AI judgment and stops there.
- **Does not treat a corpus's gap or name-drift as an error to fix** — it is evidence of level
  (step 2).

## Worked instance (the source this skill was derived from)

Applied to `zoom_mvp_05_collection_workflow_2026_06_30.md` (`## Workflow States`, L34-L47):

| test | result |
|---|---|
| **1** dating test | table, error classes, JSON, job steps, sketches ⇒ **ENTITY**; set-ness, closed moves, no-bypass, source-neutrality, explicit terminals ⇒ **IDENTITY** |
| **2** level-marks | **3/3 fire** — L10 states the level; nine rows define, twelve names used; `ready_for_ai` (L43, L129) vs `ready_for_ai_judgment` (L86) |
| **3** graph built | 9 rows → directed edge set |
| **4** name set closed | **3 undefined targets: `ignored` (L38), `retry_wait` (L41), `needs_review` (L42)** — reported, not filled |
| **5** bypass | `collecting` ← `waiting_for_source` only (L40) ← `policy_checking` only (L39) ← `triggered` only (L38) ⇒ **HOLDS** — in-degree 1 at each hop |
| **6** source-neutrality | **HOLDS** — no state names a source; `collecting` = *"calling Zoom APIs **or** processing source material"* (L41) |
| **7** terminals | **HOLDS** — `blocked` *"terminal"* (L44) ← `policy_denied` *"do not retry"* (L121); `failed`/`expired` *"terminal or manual replay"* (L45-L46) ← `source_not_ready` *"retry with backoff"* (L116) |
| **8** neighbour refused | the receiver's event-keyed idempotency (L56) declined — `triggered` is entered by *"Webhook or poll"* (L38), and polling has its own section (L59-L73) |
| **9** joint kept | direction held: the durable record structures the machine |

## Derivation

This skill is the terminus of a chain, generated last, from the method — never written from memory:

ZOOM_COLLECTION_WORKFLOW_STATE_MACHINE
→ zoom_collection_workflow_state_machine_goal
→ zoom_collection_workflow_state_machine_task
→ zoom_collection_workflow_state_machine_knowledge
→ zoom_collection_workflow_state_machine_method
→ **this skill**.

Grounded in `zoom_mvp_05_collection_workflow_2026_06_30.md`
(the admitted span L34-L47, read whole) and
`zoom_mvp_07_current_implementation_research_2026_07_01.md`
(L140, L152 — the `collection_jobs` module and the concept's second, independent naming). Its
neighbours' boundaries are read from their own notes:
`zoom_identity_15_zoom_meeting_content_collection_2026_06_30.md`,
`zoom_identity_10_zoom_cloud_recording_2026_06_30.md`,
`zoom_identity_11_zoom_realtime_media_streams_2026_06_30.md`.
The type/instance joint is held against sealed element 11's real identity file,
`_identity/MEETING_REPORT_JOB_STATE.md` (read-only),
and its structural givens against the sealed Stage-3
relation edge table
(B11 · B12 · B13 · R1).
