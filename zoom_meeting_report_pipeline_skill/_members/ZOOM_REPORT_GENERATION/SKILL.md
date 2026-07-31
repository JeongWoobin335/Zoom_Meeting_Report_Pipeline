---
name: ZOOM_REPORT_GENERATION
description: "Assemble ONE meeting report artifact from a single meeting's validated inputs -- its collected content, transcript artifacts, and AI judgments -- against the classifier-SELECTED target schema, preserving the links back to every upstream artifact and validating the report before it counts. This is the FILLING step, the last in the local identity sequence, and the JOIN both purpose-specific target schemas define: it fills a shape, it does not fix one, classify one, or deliver one. Bound the span by line number first (zoom_identity_19 L6-L9 `## Identity`, L18-L24 `## Collected Facts`): this is a SINGLE-OWNER 33-line identity note that carries NO ids -- `art_`/`pc_`/`rpt_`/`ctx_`/`ev_` occur 0 times -- so bind the four inputs the operand names in PROSE (validated collected inputs, transcript artifacts, AI judgments, selected report schema), never a neighbour's envelope id. Element 26 predicted this node would bind `art_` (the generated-artifact envelope) or a schema field set; on this operand it binds NEITHER -- the `art_` envelope lives in mvp_12, which defines node 26, not this node. What a handoff predicts and what an operand binds are two claims. Assemble against the ONE classifier-selected schema (MEETING_REPORT_SCHEMA 24 / EDUCATION_MATERIAL_SCHEMA 25 / DEVELOPMENT_DRAFT_SCHEMA 26) -- one shape per report, never all at once. Preserve every upstream link AS you assemble (L28): every section resolves back to the meeting, transcript, collection, and AI-judgment artifact it came from; grounding is inherited from the judgment policy and carried, never dropped. Run six pre-report validations as production gates BEFORE the artifact counts (L21): source provenance, consent linkage, schema version, evidence references, confidence markers, redaction state -- a failure on any one suppresses the report, it does not flag it. Emit the report in an explicit `draft` workflow state (L22) and HAND it to human review (28, real `precedes` B29); produce NO file, notification, credential, delivery log, or storage config (`## Boundary` L31-L33) -- assembly ends, delivery is nodes 29/30. Keep the JOIN honest: this node `follows` TWO real incoming edges (EDUCATION_MATERIAL_SCHEMA 25 via B27 AND DEVELOPMENT_DRAFT_SCHEMA 26 via B28); `sequencePrevious` (26) IS a real relation (B28) but names only ONE of the two -- read BOTH edges. The join is disjunctive at runtime: two real static edges, one selected schema filled per report; a count is not the runtime fan-in. Use whenever a pipeline must assemble one meeting into a traceable, validated, review-bound report. Central refusal: generation guarantees ASSEMBLY, LINK-PRESERVATION, PRE-REPORT VALIDATION, and the HAND-OFF to review -- never that the report's CONTENT is TRUE; it carries the meeting's grounding forward, it does not verify the meeting. Not the classifier (23), not a target schema (24/25/26), not the review gate (28), not the delivery (29/30), not the audit trail (31)."
---

# ZOOM_REPORT_GENERATION

Assemble **one meeting report artifact** from a single meeting's validated inputs — its collected content,
its transcript artifacts, and its AI judgments — against the classifier-**selected** target schema,
**preserving the links back to every upstream artifact and validating the report before it counts.** This
is the last step in the local identity sequence and the JOIN both purpose-specific target schemas define.

This node is not a schema and not a report format. It is the ACT of FILLING the selected shape with
grounded content. Its value is that every report the pipeline emits was assembled from validated inputs,
carries an unbroken chain of links back to the meeting evidence it rests on, was checked before it counted
as a report, and stops at the assembly boundary rather than delivering itself. **The node is the
assemble-and-preserve-links discipline made a step.**

## The ordering rule

**Bind what the operand carries in prose before reaching for a neighbour's id — preserve links as you
assemble, not afterward — and validate before the artifact is a report.**

Element 26 predicted this node would bind `art_` (a generated-artifact envelope id) or a schema field set.
This node's own admitted source (zoom_identity_19) names its inputs in prose and uses no ids at all. A step
built from the predicted `art_` imports mvp_12's vocabulary onto a node whose source never uses it; a step
built from the operand assembles the four named inputs and is defined by what it must DO. **The
disambiguation here is DUTY-vs-ID, and it is the work.**

## 1 — Bound by line number. Never by document, never by token.

