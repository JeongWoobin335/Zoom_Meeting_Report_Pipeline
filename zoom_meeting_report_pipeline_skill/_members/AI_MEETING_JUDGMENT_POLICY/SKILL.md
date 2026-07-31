---
name: AI_MEETING_JUDGMENT_POLICY
description: "Fix the rule under which the system may ASSERT something about a meeting that the meeting did not say -- author the judgment policy ONCE as clauses that each name their own violation and its consequence, then run it AT THE POINT OF ASSERTION over every judgment. Authoring: resolve every inherited hedge into a decision, because a party cannot be left to choose its own constraint -- the note that DECLARES this a policy carries 0 binding lines and 5 hedged ones, and it contradicts the spec that binds ('evidence links where possible' vs 'any judgment with no evidence must be dropped'); delete `usually` from `must usually be marked needs_review`, the single hedged clause that is the ONLY bridge between the two axes; and govern the three exemptions rather than inherit them -- of 9 allowed categories 5 bind, 3 escape (`meeting_summary` 'preferred', `follow_ups` 'or rationale', `sentiment_or_tone` no evidence at all), and `sentiment_or_tone` is an ALLOWED category that is a DISALLOWED output. Application: one category from nine, no tenth; require an `evidence_ref`; NEVER feed a transcription confidence into the band table (three fields named `confidence` measure ASR quality, utterance accuracy, and claim warrant -- the failure is silent because the type is right); state `inference_level` on the OTHER axis from `confidence`; refuse a determination while allowing the report of one (not checkable by keyword -- both sentences contain the same words); never rescue an unevidenced claim with a low number; and record every drop against the clause it failed. Use whenever an AI is about to assert anything about a meeting. Central refusal: a judgment set with NO dropped claims is not a well-behaved model -- it is the exact signature of a policy that never ran, and nothing downstream can tell the difference. Not the judgment-set container (node 22's -- it is printed in this node's own spec doc), not the evidence, not the coverage reading, not the review itself (this node stamps `needs_review`; it never reviews), not the consent policy that decides whether the transcript may be used at all."
---

# AI_MEETING_JUDGMENT_POLICY

Fix what the system is permitted to **say** about a meeting — and make every claim it utters **refusable**.

**This node is where the pipeline stops reporting and starts claiming.** Everything upstream is about what
*was*: a recording, a stream, a transcript, a segment, an evidence unit, a clock, a coverage reading. Each
can be re-read and re-checked. **This node's output is the first thing in the chain that can be well-formed,
fully evidenced, and still false.**

**And it is the only thing in the chain with no upstream.** Between *"segment 42 says X"* and *"the decision
was Y"* sits an act **no input determines** — which is why the policy is not a filter applied to judgments.
**It is the only thing standing where the judgment comes from**, and it must be present at the moment of
assertion, because afterwards there is only the claim, its citation, and no way back.

> **The policy's evidence is not the judgments it passed. It is the claims it removed.**

---

## PART A — AUTHORING (once, before any judgment exists)

*A party cannot be left to choose its own constraint — and the party this policy binds is the model that
will read it.*

### 1. Resolve every hedge into a decision, or delete the clause

For each clause ask: **what happens when it is broken?** No answer ⇒ **not a clause.**

The source speaks in two forces, measured: **identity_17 — the note that declares this a policy — carries 0
binding lines and 5 hedged. mvp_03 — the spec — carries 13 binding.** Where they collide, **the binding text
wins**:

> *"Each judgment should preserve evidence links **where possible**"* (identity_17 L26) is **overruled** by
> *"Disallowed: claims without transcript evidence"* / *"Any judgment with no evidence **must be dropped**"*
> (mvp_03 L34/L63).

**Refuse** `should` · `may` · `where possible` · `preferred` — **a clause that cannot be violated is not in
the policy.**

**Delete `usually`** from *"`strong_inference` **must usually** be marked `needs_review`"* (L62). It has a
rule's grammar and a tendency's content; **there is no `usually` in a boolean**, and *"usually"* names no one
who decides — so at run time **the model decides**, and the model is the party the clause binds. This is not
a tidy-up: **that one hedged clause is the ONLY bridge between `inference_level` and any consequence it
has.** Hedging it does not soften a rule — **it disconnects the axis entirely.**

**Refuse to rewrite content.** The nine categories, the bands, the triggers are given. **Resolve force; do
not invent better rules.**

### 2. Govern the three exemptions — do not inherit them

The Evidence Rule is universal; **the category table above it spends that universality.** Read each cell for
what it *demands*, not for whether it contains the word *required*:

