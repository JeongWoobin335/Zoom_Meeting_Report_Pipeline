---
name: MEETING_REPORT_JOB_STATE
description: "Hold one meeting-report run's durable per-run memory — a record keyed by run id and bound to a meeting reference, carrying the current stage, per-stage status and timestamps, produced-artifact REFERENCES, the review decision and delivery results — so the run can be resumed, retried without duplication, and answered for by a process that shares no continuity with the one that wrote it. Use when deciding what a pipeline run must write down to survive its own process, when a retry must know what the last attempt already did, or when judging whether a state record has quietly become an artifact store, an evidence index, an audit trail, or the state machine it merely structures. Records references and status only — never raw meeting content, never credentials; it does not control the run (that is MEETING_REPORT_PIPELINE_ORCHESTRATION) and does not define report content (that is MEETING_REPORT_SCHEMA)."
---

# MEETING_REPORT_JOB_STATE

The durable per-run **memory** of one meeting-report run: one record, keyed by a run id and bound to
a meeting reference, holding where the run is, what it produced *by reference*, what was decided and
what was delivered — **readable by a process that shares no continuity with the one that wrote it.**

This skill is the terminus of a derivation chain, not a file written from memory. Its capability is
the method's ten gates, applied in order.

## Use this when

- deciding what a pipeline run must **write down** in order to survive the process running it;
- a retry or resume must find out what the previous attempt already did;
- judging whether a state record has drifted into being an **artifact store**, an **evidence index**,
  an **audit trail**, or the **state machine** it merely structures;
- someone proposes to "simplify" a controller by keeping the run's progress inside the controller.

## The one thing to know first

**A memory is not an output.** Stage 3 gave this identity one inbound backbone edge —
B10
`MEETING_REPORT_PIPELINE_ORCHESTRATION -> MEETING_REPORT_JOB_STATE`, predicate `produces` — and one
classified feedback edge back —
F1
`MEETING_REPORT_JOB_STATE -> MEETING_REPORT_PIPELINE_ORCHESTRATION`, `updates`, *"durable state is
read back to drive/resume/audit the run"*.

**Nothing reads back its own output to learn what it did.** An output is written and forgotten by its
writer; a memory is written **and read back by that writer**, because the writer has forgotten. F1 is
why `produces` here means *emits*, not *returns* — and therefore why this is an identity rather than
a field of its neighbour.

## Procedure — the ten gates

1. **Open the memory before the run's first external act.** Create the record at B10, keyed by run
   id, bound to the meeting reference, before the run touches anything outside itself. *First because
   no later gate can repair its failure: a run whose memory starts after its first side effect has an
   unresumable window at its start.*
   → *check:* is there a durable, run-id-addressable record before the first external call?

2. **Write for the stranger; test it by killing the writer.** *"This process dies now — what is on
   disk, and could a fresh process decide the next move from it alone?"* Run the test **at write
   time**.
   → *check:* name the field a fresh process reads to decide. If the answer needs a sentence about
   what the last process intended, this fails.

3. **Record by reference; refuse content and credentials.** Pointers to the context artifact,
   judgments, drafts, final report. No raw meeting content, no transcripts, no credentials.
   → *check:* does any field grow with the meeting's length?

4. **Point without learning — the target-opening test.** For each field: **could this have been
   written without opening the target?** If not, the pointer has become an edge; remove it.
   → *Distinct from step 3 and constantly merged with it: step 3 is about SIZE, step 4 about
   RELATION.* A record can store a URL and never a transcript (passing 3) and still cache the
   transcript's language or segment count (failing 4).
   → *check:* per field, name the file that had to be opened to write it. Not this run's? It fails.

5. **Hold the answer to "was this already done?" where a reader consults it FIRST.** The gate is the
   position, not the field: read before acting it is a guard; read after failing it is a diagnostic.
   Same bytes.
   → *check:* does the retry path read this record before its first action, or after its first error?

