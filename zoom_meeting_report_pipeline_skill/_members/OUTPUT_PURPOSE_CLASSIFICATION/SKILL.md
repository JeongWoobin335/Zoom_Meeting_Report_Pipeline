---
name: OUTPUT_PURPOSE_CLASSIFICATION
description: "Decide WHICH KIND of artifact a meeting should become -- and stay entitled to decide 'not yet'. Bound the span by line number first (identity_21 L6-L9; mvp_12 L61-L88): mvp_12 is 307 lines with FIVE owners, and a span taken by document annexes two schema nodes and a generation layer that is not in the chain; the heading that matches your name best (`## Purpose-Specific Generation Contract`) is someone else's. Disambiguate before deciding: `pc_` returns 4 hits and 2 are `grpc_stream`, a gRPC scope -- match the field name `purpose_classification_id`, never the prefix; `## Purpose` in three documents means 'what this document is for'; `purpose_classifier` IS this node (Stage-1 grouped the aliases into one candidate) while `PURPOSE_SPECIFIC_ARTIFACT_GENERATION` is not. Fix the input from the node's own span -- `context_artifact_id` (`ctx_`), 'given one built MEETING_MULTIMEDIA_CONTEXT_ARTIFACT' -- then state the chain's contrary claim BESIDE it and resolve neither: `jset_` occurs 0 times in both spans and its 2 corpus hits run mvp_03 L101 -> mvp_04 L64, node 22 to node 24, around this node; a thing that is absent might have been forgotten, a thing that is elsewhere was never yours. Lay all SIX selectable purposes against their destinations and write every row, not just the four exceptions: only `education_material` (25) and `development_draft` (26) have target schemas; `meeting_minutes`, `executive_report`, `action_item_brief`, `follow_up_email` have NOWHERE to land, and mvp_12 L302 already names three generators against six purposes. Keep the four declines separate -- `needs_user_choice`, sub-0.75, partial coverage, external delivery are four causes, and one `required_review: true` flattens them into a boolean a reviewer cannot act on. Never re-order the chain and never promote the two MANUAL neighbours that actually name this node: the order can be right while the reason written on it is wrong -- two claims. Use whenever a pipeline must choose which artifact type to generate from evidence, or a decision layer sits between a context and its generators. Central refusal: never let a confident answer stand in for a right one -- a selection with a confidence, a reason and an evidence list has the correct form whether or not anything can be built from it. Not the judgment (21), not the generation, not the schema, not the report; and it can never certify that a purpose was correct -- only that the choice was answerable."
---

# OUTPUT_PURPOSE_CLASSIFICATION

Decide **which kind of thing to make** from a finished meeting context — and keep the right to decide
**nothing yet**.

Every other node in this pipeline turns something into something. This one turns nothing: it reads an
evidence package and emits **a choice**. It is the only node whose output is a decision rather than a
payload, and the only one specified to be able to decline. **Its value is not the classification. It is
the refusal.**

## The ordering rule

**Every step that DISAMBIGUATES runs before every step that DECIDES.**

A decision taken over an un-disambiguated term is not a wrong decision — it is a decision about a
different thing, **and it will read perfectly.** This node is named for a word the corpus uses in four
senses; its own id prefix matches a gRPC scope. **The disambiguation is not hygiene here. It is the
work.**

## 1 — Bound by line number. Never by document, never by heading name.

- **primary:** identity_21 **L6–L9** (`## Identity`), unit hash `9109fcfcf4aee0c1a5cc1e9df2c24fa0`
- **secondary:** mvp_12 **L61–L88** (`## Classifier Output Shape`)

**mvp_12 is 307 lines with five owners.** Taken by document it annexes `EDUCATION_MATERIAL_SCHEMA`
(L114–L125), `DEVELOPMENT_DRAFT_SCHEMA` (L140–L153), and the entire generation layer (L209–L254) —
**two chain nodes with their own closures, and one node that is not in the chain at all.**

**The heading that matches your name best belongs to someone else.** `## Purpose-Specific Generation
Contract` (L209) is the generation layer's. `## Purpose` (L6) is the document's own aim.

> **Test:** if your span contains a *required schema field list*, you took a schema node's span. **This
> node declares no schema fields — it selects among schemas.**

