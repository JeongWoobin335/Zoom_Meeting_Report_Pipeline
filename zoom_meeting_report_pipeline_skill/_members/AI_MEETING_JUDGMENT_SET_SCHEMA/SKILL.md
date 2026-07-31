---
name: AI_MEETING_JUDGMENT_SET_SCHEMA
description: "Author the judgment-set container -- the box the judgment policy emits and the report schema consumes -- as a DECLARED interface rather than the illustrated one the corpus left behind. Bound the span by line number first (mvp_03 L97-L119; the `## Evidence Rule` block fifty lines up is the same JSON dialect and is NOT this node). Classify every value before changing any: 5 placeholders, 3 real-and-correct, 1 real-and-WRONG -- `schema_version: 'ai_judgment_policy.v1'` is the only sibling container in the pipeline not named for itself (against `transcript_artifact.v1`, `meeting_report.v1`, `meeting_multimedia_context.v1`), and it sits two lines from `policy.policy_version` carrying the identical string and a different question; rename the box for the box, keep the policy stamp, and confirm the two are independently bumpable. Type the three slots -- `judgments[]`, `review_items[]`, `dropped_claims[]` are three arrays with ZERO element types, so the container cannot validate what it carries and its element shape lives in the counterparty's document; take the field and its value-set, REFUSE the clause that chooses a value (a type cannot be violated by a well-formed object -- only a clause can, and that question is the test for having swallowed the policy). Never widen `review_status` from the emitter's three to the consumer's four: a judgment cannot arrive `approved` when nothing has approved it -- a well-formed lie produced by a schema being helpful. Lay all 9 categories against the 8 destinations and write every row, not just the exception: `sentiment_or_tone` has NOWHERE to land and its own source already refused it twice. Carry the four unresolvable fields marked open rather than invented. Use whenever a judgment set must cross from policy to report, or a container between two schemas must be defined. Central refusal: a placeholder and a decision have the same shape -- this container looked finished for exactly as long as nobody asked what one of its fields meant. Not the policy (the rule for one judgment object), not the report (the document), not the evidence, not the review; and it can never validate that a judgment is warranted -- only that it arrived intact."
---

# AI_MEETING_JUDGMENT_SET_SCHEMA

Fix the shape of the box the judgments arrive in — **and the box is the only part of the judgment layer
the rest of the pipeline is allowed to hold.**

The node before rules on what may be **said**. The node after rules on what may be **published**. Neither
can hand anything to the other directly: **a rule cannot be passed to a document.** This node is the
object that crosses. It performs no act, decides no case, reads no evidence. **Its entire content is an
interface** — which is why its failure mode is unlike every other node's:

> **A placeholder and a decision have the same shape.** This container has looked finished since the day
> it was written, and it will keep looking finished until someone asks what one of its fields means.

**Nobody ever wrote a sentence about this node.** Of 48 admitted candidates, 29 have their own
`## Identity` unit with a `## Boundary` beside it. This one has a fenced JSON block and one bullet in a
list of three. Its sibling — the report schema it hands to — got a whole document. **This node was named,
given a shape, and used, and never described.** Everything below is the description.

---

## PART A — BOUND AND CLASSIFY (before changing anything)

### 1. Bound the span by line number, not by eye

The container is **mvp_03 L97–L119 and nothing else** — fix the edges from the provenance record
(`SP-zoom_mvp_03_ai_judgment_policy_spec_2026_06_30-10`, unit hash
`a22564182831b99235fb1d941985d9ec`) **before reading.**

> **The `## Evidence Rule` block at L41–L56 is fifty lines up, in the same document, in the same JSON
> dialect, describing the objects this box holds. It is the single easiest thing in this corpus to
> mistake for part of this span.** It is not. It is the policy's.

**Nine fields. Nine in, nine out** — the invariant everything below preserves.

### 2. Classify every value before changing any

| mark | count | which |
|---|---:|---|
| **placeholder** | 5 | `jset_...`, `trn_...`, a zeroed date, `local_or_external`, `configured_model` |
| **real-and-correct** | 3 | `model.prompt_version`, `policy.policy_version`, `policy.sensitive_output_controls` |
| **real-and-WRONG** | **1** | **`schema_version: "ai_judgment_policy.v1"`** |
| **untyped array** | 3 | `judgments[]`, `review_items[]`, `dropped_claims[]` |

**This is the pivot. Do it first.** `schema_version` sits **two lines above** `policy.policy_version`,
carrying the **identical string**, in the **identical form**, and both parse. One must change and one
must not.