6. **Record the state reached, never the transition that is legal.** The machine's legal moves are a
   type and are its own; this record is the instance — which move **this** run made.
   → *check:* does any field name a transition rather than a reached state?

7. **Record what the run did; never where a claim came from.** When the two blur, settle it with the
   arithmetic: this record exists at `SequenceOrder` 11, **before the run has any content**; the
   audit trail closes at 31, after the run's last act.
   → *check:* does any field describe a claim's origin rather than the run's position?

8. **Read the citation as grounding, not as contents.** `## Official Sources` names `ai_runs`,
   `generated_artifacts`, `artifact_evidence_links`. The first is this identity, the second its
   reference list — **the third belongs to `MEETING_REPORT_EVIDENCE_INDEX`, a Stage-2 MANUAL record
   whose scope Stage 2 deferred to a human.** A citation names what a shape was grounded in, never
   what the identity contains.
   → *check:* any field mapping a claim to its evidence? Then a MANUAL disposition has been decided
   from downstream, on a human's behalf.

9. **Carry every corpus shape as a dated entity.** Table names, state vocabularies, error classes,
   the minimal job record, the module list — each with its date and document, none as this record's
   schema. L28 stands: *concrete persistence, schema and retention must be realized in
   implementation.*
   → *check:* is any field list presented as a schema, or any table name as a table?

10. **Keep the loop; do not tidy it.** F1 is the mechanism, not a wrinkle. A design that removes the
    read-back has removed resumability and called it simplification.
    → *check:* does the controller read this record back to decide, or only write to it? **A record
    only ever written is not a memory. It is a log.**

## The finding this identity turns on: a reference is not an edge

This record **points at** the transcript artifact — its source lists it among the produced artifacts
it references (L17). And Stage 3, reasoning independently by edge arithmetic, **rejected the edge**:

> **R9** ·
> `MEETING_REPORT_JOB_STATE -> ZOOM_TRANSCRIPT_ARTIFACT` · **HardRejectEdge** · `NoEvidence` —
> *"no predicate holds between run state and the handoff format."*

Both true at once: **it points at the transcript artifact, and it has no relation to the transcript
artifact.** A reference is a fact about **where** a node is; a relation is a claim that two nodes do
something to each other. The pointer is inert by construction — that is what *"references, not
copies"* buys.

**This is where the rule bites hardest, and the numbers say why.** By reference, this is the most
connected node in the run: it points at the context artifact, the judgments, the drafts, the report,
the meeting, every destination. By relation, Stage 3 gave it **two** backbone edges — one in (B10),
one out (B11). **Reading its reference list as an edge list would give it an edge to nearly
everything the pipeline touches, and every one of those edges could be defended by pointing at a real
field.** R9 is the sealed instance of the refusal, and Stage 3 did not call it weak or redundant: *no
predicate holds.*

## Impersonators — observable tells, not intentions

*"Did not overstep"* is not observable. **A field that could not have been written without opening
something else is.**