## 2 — Disambiguate. Match field names, never prefixes.

| term | the trap | the probe that works |
|---|---|---|
| `pc_` | `gr`**`pc_`**`stream` — *"Establish the gRPC connection"*, **2 of 4 hits** | `purpose_classification_id` — **3** |
| `## Purpose` | *"what this document is for"* — mvp_03 L6, mvp_04 L6, mvp_12 L6 | read the sentence, not the heading |
| `purpose_classifier` | reads like a module, not an identity | **it IS this node** — Stage-1 grouped `purpose_classifier` / `purpose_classifier.v1` / `OUTPUT_PURPOSE_CLASSIFICATION` into **ONE candidate** |
| `PURPOSE_SPECIFIC_ARTIFACT_GENERATION` | shares the word | **not this node** — the Boundary (L31) says so |

**The count located the hits. Only reading them said which were the word.**

## 3 — Fix the input from the span. State the chain's claim beside it. Resolve neither.

**Fix:** `context_artifact_id` (`ctx_`) — primary **L8** first clause, *"given one built
**MEETING_MULTIMEDIA_CONTEXT_ARTIFACT**"*; required field at mvp_12 **L31**, **L66**.

**State beside it:** Stage-3 **B23** — *"the emitted judgment set is what purpose is classified over."*

**Write all six rows:**

| probe | result |
|---|---:|
| `jset_` in primary span | **0** |
| `jset_` in mvp_12, all 307 lines | **0** |
| `judgment_set` in either | **0** |
| judgment set among the 8 required inputs (L29–L38) | **absent** |
| judgment set in mvp_12's pipeline diagram (L14–L25) | **absent** |
| **`jset_` corpus route** | **mvp_03 L101 (node 22) → mvp_04 L64 (node 24)** |

**Do not pick one and proceed.** Built from the span alone, the pipeline works and hides the
discrepancy. Built from B23 alone, it reads a field nothing populates. **Write both.**

> **The last row carries it.** Absence would only show this node never *mentions* the box. The route
> shows the box **goes somewhere else** — 22 → 24, the very edge this node was inserted into. **A thing
> that is absent might have been forgotten. A thing that is elsewhere was never yours.**

**Never re-order the chain.** 22 → 23 → 24 is Stage-3's sealed linearization and it is defensible.
**What fails is the reason written on the edge, not the edge's position. The order can be right while
its rationale is wrong — two claims.**

## 4 — Lay all six purposes against their destinations. Every row.

| purpose | choose-condition | destination |
|---|---|---|
| `meeting_minutes` | mvp_12 **L54** | **none** |
| `executive_report` | **L55** | **none** |
| `education_material` | **L56** | `EDUCATION_MATERIAL_SCHEMA` (**25**) |
| `development_draft` | **L57** | `DEVELOPMENT_DRAFT_SCHEMA` (**26**) |
| `action_item_brief` | **L58** | **none** |
| `follow_up_email` | **L59** | **none** |

**Four of six have nowhere to land.** Mark each unroutable **with a reason**. Do not delete it (the
source declares it). Do not invent a schema for it (that is the schema nodes' work, and two of them do
not exist). **Do not leave it selectable in silence.**

**The source already admits it** — mvp_12 **L302** names **three** generators against **six** declared
purposes. **Transcribe the gap; do not infer it.**

> **Write every row, not just the four.** A table of exceptions cannot be checked against its source: a
> reader given only the failures cannot tell whether the other two were verified or assumed. **Assert
> WHICH, never HOW MANY.**

## 5 — Keep the four declines separate.

| decline | trigger | record |
|---|---|---|
| `needs_user_choice` | two purposes at similar high confidence | both candidates, both confidences |
| low confidence | below **`0.75`** | the value and the purpose it attached to |
| partial coverage | evidence coverage incomplete | which modality was missing |
| external delivery | the artifact leaves the organization | the destination class |

**One `required_review: true` flattens four causes into a boolean.** *"Choose between two good
answers"* and *"there is no good answer"* demand different actions and arrive identical.

