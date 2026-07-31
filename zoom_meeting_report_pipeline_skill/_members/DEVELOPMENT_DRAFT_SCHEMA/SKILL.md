---
name: DEVELOPMENT_DRAFT_SCHEMA
description: "Fix the VERSIONED TARGET SHAPE a product/engineering draft drawn from ONE meeting must take -- a PRD/spec/design draft, one of the six purpose-specific outputs the classifier routes to, built ONLY from meeting evidence, that separates what the meeting STATED from what it only IMPLIED and lists every unresolved item as an OPEN QUESTION, human-reviewed whenever it may become an implementation spec. Bound the span by line number first (mvp_12 L133-L159 `### Development draft`; fields L142-L153): mvp_12 is a SHARED 307-line document that also defines node 23's classifier (`pc_`) and the sibling schema node 25, and the token `development_draft` appears at L69 (selected purpose), L203 (primary), L238 (enum) and L295 (module) -- read the section, not the token. Bind the inputs the operand carries, never the ids the incoming edge is labelled with: the Purpose-Specific Generation Contract (L211-L219) binds a `selected purpose` (`development_draft`, from the classifier `pc_` -- and in this document's own classifier example, L69, development_draft is the SELECTED purpose at confidence 0.86), a `context artifact` (`ctx_`) and an `evidence unit subset` (`ev_`) -- while the incoming fork edge B26 and Stage-3 label this schema `structured off the report contract` (node 24) whose ids `rpt_`/`meeting_report.v1`/`jset_` occur 0 times in this node's span. State the discrepancy beside the binding; resolve neither by deleting the other; never re-order the chain -- the order can be right while the reason written on it is wrong, two claims. Emit the twelve Required fields as ONE welded shape (title, problem statement, goals, non-goals, requirements, proposed approach, API/data model notes, UI/UX notes, risks, open questions, acceptance criteria, evidence map): the specification half may be drafted, the grounding half may not, and the unresolved half must stay open. Separate STATED from IMPLIED (L273): unresolved items go to `open_questions`, never finalized decisions; an implied requirement is never written as stated. Require an evidence link for every stated requirement (Evidence Link Shape L256-L266; Prompting Rules L270-L274) -- a claim with no evidence unit is moved to `unsupported_claims` and EXCLUDED. Enforce the choose/block gate (L135-L138 / L155-L159): blocked when requirements are mostly implied rather than stated, when decisions conflict, or when the output would look like a final spec without enough evidence. Gate promotion-to-spec on human review (L281). Keep the neighbour honest: `sequencePrevious` to node 25 backs NO edge (R2 DirectionAmbiguous) -- nodes 25 and 26 are PARALLEL siblings both forked from node 24; the real incoming relation is `follows MEETING_REPORT_SCHEMA` (24, B26) and the real forward relation is `precedes ZOOM_REPORT_GENERATION` (27, B28). Use whenever a pipeline must turn one meeting into a grounded, honestly-unresolved PRD/spec/design draft. Central refusal: a schema guarantees GROUNDING, the STATED/IMPLIED boundary, TRACEABILITY and REVIEW -- never CORRECTNESS; it can force every stated requirement to point at meeting evidence and keep unresolved matters open, but can never certify the design will work. Not the classifier (23), not the report contract (24), not the sibling education schema (25), not the generation (27), not a delivered spec."
---

# DEVELOPMENT_DRAFT_SCHEMA

Fix the **versioned target shape** a product/engineering draft drawn from one meeting must take — a
PRD/spec/design draft, one of the six purpose-specific outputs the classifier routes to, **built only
from meeting evidence, that separates what the meeting STATED from what it only IMPLIED and is
human-reviewed before it may become an implementation spec.**

This node is not a spec. It is the form every meeting-derived draft is an instance of. Its value is that a
draft carries its requirements and proposed approach AND an `evidence_map` binding each stated requirement
back to the meeting evidence it came from, AND an `open_questions` field that keeps unresolved matters
from hardening into decisions the meeting never made — so a reader can tell what the meeting decided from
what it only gestured at. **The node is the STATED-vs-IMPLIED discipline made a schema.**

## The ordering rule

**Bind what the operand carries before honouring what an edge is labelled — and never promote an implied
requirement into a stated one.**

