---
name: HUMAN_REVIEW_APPROVAL_GATE
description: "Block every AI-generated draft artifact from any outbound delivery until an IDENTIFIED human reviewer, shown the artifact's evidence links and unsupported-claim list, has made an explicit approve / reject / edit decision -- releasing ONLY an approved (possibly edited) artifact downstream, routing a rejected one back to generation or dropping it, NEVER auto-delivering unreviewed output, and recording for every decision an auditable record of reviewer identity, timestamp, decision, and edits. This is the GATE, the human-in-the-loop control point between generation and dispatch: it renders no content and delivers nothing. Bound the span by line number first (zoom_identity_25 L6-L9 `## Identity`, L14-L20 `## Collected Facts`): this is a SINGLE-OWNER 28-line identity note that carries NO ids -- `review_requirements`/`approval_state`/`rev_`/`art_`/`pc_` occur 0 times and there is no lower_snake id token at all -- so bind what the operand names in PROSE (the draft envelope with evidence links + unsupported-claim list, an identified reviewer, the approve/reject/edit decision), never an invented structure. Element 27 predicted this node would bind a `review_requirements` structure or an approval-state vocabulary; on this operand the SENSE is right (it DOES name an approve/reject/edit vocabulary and review requirements) but the FORM is wrong -- they are named in prose, no structure or id is bound. What a handoff predicts (a structure) and what an operand binds (a prose vocabulary) are two claims; a vocabulary can be NAMED without being BOUND. Close delivery by default and open it only on an explicit approval (L16: unreviewed output is never auto-delivered; review is mandatory for external, sensitive, low-confidence, partial-coverage outputs). Present the grounding BEFORE the decision (L19: the reviewer judges grounding from the evidence links and unsupported-claim list). Capture ONE explicit approve/reject/edit decision (L17) and RECORD it for audit -- reviewer identity, timestamp, decision, edits -- BEFORE routing the outcome. Route: approve/edit release downstream to MEETING_OUTPUT_DELIVERY_DISPATCH (29, real `precedes` B30); reject routes back to ZOOM_REPORT_GENERATION (27) or drops (L18). The decision has THREE outcomes and TWO destinations but ONE forward edge: the reject->regenerate edge (F3) is FeedbackLoopSet, NOT a forward `precedes` -- a decision's outcome count is not the forward fan-out. On the incoming side this node is SIMPLE (`follows` = ZOOM_REPORT_GENERATION 27 via B29, its ONE real incoming relation, coinciding with `sequencePrevious`) -- the mirror of node 27's JOIN. Produce NO content, delivery, notification, credential, storage config, or review UI (`## Boundary` L26-L28). Use whenever a pipeline must withhold AI-generated output from a channel until an identified human has approved it on the record. Central refusal: the gate guarantees the BLOCK, the INFORMED decision, the AUDIT record, and the ROUTING -- never that the approved artifact's CONTENT is CORRECT; it makes delivery answerable to a recorded human decision, it does not verify the decision. Not the generator (27), not the delivery (29/30), not the consent policy (ZOOM_SECURITY_CONSENT_POLICY, ManualReview), not the review UI, not a router-to-review (20/23)."
---

# HUMAN_REVIEW_APPROVAL_GATE

Block every **AI-generated draft artifact** from any outbound delivery until an **identified human
reviewer**, shown the artifact's evidence links and unsupported-claim list, has made an **explicit
approve / reject / edit decision** — releasing only an approved (possibly edited) artifact downstream,
routing a rejected one back to generation or dropping it, never auto-delivering unreviewed output, and
recording for every decision an auditable record of reviewer identity, timestamp, decision, and edits. This
is the human-in-the-loop control point between generation and dispatch.

This node is not a generator and not a delivery step. It is the ACT of WITHHOLDING delivery until an
identified human approves on the record. Its value is that no AI-generated artifact reaches an outbound
channel until a human has seen its grounding, made an explicit decision, and left an auditable trace of who
decided what and when. **The node is the withhold-until-an-audited-human-approves discipline made a step.**

## The ordering rule

**Close delivery by default and open it only on an explicit approval; show the reviewer the grounding
before the decision; record the decision before you route the outcome — and bind what the operand names in
prose, never an invented structure.**

Element 27 predicted this node would bind a `review_requirements` structure or an approval-state vocabulary.
This node's own admitted source (zoom_identity_25) names its decision vocabulary in prose and binds no ids
at all. A gate built from the invented `review_requirements` structure imports a form the source never uses;
a gate built from the operand captures the prose approve/reject/edit decision and is defined by what it must
DO. **The disambiguation here is NAMING-vs-BINDING — a vocabulary named in prose is not a structure bound as
an id — and it is the work.**