| impersonator | tell | whose identity it took |
|---|---|---|
| the **artifact store** | a field that grows with the meeting's length | a copy of what it points at |
| the **evidence index** | a field mapping a claim to its supporting evidence | `MEETING_REPORT_EVIDENCE_INDEX` (**MANUAL**) |
| the **audit trail** | a field describing a *claim's* origin, not the *run's* position | `ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL` (order 31) |
| the **state machine** | a field naming a legal *transition*, not a state *reached* | `ZOOM_COLLECTION_WORKFLOW_STATE_MACHINE` (B11's target) |

**The second is the dangerous one, and for a reason the others do not share: this record's own
`## Official Sources` cites the table it would grow out of.** The breach needs no mistake — only
reading the record's own citation the way it is written. The other three are things this record might
*do*; **#2 is a thing its source note appears to invite.**

## Boundaries (each stated by its neighbour, from that neighbour's own side)

- **Not the controller** — *"it does not control the run (that is MEETING_REPORT_PIPELINE_ORCHESTRATION)"*
  (L28). Its note says the mirror image: *"records progress through MEETING_REPORT_JOB_STATE… is not
  the durable run-state record."* **Two notes, same day, different identities, each claiming exactly
  what the other disclaims — no overlap, no gap** — and Stage 2 reached the same line independently:
  *"control and state are already unbundled."*
- **Not the report content contract** — L28; that is `MEETING_REPORT_SCHEMA`.
- **Not the collection state machine** — B11 says this record **structures** it; a thing does not
  structure itself. Its nearest neighbour in the corpus is mvp_05's `Minimal Collection Job Record`,
  keyed by `collection_job_id`: **the collection step's memory of its own work.** The shapes rhyme
  because both are job records. **A step knows its own state; only the run's record holds the run's.**
- **Not the audit trail** — one word, two identities; separated by what each is a record *of*
  (process vs. content), and settled by the arithmetic above.
- **Not an evidence index; holds no credentials** — `MEETING_REPORT_EVIDENCE_INDEX` and
  `INTEGRATION_SECRET_MANAGEMENT` are Stage-2 MANUAL records with no identity in this registry.
  Named as boundaries, cited at their source notes, and not otherwise touched.

## Why this node exists at all

Its predecessor's sealed closure named four ways a controller can quietly overstep and judged **the
absorbed state** the dangerous one — *the run's progress answerable without reading the job state* —
dangerous *because it works*: observationally identical to a correct controller under every test that
does not kill the process, failing only on resume, **which only ever happens after something else has
already failed.**

**That impersonator is the non-existence of this identity.** So this record is not one node among
thirty-one: **its existence is the check on its predecessor's worst failure mode**, and the test for
that failure — *is there a record here a fresh process could read?* — is a question about this
identity, asked of the controller.

Which is why **"durable" is not an implementation adjective**: a controller holding its state in
memory satisfies every word of L8 except the first, and the first is the whole content. **The record
has to survive the thing that wrote it.**

## Derivation

`MEETING_REPORT_JOB_STATE` → DurablePerRunMemory → HoldTheRunOutsideTheRun → ReferenceNotRelation →
TenGateStateRecordDiscipline → MeetingReportJobStateSkill.

Chain (each stage derived by reading the one before it; this skill generated last):

1. `_identity/MEETING_REPORT_JOB_STATE.md`
2. `_goal/meeting_report_job_state_goal.md`
3. `_task/meeting_report_job_state_task.md`
4. `_knowledge/meeting_report_job_state_knowledge.md`
5. `_method/meeting_report_job_state_method.md`
6. this file — the terminal skill

Chain source: `zoom_identity_29_meeting_report_job_state_2026_07_15.md`
(`## Identity` L6-L9, `## Official Sources` L10-L13, `## Collected Facts` L14-L20,
`## Relevance` L21-L25, `## Boundary` L26-L28).

Entity sources, each a **dated** corpus document, none of them this record's schema:
`zoom_mvp_11_multimedia_context_artifact_schema_v1_2026_07_05.md` (the three table candidates) ·
`zoom_mvp_05_collection_workflow_2026_06_30.md` (the collection states, error classes, and the minimal collection job record) ·
`zoom_mvp_07_current_implementation_research_2026_07_01.md` (the `collection_jobs` module, the idempotency-key rule).

Neighbour notes, each stating this identity's boundary from its own side:
`zoom_identity_28_meeting_report_pipeline_orchestration_2026_07_15.md` ·
`zoom_identity_19_zoom_report_generation_2026_06_30.md` (the report workflow states, hedged in its own words).

Predecessor identity (sealed element 10, read-only):
`_identity/MEETING_REPORT_PIPELINE_ORCHESTRATION.md`.

Stage-3 structure this chain rests on, cited at the sections that record it:
B10 · B11 · R9 ·
F1.
