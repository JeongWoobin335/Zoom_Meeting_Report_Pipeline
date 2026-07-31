---
name: EDUCATION_MATERIAL_SCHEMA
description: "Fix the VERSIONED TARGET SHAPE a teaching artifact drawn from ONE meeting must take -- a lesson/module handout, one of the six purpose-specific outputs the classifier routes to, built ONLY from meeting evidence and human-reviewed before it reaches external learners. Bound the span by line number first (mvp_12 L105-L132 `### Education material`; fields L114-L125): mvp_12 is a SHARED 307-line document that also defines node 23's classifier (`pc_`) and the sibling schema node 26, and the token `education_material` appears at L78/L205 as a classifier SAMPLE ranking where it was DEMOTED -- read the section, not the token. Bind the inputs the operand carries, never the ids the incoming edge is labelled with: the Purpose-Specific Generation Contract (L211-L219) binds a `selected purpose` (`education_material`, from the classifier `pc_`), a `context artifact` (`ctx_`) and an `evidence unit subset` (`ev_`) -- while edge B25 and Stage-3 label this schema `structured off the report contract` (node 24) whose ids `rpt_`/`meeting_report.v1`/`jset_` occur 0 times in this node's span. State the discrepancy beside the binding; resolve neither by deleting the other; never re-order the chain -- the order 24->25 can be right while the reason written on it is wrong, two claims. Emit the ten Required fields as ONE welded shape (title, target audience, learning objectives, prerequisite knowledge, modules, key concepts, examples, practice questions, source evidence map, uncertainty/review notes): the teaching half may be generated, the grounding half may not. Require an evidence link for every taught fact (Evidence Link Shape L256-L266; Prompting Rules L270-L274): teaching STRUCTURE may be generated but factual CONTENT must stay grounded -- a claim with no evidence unit is moved to `unsupported_claims` and EXCLUDED, not shipped. Enforce the choose/block gate (L107-L132): blocked when the meeting only decides without teaching, when required visual evidence is unavailable, or when the AI would need to invent examples/policy/product behavior not in evidence. Gate external release on human review (L280). Keep the neighbour honest: `sequenceNext` to node 26 backs NO edge (R2 DirectionAmbiguous) -- nodes 25 and 26 are PARALLEL siblings both forked from node 24; the real forward relation is `precedes ZOOM_REPORT_GENERATION` (27, B27). Use whenever a pipeline must turn one meeting into a grounded, reviewable lesson/module handout. Central refusal: a schema guarantees GROUNDING, TRACEABILITY and REVIEW -- never TRUTH; it can force every taught fact to point at meeting evidence but can never certify the meeting was right. Not the classifier (23), not the report contract (24), not the sibling draft schema (26), not the generation (27), not a delivered handout."
---

# EDUCATION_MATERIAL_SCHEMA

Fix the **versioned target shape** a teaching artifact drawn from one meeting must take — a lesson/module
handout, one of the six purpose-specific outputs the classifier routes to, **built only from meeting
evidence and human-reviewed before it reaches external learners.**

This node is not a lesson. It is the form every meeting-derived lesson is an instance of. Its value is
that a handout carries its learning objectives and modules AND a `source evidence map` binding each
taught fact back to the meeting evidence it came from — so a learner is taught only what the meeting
actually showed. **The node is the grounding discipline made a schema field.**

## The ordering rule

**Bind what the operand carries before honouring what an edge is labelled.**