- **primary:** zoom_identity_19 **L6–L9** (`## Identity`), the assembly-boundary sentence at **L8**; unit
  hash `e732415f20952140ed096dd8b292aef5`.
- **admitted secondary:** `## Collected Facts` **L18–L24** (validations **L21**, states **L22**);
  `## Relevance` **L25–L30** (link duty **L28**, rendering targets **L29**); `## Boundary` **L31–L33**.

**This is a SINGLE-OWNER 33-line note with NO ids.** Measured across the whole document: `art_`, `pc_`,
`rpt_`, `meeting_report`, `ctx_`, `ev_`, `jset_` each occur **0** times.

> **Test:** if you are about to bind `art_` (the envelope element 26 predicted) or `pc_`/`rpt_` as this
> node's input, you read a neighbour's document. This node's inputs are the four named in prose at L8/L28.

## 2 — Bind the inputs the operand names. Record the prediction's refutation beside them.

**Bind** (L8, L28):

| input | form | owner |
|---|---|---|
| validated collected inputs | validated meeting content | ZOOM_MEETING_CONTENT_COLLECTION (15) |
| transcript artifacts | the stable transcript handoff | ZOOM_TRANSCRIPT_ARTIFACT (16) |
| AI judgments | the judgment set | AI_MEETING_JUDGMENT_POLICY (21) / …_SET_SCHEMA (22) |
| selected report schema | the ONE selected shape | classifier (23) selects; 24/25/26 shape |

**State beside it:** element 26's seal predicted this node binds `art_` (the generated-artifact envelope)
or a schema field set.

**Write all rows:**