| category | | why |
|---|---|---|
| `key_topics` · `decisions` · `risks` · `blockers` · `unresolved_questions` | **5 bind** | real minimums. *(`key_topics` — "at least one supporting segment per topic" — **binds while containing no `required`**: a pass keyed on the word misfiles it. **The word is not the sense.**)* |
| `action_items` | *orthogonal* | constrains the assignee/due_date **sub-fields**, not the claim |
| **`meeting_summary`** | **escapes** | *"multiple segment references **preferred**"* — **zero refs satisfies the cell** |
| **`follow_ups`** | **escapes** | *"evidence **or recommendation rationale**"* — **a rationale is not evidence** |
| **`sentiment_or_tone`** | **escapes** | **no evidence requirement at all** |

**Resolve `sentiment_or_tone` — do not carry it.** It is **allowed** unevidenced, **disallowed** as a claim
without evidence, and **ordered dropped** — three clauses, one object. **That is not a strict rule with an
exception; an exception is stated BY a rule. This is a collision BETWEEN rules, and nothing in the source
says which wins.** A policy that contains a coin does not bind — it reports which way the coin came up.
Either it is evidenced like everything else, or it leaves by the `open_note`/`needs_review` route already
provided for exactly this case. **It must not be both.**

**Refuse to read the escape set as arbitrary.** It is **the summary, the follow-ups, and the tone** — the
most-read output in the report, the most action-shaped one, and the one about people. **The table is weakest
exactly where the reader's guard is lowest.** The five that bind are the five anyone would have demanded
evidence for unprompted. **A clause is not safe because no one will complain about it. No one complaining is
the hazard.**

---

## PART B — APPLICATION (at the point of assertion, per judgment)

### 3. One category from nine — there is no tenth

`meeting_summary` · `key_topics` · `decisions` · `action_items` · `risks` · `blockers` ·
`unresolved_questions` · `follow_ups` · `sentiment_or_tone`.

A claim outside the set is not weak; **it is not a judgment this system makes.** **Refuse to widen the set
to fit a claim worth keeping** — that lets the output choose its own permission, which is no rule at all.

### 4. Require the warrant — and check it is the RIGHT warrant

`evidence_refs` ← real units / segments. **This skill requires the citation; it never mints one.**

**Three fields named `confidence` sit within two documents of each other:**

| field | measures | use here |
|---|---|---|
| `quality.confidence` (mvp_02 L81) | **did we hear the meeting correctly?** — ASR quality | **a review TRIGGER**, never a band input |
| `segment.confidence` (mvp_02 L118) | **did we hear this utterance correctly?** | **not this node's number at all** |
| `judgment.confidence` (mvp_03 L51) | **is this claim warranted?** | **the band input** |

> **The first two measure a transcription. The third measures an assertion. They do not compose.** A claim
> at `0.95` over a segment heard at `0.40` is **not a contradiction** — *"she clearly said she would own
> it"* is a confident claim about an uncertain hearing.

**Refuse to feed a transcription number into the band table.** This is the sharpest silent failure here
**because the TYPE is right**: it is a float in `[0,1]`, **the table accepts it without complaint**, and the
claim is blocked on a clause this policy never stated. **Nothing errors. Nothing logs. The answer is just
wrong.** *(The spec knows: transcript quality is a **trigger** — an input condition; low confidence is a
**band** — an output condition. **Two mechanisms, deliberately.** Preserve the separation.)*

### 5. State the distance — on the OTHER axis

`inference_level` ← `direct` | `light_inference` | `strong_inference`.

**Two axes, not one:** `direct` at `0.5` and `strong_inference` at `0.95` are both coherent — **and the
second is the dangerous one, because the number reassures while the distance does not.** **Refuse to
collapse them**; the distance was never encoded in the confidence.

**`strong_inference` ⇒ `needs_review`. Always.**

### 6. Bound the SPEECH ACT, not the topic

| claim | act | |
|---|---|---|
| *"The team discussed legal exposure on the Acme renewal"* | **reports** an event in the meeting | **allowed** |
| *"The company is liable on the Acme renewal"* | **determines** a fact about the world | **refused** |

**Same topic, same evidence, same category, same confidence. Only the act differs** — and the output *"is
not a legal, HR, compliance, or disciplinary determination."*

**Refuse to apply the disallowed list as a keyword filter — it is not checkable by keyword at all, because
both sentences contain the same words.** A meeting may be entirely about liability, and this node must
report that faithfully. **The list forbids adjudicating, not discussing.**

**Refuse** speaker blame · intent attribution · personal performance judgment · sensitive inferences about
protected traits · fabricated detail for a missing section.

### 7. Drop, route, or pass — and never rescue with a number

| band | range | handling |
|---|---:|---|
| High | `0.80 - 1.00` | **may** be included if evidence exists and no trigger fires — **permission, not instruction** |
| Medium | `0.60 - 0.79` | uncertainty language, or mark for review, per category |
| Low | `< 0.60` | **not a final claim** — draft note or review item |