> **A value being present, well-formed, and meaningful is not evidence that it is this node's value.**
> Read whose **question** it answers — never that it is there and parses.

---

## PART B — DECLARE

### 3. Name the box for the box

Measured over every `schema_version` in the corpus:

| container | value | self-named? |
|---|---|---|
| transcript artifact | `transcript_artifact.v1` | **yes** |
| meeting report | `meeting_report.v1` | **yes** |
| multimedia context | `meeting_multimedia_context.v1` | **yes** |
| **this node** | **`ai_judgment_policy.v1`** | **no — names its emitter** |

**Three siblings name themselves. This one names node 21.** Rename it to this container's own name.

**Keep `policy.policy_version` exactly as it is** — this node's field carrying node 21's fact. **The stamp
is correct.** Only the *borrowing of that value as the box's identity* is wrong.

**The test, and it is a question not an inspection:** *if node 21 resolved a rule and nothing about the
box changed — which fields move?* **Correct answer: `policy.policy_version` only.** Any other answer and
the split has not landed.

> **Why this is load-bearing and not cosmetic:** the report schema pins `schema_version` **immutable
> after creation** (mvp_04 L166). **A consumer is frozen against a value this node does not control.** It
> cannot learn whether a bump means *the box changed* or *the rules changed* — two facts, one string.
>
> **And the pattern is not being invented here.** The consumer already keeps
> `ai_judgment_policy_version` (L68, in provenance) apart from its own `schema_version: "meeting_report.v1"`
> (L24, its identity). **Node 24 already does this. This container is alone in having departed from it.**

### 4. Type the three slots — take the type, refuse the clause

**The container declares three arrays and types none of them.** Searched inside L97–L119: no
`judgment_id`, no `evidence_refs`, no `category`, no `inference_level`. **The element shape lives at
L45–L56 — in the counterparty's territory.** The sibling does better: the report schema defines its own
`## Section Item Shape` for the items *it* carries.

**Declare each element HERE — restated, not referenced.** Referencing the policy's spec leaves the
dependency exactly where it was: **node 24 must never have to open node 21's document.**

> **The rule: take the field and its value-set. Refuse the condition under which a value is chosen.**

| take (a **type** — this node's) | refuse (a **clause** — node 21's) |
|---|---|
| `inference_level ∈ {direct, light_inference, strong_inference}` | *"`strong_inference` must usually be marked `needs_review`"* |
| `review_status ∈ {auto_accepted, needs_review, rejected}` | *when* a trigger fires |
| `evidence_refs: [ev_id]` | *"any judgment with no evidence must be dropped"* |
| `confidence: float` | *"`< 0.60` is not a final claim"* |

**Two failure modes, one test each:**

- **Took too little** — the array is still `[]`. *Can node 24 validate an arriving judgment without
  opening mvp_03?* If no, nothing was done.
- **Took too much** — **does this file contain a sentence that could be violated by a well-formed
  judgment?** If yes, **the box has swallowed the rule.** A type cannot be violated by a well-formed
  object; **only a clause can.** That question is the whole test.

**Never widen `review_status`.** The emitter has **three** values; the consumer's items carry **four**
(`approved`). **Declare the emitter's three.** The fourth is minted downstream, at review.

> **A widened enum lets a judgment arrive `approved` when nothing has approved it — a well-formed lie,
> produced by a schema being helpful.**

**Type `dropped_claims[]` to carry the clause it failed, and `review_items[]` the trigger that fired.**
**The clause is the distinction.** Without it, the array records that something was dropped and destroys
the only fact that made it worth recording.

### 5. Lay the nine against the eight — write every row

The policy allows **9** categories. The report accepts **8** destinations (7 sections +
`executive_summary`).

**Write all nine rows, not just the exception.** A mapping that lists only the gap has not been checked;
it has been assumed. Eight map by name. The ninth:

> **`sentiment_or_tone` has nowhere to land.** It occurs **exactly once in 48 documents** — where it is
> permitted — and is never named again.