The incoming fork edge B26 (and Stage-3's rationale) call this schema *"structured off the report
contract"* (node 24). This node's own generation contract binds a *selected purpose* from node 23's
classifier plus a context artifact and evidence units. A schema built from the label imports report fields
a PRD does not have; a schema built from the operand is a grounded draft. And a draft that writes an
inferred requirement as a stated one manufactures a decision the meeting never made. **The disambiguation
is not hygiene. It is the work.**

## 1 — Bound by line number. Never by document, never by token.

- **primary:** mvp_12 **L133–L159** (`### Development draft`), unit hash
  `e747a7be3a0a619b74428dad4a4792bb`; fields **L142–L153**.
- **contract:** Generation Contract **L209–L231**, Envelope **L233–L254**, Evidence Link Shape
  **L256–L266**, Prompting Rules **L268–L274** (dev-draft rule **L273**), Human Review Rules
  **L276–L284** (dev-draft rule **L281**).

**mvp_12 is SHARED** — it also defines node 23's classifier (`pc_`) and the sibling schema node 25. The
token `development_draft` appears at **L69** (`selected_purposes`), **L203** (`primary`), **L238** (the
`artifact_type` enum) and **L295** (`artifact_generator_development_draft` module): a classifier
selection, a config value, an enum member and a module name, carrying zero of this schema's fields.

> **Test:** if you are about to copy fields from a `selected_purposes` block or an enum because it said
> `development_draft`, you read the token. This schema is the `### Development draft` decision rule,
> L133–L159.

## 2 — Bind the inputs the operand carries. State the edge's claim beside it. Resolve neither.

**Bind** (Generation Contract, L211–L219):

| input | prefix / form | owner | line |
|---|---|---|---|
| selected purpose | `development_draft` value | node **23** (`pc_`) | L65, L211 |
| context artifact | `ctx_` | context builder | L66, L212 |
| evidence unit subset | `ev_` | node **18** | L72, L213 |

**State beside it:** the incoming fork edge **B26** and Stage-3 are labelled *"this schema is structured
off the report contract, from node 24."*

**Write all rows:**

| probe | result |
|---|---:|
| `rpt_` (node 24's report-id) in this node's span (mvp_12, 307 lines) | **0** |
| `meeting_report` / `meeting_report.v1` (node 24's version literal) | **0** |
| `jset_` (the id node 24 binds) | **0** |
| `pc_` (node 23's classifier id) in this node's span | **present — L65, L241** |
| `ctx_` / `ev_` (this schema's actual inputs) | **present — L66/L240, L72/L262** |
| `development_draft` SELECTED in the document's own classifier example | **L69, confidence 0.86** |

**Do not pick one and proceed.** Built from the operand, the schema binds `pc_` + `ctx_` + `ev_` and fills
its own twelve fields; built from B26's label, it imports `meeting_report.v1` fields a PRD has no use for.
**The selected purpose travels node 23 → node 26 (the classifier picks `development_draft` — literally, in
this document's worked example — the generator fills THIS shape); the report contract (node 24) is a
sibling output, not this node's base. What the edge is labelled and what crosses in are two claims.**

**Never re-order the chain.** Node 24 forks to both target schemas (B25 to 25, B26 to this node), then
Stage-3 linearizes them 24→25→26→27 — a defensible arrangement. **What fails is the reason written on the
edge, not its position.**

## 3 — Emit the twelve Required fields as one welded shape.

`title`, `problem_statement`, `goals`, `non_goals`, `requirements`, `proposed_approach`,
`api_data_model_notes`, `ui_ux_notes`, `risks`, `open_questions`, `acceptance_criteria`, `evidence_map`
(L142–L153).

The specification fields are DRAFTABLE, `evidence_map` is GROUNDING, `open_questions` is CANDOUR, `risks`
is the risk structure. **They are one shape. A draft without an `evidence_map`, or one that empties its
`open_questions` by promoting them to decisions, is not an instance of this schema.**

## 4 — Separate STATED from IMPLIED. Route the unresolved to open questions.

Apply the dev-draft prompting rule (**L273**): *"unresolved items must be listed as open questions, not
finalized decisions."* An implied requirement (inferred, not stated in the meeting) is never written into
`requirements` as stated — it is evidenced from a real stated source or moved to `open_questions`.

## 5 — Require grounding for every stated claim. Every one.

Apply the Evidence Link Shape (L256–L266) to `requirements`, `proposed_approach`, and decisions:
`claim_id`, `section_id`, `evidence_unit_ids` (`ev_`), `support_type`
(`direct|contextual|visual_support|chat_support|derived`), `confidence`.

Enforce the prompting rules (L270–L274): use ONLY the context artifact and evidence units; **do not invent
facts, requirements, or implementation details.**

**A stated requirement whose `evidence_unit_ids` is empty is moved to `unsupported_claims` and excluded
from `sections` — not warned.** A requirement this schema will state is a requirement that points at a
meeting evidence unit.

## 6 — Enforce the choose/block gate and the review gate.

| rule | line | reject / route when |
|---|---|---|
| choose | **L135–L138** | (produce only when) the meeting discusses requirements, implementation, API/architecture, product/UX, roadmap or backlog, with enough evidence units |
| block / review | **L155–L159** | **requirements are mostly implied rather than stated** (L157); there are conflicting decisions (L158); the output would look like a final technical spec without enough evidence (L159) |
| promotion-to-spec human review | **L281** | the draft may become an implementation spec — release blocked until human review (also low-confidence, partial coverage, sub-`0.75` inference) |

**These are the schema's rules, not the generator's manners.** The delivery layer inherits a constraint;
it does not invent one.

## 7 — Keep the neighbour honest.

`sequencePrevious` → `EDUCATION_MATERIAL_SCHEMA` (25) backs **no backbone edge** (R2, DirectionAmbiguous).
Nodes 25 and 26 are PARALLEL SIBLINGS, both forked from node 24. **This node's real incoming relation is
`follows MEETING_REPORT_SCHEMA` (24, B26); its real forward relation is `precedes ZOOM_REPORT_GENERATION`
(27, B28)** — both target schemas join at generation. **Do not read the linear neighbour 25 as an edge.**
Its `sequenceNext` (27), by contrast, DOES coincide with the real edge B28 — the two pointers are read
separately, not by one rule. (This node's R2 non-relation is the MIRROR of node 25's, which fell on its
`sequenceNext`; here it falls on `sequencePrevious`.)

## 8 — The end-to-end test. The only step that produces a fact.

Take one filled development draft and follow it:

1. does every stated requirement and every decision in `proposed_approach` resolve through `evidence_map`
   / `evidence_links` to a real `ev_` evidence unit — and is every ungrounded claim in `unsupported_claims`,
   not `sections`?
2. is every matter the meeting left unresolved in `open_questions` — and did the block gate reject a draft
   whose requirements were only implied or whose decisions conflicted?
3. does `review_requirements` block release-as-spec until human review, and are the bound inputs the
   *selected purpose* + `ctx_` + `ev_` the contract names — not an `rpt_` the label implies?

**All three answer ⇒ an evidence-answerable, honestly-unresolved draft. Any silent ⇒ a shape that reads
like a spec and states requirements the meeting only implied.**

> **Steps 1–7 produce a document. Step 8 is the only one that produces a fact.** A development schema's
> failure mode is a shape that validates: a well-formed `requirement` with an empty `evidence_unit_ids`,
> an implied constraint written as a stated decision, a draft promoted toward a spec without the review
> flag. No field check catches it. **Run the test against the evidence links, the open-questions routing,
> the block gate, and the review flag, not the field list.**

## What this is not

- **not the classifier** — `OUTPUT_PURPOSE_CLASSIFICATION`
  (23) selects the `development_draft` purpose (emits `pc_`); this node is the shape it is filled into;
- **not the report contract** — `MEETING_REPORT_SCHEMA` (24)
  is `meeting_report.v1`, a different output shape; this node shares none of its fields and is not derived
  from it — they are sibling outputs;
- **not the sibling education schema** — `EDUCATION_MATERIAL_SCHEMA` (25) is the parallel lesson/handout
  shape; nodes 25 and 26 are siblings forked from 24, joining at 27;
- **not the generation** — `ZOOM_REPORT_GENERATION` (27, this node's real `precedes` target) fills the
  chosen shape; this fixes it;
- **not a delivered or rendered spec** — this is the field set and the grounding/gate rules, not a
  produced PRD, delivery, or storage record.

## Central refusal

**A schema guarantees GROUNDING, the STATED/IMPLIED boundary, TRACEABILITY and REVIEW — never
CORRECTNESS.**

This node can force every stated requirement to point at a meeting evidence unit, keep every unresolved
matter in `open_questions`, exclude every claim it cannot ground, and gate every promotion toward a spec
behind a human. **It cannot certify that the design will work or that the requirements are the right
ones.** The evidence it drafts from was grounded, not proven.

> **So never ask of a draft "is it right?" — ask "is every stated requirement grounded in the meeting, is
> every unresolved matter an open question, is the ungrounded content excluded, and was a promotion toward
> a spec reviewed?"** A schema makes a draft answerable to what the meeting showed. Correctness beyond the
> meeting is a claim no field in this shape can hold, and the schema does not pretend otherwise.

## Derivation

`DEVELOPMENT_DRAFT_SCHEMA` → `_goal/development_draft_schema_goal.md`
→ `_task/development_draft_schema_task.md`
→ `_knowledge/development_draft_schema_knowledge.md`
→ `_method/development_draft_schema_method.md`
→ this skill.

Identity: `_identity/DEVELOPMENT_DRAFT_SCHEMA.md`.
Stage-4 closure artifact:
`stage4_26_development_draft_schema_concept_to_skill_closure_artifact.md`.