Stamp `needs_review` on every trigger: low transcript quality · uncertain speaker attribution the claim
depends on · the claim touches obligations, risk, money, staffing, legal posture, customer commitments ·
sensitive personal data in the evidence · **`strong_inference`** · delivery outside the immediate meeting
team · a participant asked for exclusion, redaction or correction.

**No evidence ⇒ dropped, or `open_note` + `needs_review`. The bands grant no exception.**

> **The refusal that looks most like diligence when violated:** keeping an unevidenced claim by lowering its
> confidence. *"We are unsure this is right"* and *"nothing here says it at all"* are different, **and only
> the first is a band's business.** **An unevidenced claim at `0.3` is not a modest claim — it is an
> unwarranted one wearing a modest number**, and the number makes it *more* likely to survive review, not
> less, because it presents as appropriately humble.

### 8. Record every drop against the clause it failed

**Refuse to drop silently.**

> **The run where the model produced nothing objectionable and the run where the policy never executed are
> byte-identical from the outside.** Both emit a clean judgment set with no drops. **No inspection of the
> output distinguishes them** — because the evidence of a policy is what it *removed*, and what it removed
> is, by construction, not in the output.

**Refuse to treat "no drops" as a pass.** It is the exact signature of a policy that never ran.

### 9. Emit, and stop

**Refuse to shape the container** — `judgment_set_id`, `schema_version`, `judgments[]`, `review_items[]`,
`dropped_claims[]` belong to the judgment-set schema (22). **The confusion is structural: that container is
printed in THIS node's own spec document**, and 4-DIAG names the tendency exactly — *"would swallow the
judgment→report container."* **This skill rules on one judgment object; node 22 rules on the box they arrive
in.** · **Refuse to review** — `needs_review` is a **stamp**; the approval gate (28) blocks delivery. **This
node writes a field named `review_status` and never reviews. A mark is not an act.** · **Refuse to mint
evidence** — the units are node 18's, the segments node 17's; this node *requires* a citation, which is
exactly why it looks like it owns one. · **Refuse to measure coverage** — node 20 *"supplies the finding; it
does not make the call."* **This node makes the call, in its own sense: it blocks a CLAIM from entering the
report.** It never blocks a run, a delivery, or a collection. · **Refuse to rule on permission** — whether
the transcript may be used **at all** is the consent policy's (**MANUAL**). **Both are called "policy"**;
this skill begins with a transcript **already permitted**. · **Refuse to choose the purpose** — the same
judgment set feeds meeting minutes and a development draft (23).

---

## The closing check — an ORIGIN check, not an output check

**Do not close by inspecting the output. There is nothing to compare it to.** The container can check that a
judgment *has* an `evidence_ref`; **no schema can check that the evidence supports the claim.**
`evidence_refs: ["ev_000001"]` is well-formed **whether or not `ev_000001` says what the claim says it
says.** Well-formedness is not the question. **Warrant is.**

Ask, of every claim let out:

> **What would have to be true for this claim to be false — and would anything downstream notice?**

| claim | acceptable warrant | refuse if |
|---|---|---|
| the **category** | one of the nine | the set was widened to admit it |
| `evidence_refs` | a resolving unit **that says what the claim says it says** | present and resolving, **but read for the wrong sense** — a citation is the *shape* of a warrant, not a warrant |
| `confidence` | the **claim's** warrant | a transcription number in the band table — **type-correct, silent, wrong** |
| `inference_level` | the distance actually travelled | inferred from a number that never encoded it |
| the **claim** | a report of what the meeting did | **a determination about the world** wearing a report's grammar |
| a **pass** | a claim that met every clause | a claim rescued by a low number |
| **a clean run** | **a drop record for every refusal** | **no drops** |

**Every clause this policy passed must trace to a rule that could have refused it.** A clause that could not
have refused anything **did not pass the claim — it merely accompanied it.**

> **The last check is on the policy, not the judgment: a policy is demonstrated by its refusals.** A
> judgment set with no `dropped_claims` is not evidence of a well-behaved model. **It is evidence of nothing
> at all** — and nothing downstream can tell the difference, because this is the one point in the pipeline
> where the claim and the evidence are both in hand.

## Derivation

`AI_MEETING_JUDGMENT_POLICY` → `_goal/ai_meeting_judgment_policy_goal.md`
→ `_task/ai_meeting_judgment_policy_task.md`
→ `_knowledge/ai_meeting_judgment_policy_knowledge.md`
→ `_method/ai_meeting_judgment_policy_method.md`
→ this skill.

Identity: `_identity/AI_MEETING_JUDGMENT_POLICY.md`.
Stage-4 closure artifact:
`stage4_21_ai_meeting_judgment_policy_concept_to_skill_closure_artifact.md`.