**The only two moves available** (adding a section to node 24 and removing a category from node 21 are
both outside this node's authority): **declare a destination, or declare that it does not cross.**
Whichever — **declare it HERE**, because *neither neighbour can see both halves.* The policy sees a
category that escapes its evidence rule; the report sees eight sections and no absence. **The gap is
visible only from here.**

And record the fact that makes the choice legible: **the category's own source already refused it
twice** — permitted unevidenced at L30, disallowed at L34, ordered dropped at L63.

### 6. Carry the unresolvable four — marked open, not invented

`model.provider` (*the disjunction `local_or_external` **is** the value*), `model.model_id`
(*defers to a configuration that does not exist in 48 documents*), `created_at` (*created_at of **what**?
the judging, the meeting, or the assembly? — the report has `created_at` **and** `updated_at`; this has
one, undefined*), and `policy.sensitive_output_controls` (*the only boolean in the span; **nothing in 48
documents reads it***).

**Carry all four. Type all four** — the types are clear even where the meanings are not. **Mark each with
its actual open question**, never a bare *TBD*. **Resolve none.**

> **The finished container will look less finished than the placeholder JSON it replaces. That is
> correct.** The source looked finished because a placeholder and a decision have the same shape.
> **Marking the four is the act that makes the other five legible as settled.**

---

## PART C — CONFIRM (the only step that produces a fact)

### 7. The both-ends test

**Parts A and B produce a document. This produces a fact.** Steps 1–6 are invisible to every check that
reads for form — **because the illustration has the correct form.**

| end | the question | passes when |
|---|---|---|
| **the policy's** | does every field it emits have a home here, and does nothing here demand what it cannot produce? | no field orphaned either way — and the container does not require `approved` |
| **the report's** | can `judgment_set_id` and `ai_judgment_policy_version` be resolved **by reading this file only**? | yes — those are exactly the two facts it reads |

> **If either neighbour must open the other's document to complete its work, the interface is not done.**

### 8. What passing still leaves broken — state it, do not paper it

**This test passes on a container with three orphans and four open questions.** Not a lowered bar — **the
bar the evidence supports:**

- **`dropped_claims[]` has no reader in 48 documents.** This node cannot legislate a slot into the
  report's shape. **What it can do is make the refusal addressable under the `jset_` that does cross.**
  The trace exists whether or not the report renders it. **This node's duty ends at the trace existing.**
- **`jdg_` crosses nothing** — it occurs **once** in the corpus. The report re-mints `itm_` and links to
  the **set**, not the judgments. So a report item traces `itm_ → ev_ → seg_ → trn_` and **never touches
  the judgment that made it.** Ensure each `jdg_` is addressable under its `jset_`: **a trace the report
  declines to keep is one this node did not destroy.**
- **`policy.sensitive_output_controls` has no reader.** Carried, typed, marked.

**These are the report's shape and the corpus's silence. Neither is this node's to close.** The test
fails only if a neighbour cannot work from this file — **the one thing that was this node's, and the one
thing the source never delivered.**

---

## The refusals

- **Not the policy.** Nine categories, the evidence rule, the bands, the triggers, the fact/inference
  split — node 21's. **This node asks *"is this well-formed and complete?"* — never *"is this
  warranted?"*** Step 4 refuses every clause it touches.
- **Not the report.** `rpt_`, sections, rendering — node 24's. **This node ends when the payload is
  handed over.**
- **Not the evidence.** `ev_` refs are **transported**, never minted.
- **Not the review.** `review_items[]` is a **slot**. **A box marked "needs looking at" has not looked.**
- **Not the model.** The `model` block is a **stamp** of which one ran.
- **Not a repair of the neighbours.** The `sentiment_or_tone` gap and the `dropped_claims` orphan are
  **reported here, not fixed here.** Fixing them would cross this node's contested boundary in the
  opposite direction.
- **Not truth.** **This container can never validate that the evidence supports the claim.** It can only
  guarantee the claim arrived intact with its citation attached. *(A prior element credited this node
  with validating that a judgment **has** an `evidence_ref`. It cannot: it does not know what a judgment
  is. That is what step 4 exists to change.)*

> **A box that does not type its contents has not been conceded the contents — it has been handed the
> label.**

## Derivation

`AI_MEETING_JUDGMENT_SET_SCHEMA` → `_goal/ai_meeting_judgment_set_schema_goal.md`
→ `_task/ai_meeting_judgment_set_schema_task.md`
→ `_knowledge/ai_meeting_judgment_set_schema_knowledge.md`
→ `_method/ai_meeting_judgment_set_schema_method.md`
→ this skill.

Identity: `_identity/AI_MEETING_JUDGMENT_SET_SCHEMA.md`.
Stage-4 closure artifact:
`stage4_22_ai_meeting_judgment_set_schema_concept_to_skill_closure_artifact.md`.