The incoming edge B25 (and Stage-3's rationale) call this schema *"structured off the report contract"*
(node 24). This node's own generation contract binds a *selected purpose* from node 23's classifier plus
a context artifact and evidence units. A schema built from the label imports report fields a lesson does
not have; a schema built from the operand is a grounded lesson. **The disambiguation is not hygiene. It
is the work.**

## 1 — Bound by line number. Never by document, never by token.

- **primary:** mvp_12 **L105–L132** (`### Education material`), unit hash
  `9137bd52c81ba14a3e4355af0dad38a0`; fields **L114–L125**.
- **contract:** Generation Contract **L209–L231**, Envelope **L233–L254**, Evidence Link Shape
  **L256–L266**, Prompting Rules **L268–L274**, Human Review Rules **L276–L284**.

**mvp_12 is SHARED** — it also defines node 23's classifier (`pc_`) and the sibling schema node 26. The
token `education_material` appears at **L78** (`rejected_purposes` example) and **L205**
(`not_recommended` example): classifier SAMPLE rankings where the purpose was DEMOTED, carrying zero of
this schema's fields.

> **Test:** if you are about to copy fields from a `rejected_purposes` block because it said
> `education_material`, you read the token. This schema is the `### Education material` decision rule,
> L105–L132.

## 2 — Bind the inputs the operand carries. State the edge's claim beside it. Resolve neither.

**Bind** (Generation Contract, L211–L219):

| input | prefix / form | owner | line |
|---|---|---|---|
| selected purpose | `education_material` value | node **23** (`pc_`) | L65, L211 |
| context artifact | `ctx_` | context builder | L66, L212 |
| evidence unit subset | `ev_` | node **18** | L72, L213 |

**State beside it:** edge **B25** and Stage-3 are labelled *"this schema is structured off the report
contract, from node 24."*

**Write all rows:**

| probe | result |
|---|---:|
| `rpt_` (node 24's report-id) in this node's span (mvp_12, 307 lines) | **0** |
| `meeting_report` / `meeting_report.v1` (node 24's version literal) | **0** |
| `jset_` (the id node 24 binds) | **0** |
| `pc_` (node 23's classifier id) in this node's span | **present — L65, L241** |
| `ctx_` / `ev_` (this schema's actual inputs) | **present — L66/L240, L72/L262** |

**Do not pick one and proceed.** Built from the operand, the schema binds `pc_` + `ctx_` + `ev_` and
fills its own ten fields; built from B25's label, it imports `meeting_report.v1` fields a lesson has no
use for. **The selected purpose travels node 23 → node 25 (the classifier picks `education_material`, the
generator fills THIS shape); the report contract (node 24) is a sibling output, not this node's base.
What the edge is labelled and what crosses in are two claims.**

**Never re-order the chain.** 24 → 25 is Stage-3's sealed linearization — it threads the two forked
target schemas after their common branch point — and is defensible. **What fails is the reason written on
the edge, not its position.**

## 3 — Emit the ten Required fields as one welded shape.

`title`, `target_audience`, `learning_objectives`, `prerequisite_knowledge`, `modules`, `key_concepts`,
`examples`, `practice_questions`, `source_evidence_map`, `uncertainty_review_notes` (L114–L125).

The first eight are TEACHING structure, the ninth is GROUNDING, the tenth is CANDOUR. **They are one
shape. A lesson without a `source_evidence_map` is not an instance of this schema.**

## 4 — Require grounding for every taught fact. Every claim.

Apply the Evidence Link Shape (L256–L266) to `key_concepts`, `examples`, and factual `modules`:
`claim_id`, `section_id`, `evidence_unit_ids` (`ev_`), `support_type`
(`direct|contextual|visual_support|chat_support|derived`), `confidence`.

Enforce the prompting rules (L270–L274): use ONLY the context artifact and evidence units; **do not
invent facts, requirements, training content, or implementation details**; teaching STRUCTURE may be
generated, factual CONTENT must be grounded.

**A claim whose `evidence_unit_ids` is empty is moved to `unsupported_claims` and excluded from
`sections` — not warned.** A fact this schema will teach is a fact that points at a meeting evidence unit.

## 5 — Enforce the choose/block gate and the review gate.

| rule | line | reject / route when |
|---|---|---|
| choose | **L107–L112** | (produce only when) the meeting explains a concept, has Q&A clarification, has visual evidence for a process/UI, or teaching-like transcript language |
| block / review | **L127–L132** | decisions-only meeting with no teaching content; required visual evidence unavailable; **the AI would need to invent examples, policy, or product behavior not in evidence** |
| external human review | **L280** | audience is external — release blocked until human review (also low-confidence, partial coverage, sub-`0.75` inference) |

**These are the schema's rules, not the generator's manners.** The delivery layer inherits a constraint;
it does not invent one.

## 6 — Keep the neighbour honest.

`sequenceNext` → `DEVELOPMENT_DRAFT_SCHEMA` (26) backs **no backbone edge** (R2, DirectionAmbiguous).
Nodes 25 and 26 are PARALLEL SIBLINGS, both forked from node 24. **This node's real forward relation is
`precedes ZOOM_REPORT_GENERATION` (27, B27)** — both target schemas join at generation. **Do not read the
linear neighbour 26 as an edge.**

## 7 — The end-to-end test. The only step that produces a fact.

Take one filled education artifact and follow it:

1. does every claim-bearing teaching unit resolve through `source_evidence_map` / `evidence_links` to a
   real `ev_` evidence unit — and is every ungrounded claim in `unsupported_claims`, not `sections`?
2. did the choose/block gate reject a decisions-only meeting and a case needing absent visual evidence?
3. does `review_requirements` block external delivery until human review, and are the bound inputs the
   *selected purpose* + `ctx_` + `ev_` the contract names — not an `rpt_` the label implies?

**All three answer ⇒ an evidence-answerable lesson. Any silent ⇒ a shape that reads like a lesson and
teaches ungrounded content.**

> **Steps 1–6 produce a document. Step 7 is the only one that produces a fact.** An education schema's
> failure mode is a shape that validates: a well-formed `example` with an empty `evidence_unit_ids`, a
> module the meeting never supported, an external handout shipped without the review flag. No field check
> catches it. **Run the test against the evidence links, the block gate, and the review flag, not the
> field list.**

## What this is not

- **not the classifier** — `OUTPUT_PURPOSE_CLASSIFICATION`
  (23) selects the `education_material` purpose (emits `pc_`); this node is the shape it is filled into;
- **not the report contract** — `MEETING_REPORT_SCHEMA` (24)
  is `meeting_report.v1`, a different output shape; this node shares none of its fields and is not derived
  from it — they are sibling outputs;
- **not the sibling draft schema** — `DEVELOPMENT_DRAFT_SCHEMA` (26) is the parallel development-draft
  shape; nodes 25 and 26 are siblings forked from 24, joining at 27;
- **not the generation** — `ZOOM_REPORT_GENERATION` (27, this node's real `precedes` target) fills the
  chosen shape; this fixes it;
- **not a delivered or rendered handout** — this is the field set and the grounding/gate rules, not a
  produced lesson, delivery, or storage record.

## Central refusal

**A schema guarantees GROUNDING, TRACEABILITY and REVIEW — never TRUTH.**

This node can force every taught fact to point at a meeting evidence unit, exclude every claim it cannot
ground, and gate every external release behind a human. **It cannot certify that the meeting itself was a
correct account of the world.** The evidence it teaches from was grounded, not proven.

> **So never ask of a lesson "is it right?" — ask "is every taught fact grounded in the meeting, is the
> ungrounded content excluded, and was an external release reviewed?"** A schema makes a lesson
> answerable to what the meeting showed. Correctness beyond the meeting is a claim no field in this shape
> can hold, and the schema does not pretend otherwise.

## Derivation

`EDUCATION_MATERIAL_SCHEMA` → `_goal/education_material_schema_goal.md`
→ `_task/education_material_schema_task.md`
→ `_knowledge/education_material_schema_knowledge.md`
→ `_method/education_material_schema_method.md`
→ this skill.

Identity: `_identity/EDUCATION_MATERIAL_SCHEMA.md`.
Stage-4 closure artifact:
`stage4_25_education_material_schema_concept_to_skill_closure_artifact.md`.