## 1 — Bound by line number. Never by document, never by token.

- **primary:** zoom_identity_25 **L6–L9** (`## Identity`), the control-point sentence at **L8**; unit hash
  `0ffcb6e380272d72b20bc3376ff3e230`.
- **admitted secondary:** `## Collected Facts` **L14–L20** (mandatory-review **L16**, audit fields **L17**,
  routing **L18**, grounding read **L19**); `## Relevance` **L21–L25** (safety-control role **L23**,
  neighbours **L24**); `## Boundary` **L26–L28**.

**This is a SINGLE-OWNER 28-line note with NO ids.** Measured across the whole document:
`review_requirements`, `approval_state`, `rev_`, `art_`, `pc_`, `rpt_`, `jset_`, `ctx_`, `ev_` each occur
**0** times, and there is **no `lower_snake` id token at all**.

> **Test:** if you are about to bind `review_requirements` (the structure element 27 predicted) or an
> `approval_state` enum as this node's input, you invented a form this operand does not carry. This node's
> inputs are the prose things at L8/L17: the draft envelope with evidence links + unsupported-claim list, an
> identified reviewer, and an approve/reject/edit decision.

## 2 — Bind what the operand names. Record the prediction's refutation beside them.

**Bind** (L8, L17, L24):

| input | form | owner |
|---|---|---|
| the `draft` artifact envelope | draft + evidence links + unsupported-claim list + review requirements | ZOOM_REPORT_GENERATION (27) via B29 |
| the identified reviewer | a captured human identity | external; identity recorded per L17 |
| the approve/reject/edit decision | a prose decision vocabulary | the reviewer |
| the human-review posture | policy the gate enforces | ZOOM_SECURITY_CONSENT_POLICY (ManualReview) |

**State beside it:** element 27's seal predicted this node binds a `review_requirements` structure or an
approval-state vocabulary.

**Write all rows:**

| probe | result in this node's span (zoom_identity_25, 28 lines) |
|---|---:|
| `review_requirements` (the structure element 27 predicted) | **0** |
| `approval_state` / `rev_` (an approval-state id) | **0 / 0** |
| `art_` (the generated-artifact envelope) | **0** |
| `pc_` / `rpt_` / `jset_` / `ctx_` / `ev_` (neighbour ids) | **0 / 0 / 0 / 0 / 0** |
| any `lower_snake` id token at all | **0** |

**Element 27's hypothesis is right in SENSE and wrong in FORM — and that is the point.** The operand DOES
carry an approve/reject/edit decision vocabulary and DOES name review requirements; but it binds them as
PROSE, not as a `review_requirements` structure or an `approval_state` id. **What crosses in is a DUTY,
stated in prose — block, present, capture a decision, record. The gate is defined by what it must DO, not by
a structure a downstream implementation will realize. What the handoff predicted and what the operand binds
are two claims; a vocabulary can be NAMED without being BOUND.**

**Never re-order the chain.** The order 27→28→29 is Stage-3's sealed decision. What is refuted is a
prediction about this node's FORM, not the position of any edge.

## 3 — Close delivery by default. Open it only on an approval.

Hold the `draft` from ZOOM_REPORT_GENERATION (27) with delivery CLOSED. Enforce the mandatory-review rule
(**L16**): unreviewed AI-generated output is never auto-delivered; review is mandatory for externally
delivered artifacts and for sensitive, low-confidence, or partial-coverage outputs. **There is no path from
`draft` to delivery that bypasses this gate.**

## 4 — Present the grounding before the decision.

Present the artifact envelope with its **evidence links**, its **unsupported-claim list**, and its **review
requirements** (**L8**) to an IDENTIFIED reviewer, who must *"judge grounding before release"* (**L19**).
Show what the artifact rests on and what it could not support. **The decision is taken after the grounding
surface is shown, not before.**

## 5 — Capture one explicit decision. Record it for audit. Before routing.

- Capture exactly one decision from the operand's prose vocabulary (**L8/L17**): **approve**, **reject**, or
  **edit**.
- Write an auditable approval record (**L17**): **reviewer identity**, **timestamp**, **decision**, and
  **any edits** — BEFORE the outcome is routed, so no outcome is acted on without an accountable record.

## 6 — Route the outcome. One forward edge, one feedback edge, or a drop.