**The asymmetry, recorded not patched:** `meeting_minutes`, `education_material`, `development_draft`
and `follow_up_email` carry block/review rules; **`executive_report` and `action_item_brief` carry
none** — they can decline only via the global sub-`0.75` route. **That is a property of the purpose.
Inventing a block rule for them is inventing policy.**

## 6 — Shape for the consumer that actually cites you. Record that it is absent.

`purpose_classification_id` is cited by **exactly one node** in 48 documents:
`PURPOSE_SPECIFIC_ARTIFACT_GENERATION` (identity_22 **L19**) — which binds **both**
`context_artifact_id` and `purpose_classification_id`.

**That double binding independently confirms step 3:** the downstream node expects the same `ctx_` this
node read. **Two nodes agreeing on the payload, neither of them citing the chain's edge.**

**It is Stage-2 `MANUAL`, row 22, not in C1. Shape for it anyway. Do not promote it.**

> **The argument that this node's wiring would be cleaner if its two MANUAL neighbours were promoted is
> exactly the argument for annexing them** — and Stage-2 already heard it and declined to act without a
> human. **A node does not promote its own neighbours to tidy its own wiring.**

## 7 — The both-ends test. The only step that produces a fact.

Take **one** selected purpose and follow it:

1. does it name a real destination, or is it marked unroutable **with a reason**?
2. can that destination's required fields be filled from the **`ctx_`** this node was given — not from
   the `jset_` the chain says it was given?
3. if it declined, can a reader tell **which** of the four declines fired, and **why**?

**All three answer ⇒ answerable. Any silent ⇒ a confident verdict about a document nobody will build.**

> **Steps 1–6 produce a document. Step 7 is the only one that produces a fact.** Everything before it
> is shape — **and shape is precisely what this node's failure mode already has.** A selection carrying
> a purpose, a confidence, a reason and an evidence list **has the correct form whether or not anything
> can be built from it.** No check that reads the output can catch that. The test has to be run against
> the **destination**.

## What this is not

- **not the judgment** — `AI_MEETING_JUDGMENT_POLICY`
  (21) rules on what the meeting *means*; this rules on what it should *become*. The Boundary (L31)
  names it, and Stage-1's *"boundary-separated from judgment"* was checked and **holds** — it separates
  this node from the **policy**, the node its Boundary actually names;
- **not the container** — `AI_MEETING_JUDGMENT_SET_SCHEMA`
  (22) is the box the judgments cross in. **This node's Boundary never mentions it**, and the box
  provably crosses to node 24 instead;
- **not the generation** — the drafts belong to `PURPOSE_SPECIFIC_ARTIFACT_GENERATION`;
- **not the schema** — nodes 25 and 26 fix what a chosen artifact contains; this fixes which schema is
  even relevant;
- **not the report, not the delivery** — *"writes no report and stores no delivery configuration"* (L31);
- **not a trigger** — Stage-2 settled it: *"No trigger. One decision layer… routing low-confidence
  cases to review is that role's stated behavior, **not a second role**."*

## Central refusal

**Never let a confident answer stand in for a right one.**

Every artefact this node emits carries a `confidence`. **No field it has records whether the purpose was
correct.** So never ask *"is this right?"* — ask *"is this answerable?"*

**This is not modesty. It is the node's actual position.** Its id probe matched a gRPC scope. Its name
means four things. Its boundary is drawn against node 21 while the chain wires it to node 22. Its two
real neighbours — the only two nodes in 48 documents that name it back — were both held for human
review and never entered the chain.

> **A node this surrounded by things that look alike cannot certify its own correctness. It can only
> make its reasoning followable enough that someone else can catch it.**
>
> **That is why the refusal is the node.** `needs_user_choice` is not the failure path — it is the only
> output this node can ever be certain is honest.

## Derivation

`OUTPUT_PURPOSE_CLASSIFICATION` → `_goal/output_purpose_classification_goal.md`
→ `_task/output_purpose_classification_task.md`
→ `_knowledge/output_purpose_classification_knowledge.md`
→ `_method/output_purpose_classification_method.md`
→ this skill.

Identity: `_identity/OUTPUT_PURPOSE_CLASSIFICATION.md`.
Stage-4 closure artifact:
`stage4_23_output_purpose_classification_concept_to_skill_closure_artifact.md`.