| probe | result in this node's span (zoom_identity_19, 33 lines) |
|---|---:|
| `art_` (the envelope element 26 predicted) | **0** |
| a schema field set (element 26's alternative) | **0** |
| `pc_` (node 23's classifier id) | **0** |
| `rpt_` / `meeting_report.v1` / `jset_` (node 24's report contract) | **0 / 0 / 0** |
| `ctx_` / `ev_` (context / evidence ids) | **0 / 0** |

**Both halves of element 26's either/or are refuted on this operand — and that is the point.** This node
was admitted from a single-owner note that carries no ids; it binds NEITHER an `art_` envelope NOR a field
set. What crosses in is a DUTY, stated in prose. **The generator is defined by what it must DO — assemble
the four named inputs, preserve the links, validate — not by the id a downstream schema document gives the
artifact it emits. What the handoff predicted and what the operand binds are two claims.**

**Never re-order the chain.** The order 24→25→26→27→28 is Stage-3's sealed decision. What is refuted is a
prediction about this node's vocabulary, not the position of any edge.

## 3 — Assemble against the ONE selected schema. One shape per report.

The classifier (23) selects one purpose; one target schema (24/25/26) fixes that purpose's shape. Assemble
the report as an instance of THAT one schema's field set — the report schema OR the education schema OR the
development-draft schema — never two at once. Record the selected purpose + schema version and which
incoming edge the report exercised. **This node fills the selected shape; it does not invent fields.**

## 4 — Preserve every upstream link. As you assemble, not after.

Apply the link-preservation duty (**L28**): every section of the report resolves back to the upstream
artifact it was assembled from — meeting, transcript, collection, AI judgment. A section whose source link
cannot be preserved is not assembled in. Carry the inherited grounding: each AI judgment already holds its
evidence links; the report's sections carry the SAME links.

**A report assembled free of its links cannot have them added back honestly.** Preservation is part of
assembly, not a later pass.

## 5 — Run the six pre-report validations. Before the artifact counts. Every one.

Apply each of the six (**L21**) as a gate on production:

| # | validation | emit no report when |
|---|---|---|
| 1 | source provenance | an assembled input does not resolve to a real collected source |
| 2 | consent linkage | consent is absent or does not permit report generation |
| 3 | schema version | the artifact's version does not match the selected schema's |
| 4 | evidence references | an evidence reference does not resolve to a real evidence unit |
| 5 | confidence markers | the AI judgments' confidence markers were stripped, not carried |
| 6 | redaction state | redaction was not applied per policy |

**A failure on any one suppresses the report (or routes it `rejected` / `regenerated`) — not warned,
shipped.** These are the step's gates, not the renderer's manners.

## 6 — Set the state; hand to review; deliver nothing.

- Emit the report in an explicit `draft` workflow state (**L22**) — set, not implied.
- End at the `draft` report handed to
  `HUMAN_REVIEW_APPROVAL_GATE`
  (28, this node's real `precedes` target, B29).
- Honour `## Boundary` (**L31–L33**): produce **no** actual report files, notifications, credentials,
  delivery logs, or production storage configuration. **Assembly ends here; delivery is nodes 29/30.**

## 7 — Keep the JOIN honest. Read both real incoming edges.

This node `follows` TWO real incoming backbone edges: `EDUCATION_MATERIAL_SCHEMA` (25, **B27**) AND
`DEVELOPMENT_DRAFT_SCHEMA` (26, **B28**). **Both are real
relations** — the contrast with elements 25 and 26, whose analogous pointer was an R2 non-relation.
`sequencePrevious` (26) IS a real relation here (B28), but it names only ONE of two sources; the node-25
source (B27) is equally real and is NOT the `sequencePrevious` neighbour. **Do not read the single linear
neighbour as this node's only incoming relation — read both edges.**

> The join is **disjunctive at runtime**: the classifier picks one purpose, one schema is filled per report.
> B27 and B28 are both real STATIC dependencies (the generator must know every target shape) that any single
> run exercises only one of. **The edge count (2) is not the runtime fan-in (1) — a count is not a sense.**

Its `sequenceNext` (28) coincides with the real forward edge B29; node 28's identity does not exist yet, so
a forward pointer resolves to its Stage-3 block, not a dangling identity link.

## 8 — The end-to-end test. The only step that produces a fact.

Take one assembled report and follow it:

1. is it an instance of the ONE selected schema, and does every section resolve through a preserved link to
   a real upstream artifact and its meeting evidence?
2. did all six pre-report validations pass BEFORE the artifact counted — and did a failure on any one
   suppress it rather than flag it?
3. is it in an explicit `draft` state, handed to review (28), with NO file / notification / delivery /
   storage produced here?

**All three answer ⇒ a traceable, validated, review-bound report. Any silent ⇒ a report that reads well
while its claims no longer link to the meeting or it was never validated.**

> **Steps 1–7 produce a document. Step 8 is the only one that produces a fact.** A generation step's
> failure mode is a report that looks complete: fluent sections, plausible structure, no preserved link
> under a claim, or an artifact emitted before its consent linkage was ever checked. No readability check
> catches it. **Run the test against the preserved links, the six validations, and the state/hand-off — not
> the readability of the sections.**

## What this is not

- **not the classifier** — `OUTPUT_PURPOSE_CLASSIFICATION`
  (23) selects the purpose (emits `pc_`); this node fills the shape it selected;
- **not a target schema** — `MEETING_REPORT_SCHEMA` (24),
  `EDUCATION_MATERIAL_SCHEMA` (25) and `DEVELOPMENT_DRAFT_SCHEMA`
  (26) FIX the shapes; this node fills the selected one;
- **not the review gate** — `HUMAN_REVIEW_APPROVAL_GATE` (28, this node's real `precedes` target) blocks
  delivery until approval; this node hands to it;
- **not the delivery** — `MEETING_OUTPUT_DELIVERY_DISPATCH` (29) and `OUTBOUND_CHANNEL_ADAPTER` (30) send
  and channel-shape the report; the `## Boundary` forbids that here;
- **not the audit trail** — `ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL` (31) is the continuity record; this node
  is one recorded step.

## Central refusal

**Generation guarantees ASSEMBLY, LINK-PRESERVATION, PRE-REPORT VALIDATION and the HAND-OFF to review —
never that the report's CONTENT is TRUE.**

This node can assemble one report from validated inputs, preserve every section's link back to its meeting
source, validate provenance/consent/schema-version/evidence/confidence/redaction before the artifact
counts, and stop at the boundary handed to review. **It cannot certify that the meeting's content was
correct or that the AI judgments it assembled were right.** The evidence it assembles from was grounded,
not proven.

> **So never ask of a report "is it true?" — ask "does every section link back to the meeting, did the six
> validations pass before it counted, is the ungrounded content excluded, and was it handed to review?"** A
> generation step makes a report answerable to what the meeting showed. Truth beyond the meeting is a claim
> no step in this pipeline can hold, and generation does not pretend otherwise.

## Derivation

`ZOOM_REPORT_GENERATION` → `_goal/zoom_report_generation_goal.md`
→ `_task/zoom_report_generation_task.md`
→ `_knowledge/zoom_report_generation_knowledge.md`
→ `_method/zoom_report_generation_method.md`
→ this skill.

Identity: `_identity/ZOOM_REPORT_GENERATION.md`.
Stage-4 closure artifact:
`stage4_27_zoom_report_generation_concept_to_skill_closure_artifact.md`.