- **approve / edit** → release downstream to
  `MEETING_OUTPUT_DELIVERY_DISPATCH`
  (29, this node's real `precedes` target, B30) — the ONE forward edge;
- **reject** → route back to `ZOOM_REPORT_GENERATION` (27) for
  regeneration, or drop it (**L18**) — the reject→regenerate edge (F3), FeedbackLoopSet, **NOT a forward
  `precedes`** and never recorded as one.

## 7 — Keep the edges honest. One incoming, one forward, one feedback.

On the INCOMING side this node is SIMPLE: it `follows` exactly ONE real incoming backbone edge,
`ZOOM_REPORT_GENERATION` (27, **B29**), and `sequencePrevious`
coincides with it — the mirror of node 27's two-source JOIN. Its ONE forward edge is `precedes
MEETING_OUTPUT_DELIVERY_DISPATCH` (29, **B30**); `sequenceNext` coincides.

> The subtlety is on the OUTGOING side: the decision has THREE outcomes (approve/reject/edit) and TWO runtime
> destinations (approve/edit → 29; reject → 27 or drop), but only ONE forward backbone edge. The
> reject→regenerate edge (**F3**) is a real domain edge classified into the FeedbackLoopSet, off the forward
> line. **The decision's outcome count (3) is not the forward fan-out (1) — a count is not a sense.** Node
> 29's identity does not exist yet, so a forward pointer resolves to its Stage-3 block, not a dangling
> identity link.

## 8 — The end-to-end test. The only step that produces a fact.

Take one draft artifact and follow it:

1. was delivery held CLOSED until a decision, with the reviewer shown the evidence links and
   unsupported-claim list before deciding?
2. is there exactly one explicit approve/reject/edit decision, with an auditable record carrying reviewer
   identity, timestamp, decision, and edits — written BEFORE the outcome was routed?
3. did approve/edit release the artifact to delivery (29) and reject route it back to generation (27) or
   drop it — with the reject path recorded as feedback (F3), NOT a forward edge — and was NO content
   rendered, delivered, or stored here?

**All three answer ⇒ an audited, blocked-until-approved release. Any silent ⇒ an artifact that reached a
channel without a traceable human approval, or an approval with no record of who made it.**

> **Steps 1–7 configure a gate. Step 8 is the only one that produces a fact.** An approval gate's failure
> mode is one that LOOKS controlled: a review screen shown, a button clicked, the artifact moved on — while
> delivery was open by default so an unreviewed artifact slipped through, or the decision was routed with no
> record of who made it. No screen-presence check catches it. **Run the test against the default-closed
> block, the grounding-before-decision, the audit record written before routing, and the one-forward-edge
> routing — not the presence of a review screen.**

## What this is not

- **not the generator** — `ZOOM_REPORT_GENERATION` (27, this
  node's real `follows` source) assembles and hands the `draft` into this gate; this node holds and judges it;
- **not the delivery** — `MEETING_OUTPUT_DELIVERY_DISPATCH` (29) and `OUTBOUND_CHANNEL_ADAPTER` (30) send and
  channel-shape the approved artifact; the `## Boundary` forbids that here;
- **not the consent policy** — `ZOOM_SECURITY_CONSENT_POLICY` (a ManualReview node) sets the human-review
  posture; this node enforces it;
- **not the review UI** — implementation realizes the reviewer workflow, roles, and storage; this node
  defines the decision and its record;
- **not a router-to-review** — `OUTPUT_PURPOSE_CLASSIFICATION`
  (23) and `MEETING_MODALITY_COVERAGE_MAP` (20) route
  cases TO review; this node IS the review control point they point at.

## Central refusal

**The gate guarantees the BLOCK, the INFORMED decision, the AUDIT record, and the ROUTING — never that the
approved artifact's CONTENT is CORRECT.**

This node can withhold delivery until an identified human, shown the grounding, makes an explicit
approve/reject/edit decision, and can record that decision with reviewer identity and timestamp, routing the
outcome correctly. **It cannot certify that the reviewer judged rightly or that the meeting's content was
true.** The evidence it shows the reviewer was grounded, not proven.

> **So never ask of an approved artifact "is it correct?" — ask "was delivery blocked until an identified
> human decided, was the grounding shown before the decision, is the decision on the record with who and
> when, and was the outcome routed to the one forward edge?"** An approval gate makes delivery answerable to
> a recorded human decision. Correctness of the content is a claim no gate can hold, and this one does not
> pretend otherwise.

## Derivation

`HUMAN_REVIEW_APPROVAL_GATE` → `_goal/human_review_approval_gate_goal.md`
→ `_task/human_review_approval_gate_task.md`
→ `_knowledge/human_review_approval_gate_knowledge.md`
→ `_method/human_review_approval_gate_method.md`
→ this skill.

Identity: `_identity/HUMAN_REVIEW_APPROVAL_GATE.md`.
Stage-4 closure artifact:
`stage4_28_human_review_approval_gate_concept_to_skill_closure_artifact.md`.
