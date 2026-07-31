---
name: SILENT_RENDER_LOSS
description: "Fix that a transformation can report success and still have lost content, and site the detection where it can actually be met. The exit code of a PDF generator answers one question: did the engine finish? It does not answer is everything that went in still there? Three documented mechanisms each report success — overflow: hidden/auto clipping, a url() resource inside an @page rule, and a font that failed to embed — and none of the three produces a warning, a non-zero exit, or a visible marker, so 'a page that is missing content and a page that had none look identical.' That identity statement is why output-side detection is a category error rather than a weak check: the artifact does not encode the difference, so no amount of care applied to it recovers the fact. The loss therefore 'has to be detected before or against the render, because it cannot be detected in the output' — two routes, both outside the result: 'checked before rendering, or compare what went in against what came out.' And the exposure is positional, not semantic: 'anything that comes last — caveats, limits, unsupported claims, the list of what could not be established — sits closest to the page boundary where clipping happens… the content most at risk is the content that says what the document does not know', so what survives reads more confident than what was written. Use before any transformation's output is accepted as complete, and again wherever an exit code is about to be read as an answer about content — which is the only moment either route is still performable, because afterwards one side of the comparison is gone. The three mechanisms are EVIDENCE for the claim and not the claim: strip all three and it still stands of any loss that reports success. Prohibits nothing and attributes nothing to intent — the stage that lost the content did nothing wrong and reported truthfully. Does NOT say a stage lacks standing to change what the document says, does NOT state what a stage hands on when it cannot finish, does NOT decide whether a file carries its own glyphs, does NOT shape a message to a channel at send time, and asserts NO relation to the roster's element 1 — that edge was manufactured upstream from a shared 'overflow' token, examined, and REFUSED."
---

# SILENT_RENDER_LOSS

Fix that a successful transformation can be an incomplete one, and stop at the claim and its siting. The
source fixes the two questions before it says anything else:

> *"The exit code of a PDF generator answers one question: **did the engine finish?** It does not answer
> **is everything that went in still there?**"*

Three documented ways the output is silently incomplete:

> | loss | what the engine reports | what the file looks like |
> |---|---|---|
> | `overflow: hidden` / `auto` clipping | success | a complete-looking page; the clipped text is simply absent |
> | a `url()` resource inside an `@page` rule | success | the margin box renders empty |
> | a font that failed to embed | success | garbled characters — or, in reported cases, nothing at all |

And the sentence the table exists to support — **the identity statement, and the spine of everything
below**:

> *"None of the three produces a warning, a non-zero exit, or a visible marker. **A page that is missing
> content and a page that had none look identical.**"*

From which the siting follows, in the source's own connective:

> *"…the loss has to be **detected before or against the render**, **because** it cannot be detected in the
> output."*

**Nothing here malfunctioned.** The engine finished, the exit code is accurate, the file opens and the pages
render. This skill refuses an **inference** — *finished, therefore complete* — and it does not look for a
defect, because in every case it is about there is none. It **prohibits nothing** and **attributes nothing
to intent**: it does not say what a stage may not do, and it names no one at fault.

## When to use it (and when NOT to)

- **Use** before any transformation's output is accepted as carrying the content that went into it.
- **Use at the moment an exit code is about to be read as an answer about content.** This is the use step 6
  exists for, and **the only moment either route is still performable** — afterwards the *before* route has
  passed and the *against* route needs a side that may already be gone.
- **Use** when reviewing a print profile, a stylesheet or a render configuration, since the settings that
  produce the loss outlive the document they were written for.
- **Do NOT use** to decide what standing a stage has over the words it received — that is
  `RENDER_AUTHORSHIP_BOUNDARY`,
  the roster's element 3.
- **Do NOT use** to decide what a stage hands on when it *cannot* finish — that is
  `INTERMEDIATE_RENDER_ARTIFACT`,
  a Stage-2 ManualReview record.
- **Do NOT use** to decide whether a rendered file carries its own glyphs — that is
  `FONT_EMBEDDING_STATE`,
  likewise ManualReview.
- **Do NOT use** to shape a message to a channel's limits at send time — that is the registered
  `OUTBOUND_CHANNEL_ADAPTER`,
  compare-only.
- **Do NOT use** to claim that a bad line break loses content silently. That relation was **refused**
  upstream; see Boundary.

## Steps (ordered — the demotion at 5, the dated siting test at 6)

**1. Establish that a result is about to be accepted as carrying its content.** The trigger is the
**acceptance**, not a suspicion.

> **Do not wait for a symptom.** *"None of the three produces a warning, a non-zero exit, or a visible
> marker."* A check that fires on a symptom never fires. **And do not scope this to PDF generation** — the
> source generalises it in the next paragraph, *"the same shape as the truncation rule already settled for
> delivery"*, with the difference being *"only **where** the loss happens."*

**2. Fence, before authoring.** Out of scope, by name: a stage's standing over the words it received; what
a stage hands on when it cannot finish; whether a file carries its own glyphs; how a message is shaped to a
channel at send time. And out of scope by refusal: any relation to the roster's element 1.

> **Prohibit nothing and attribute nothing to intent.** This is a constraint on every sentence below, not a
> disclaimer at the end. The moment this skill says *a stage must not*, it has become element 3's — and the
> two share a source document, share an observable outcome, and were held apart deliberately upstream.

**3. Separate the two questions, and grant the report its correctness.** What the completion report
answered: *did the engine finish.* What it did not: *is everything that went in still there.*

> **The exit code is not unreliable.** It is an accurate answer to a question nobody asked. Calling it
> untrustworthy licenses *use a better engine* — and a better engine answers the same question better.
> **The refusal is of the inference, not of the report.**

**4. Rule the output out as a location — as a category error, not a weak check.** *"A page that is missing
content and a page that had none look identical."*

> **Do not state this as difficulty.** *Subtle*, *easy to miss*, *needs a careful reviewer* — each implies
> that more care at that location would help. It would not: the same act returns the same result whether or
> not the loss occurred. **And a better output checker is still an output checker.** The distinguishing
> information is not in the file.

**5. Admit the three mechanisms — and demote them in the same breath.** `overflow` clipping; a `url()`
inside an `@page` rule; a failed font embed. The engine reference supplies the first one's mechanics:

> *"There are **no scroll bars on paper**, so `overflow: auto` has the same effect: the content becomes
> **unreachable rather than scrollable**."*

> **They are evidence for the claim, not the claim.** *"Strip all three and S1 still stands — any loss that
> reports success. They are evidence for the axis, not axes"*, **0 fragments generated.** **And the list is
> documented, not closed** — the same span names a fourth item without tabulating it: *"elements cut off at
> page boundaries; `display: inline-block` wrappers that need `display: block` for print."*

**6. Site the check off the output — at the moment, of the TRANSFORMATION and not of the result.**

**The one question: *what was checked before this ran, or what is this being compared against?*** Two
routes, both named by the source and both outside the output:

| route | performable when | what it inspects |
|---|---|---|
| **before** the render | while the input and the settings still exist | the content as received; the `overflow` values, the `@page` resource, the font |
| **against** the render | while **both sides** are in hand | what went in, against what came out |

> **This step cannot be moved later.** The *before* route stops being performable the moment the render
> runs; the *against* route stops the moment either side is discarded. After that the question has **no
> artifact left to be asked of** — which is sharper than being expensive.
>
> **The print stylesheet is not a satisfaction.** *"`overflow: visible` in place of `hidden`/`auto`"* is
> documented and real, and it is **a remedy for one mechanism**: it says nothing about the font or the
> `@page` resource, and it reports nothing about what may already have been lost.
>
> **Stop at the siting.** This skill specifies no procedure — see step 7.

**7. Aim the check by position, write the two missing procedures as missing — then stop.** *"Anything that
comes last — caveats, limits, unsupported claims, the list of what could not be established — sits closest
to the page boundary where clipping happens… the content most at risk is the content that says what the
document does not know."*

> **The selection is positional, not semantic.** The boundary has no view about hedges; it takes whatever
> is nearest it, and in an honest document those are the same lines. **What survives reads more confident
> than what was written**, and the file records no trace of the difference.
>
> **Both absences, written where the procedure would have stood:** no source states how to verify a form
> was applied correctly, *"only what the values should be"* — an absence about the **adjacent** question,
> not this one; and **no procedure is given for either detection route** — the material names the siting
> and the two acts and stops. **Both failures are live:** supplying a method presents a local invention as
> documented practice; omitting the question leaves a hole a later author fills silently.

## Worked instance — this vault, as it stands on 2026-07-28

Run against this pipeline's actual situation, and reported rather than repaired.

1. **Applicability.** This pipeline renders meeting output to a reviewable document. **Step 1 holds across
   the whole output path**, and it holds at the acceptance moment rather than on any symptom.
2. **Fence.** Named: a stage's standing over received words; what a stage hands on when it cannot finish;
   whether a file carries its glyphs; send-time channel shaping. Nothing below reaches into any of the
   four, nothing below prohibits any act, and nothing below asserts a relation to the roster's element 1.
3. **The two questions.** Separated. Whatever the render step reports here is a report about the render
   step, and it is presumed accurate.
4. **The output ruled out.** Unchanged by any deployment fact — it follows from the identity statement, not
   from this pipeline's arrangement.
5. **Mechanisms.** All three are available in this deployment's shape, and none of them is the subject.
6. **The siting — the *before* route is performable here, the *against* route has no documented method.**
   The settings that would produce the loss are inspectable before the render, so route one is available.
   Route two is named by the corpus and **no procedure for it exists in anything cited**, so it is
   available in principle and unmethodised in fact.
7. **The exposure — and this is where the deployment makes the finding sharp.** The content most at risk
   is *"the content that says what the document does not know."* The sealed Stage-2
   `## Adjudication`
   records that a REGISTERED identity of this very vault exists to make exactly that content sayable —
   *"TDMD's spine is that four absences must be SAYABLE — a requirement on what the emitted FORM can
   represent"* — while *"this candidate's subject is that a later transformation can silently UN-SAY a
   represented absence and report success."* **Recorded here as the compare-only observation Stage 2
   recorded it as, and NOT as a relation:** registry references are never ordered members, no edge was
   promoted, and none is asserted here.

**The honest outcome of the ladder:** measured against the claim, this deployment can refuse the inference
and can perform the *before* route — but the *against* route has no method in anything cited, the adjacent
question of whether a form was applied correctly is refused outright by the corpus, and the content this
pipeline is most obliged to be able to say is precisely the content positioned where it is taken first.
**The claim does not move to accommodate that.** Whether any stage also removes content deliberately is not
this skill's question, and this run **refused to seat that member and this one in any order at all.**

## Boundary

- **Not the authorship prohibition.**
  `RENDER_AUTHORSHIP_BOUNDARY`
  (the roster's element 3, minted later in this same sweep) — named here because **BO-1** requires it by
  name. That record is the prohibition: no content edit for a typographic reason, no filling of a received
  gap, three legitimate remedies. **This skill states none of it and forbids nothing.** The two are
  separated by one word — *knowing* — in Stage 2's sentence: one is *"a stage removing content deliberately
  without standing"*, the other *"a stage removing content without knowing"*, and the same sentence says
  this one *"cannot be blamed for"* that one. Both candidate edges between them were manufactured upstream
  and **HARD REJECTED in both directions** as `DirectionAmbiguous`; `precedes` and `follows` are `none`.
- **Not the roster's element 1 — and this refusal is on the record.**
  `KOREAN_TEXT_LINE_BREAKING`. The shared token is real:
  that constraint's remedy is reached for *when text overflows*, and this claim tabulates `overflow`
  clipping as a loss mechanism. The sealed Stage-3 artifact built that edge, examined it and **REFUSED**
  it —
  *"Manufacturing an edge out of a token both entries happen to use would be this stage inventing a
  relation Stage 2 declined to state… Recorded, not
  used."*
  **This skill asserts no relation to that member at all**, says nothing about Hangul, syllable blocks,
  KS X 1026 or kinsoku, and does not claim that a bad break loses content silently. That its identity file
  now exists on disk is not a licence; a neighbour pointer is a place on the line, not a relation.
- **Not font embedding.**
  `FONT_EMBEDDING_STATE`
  (ManualReview) — named here because BO-1 requires it by name. A failed embed appears here as **one row of
  three in a table of evidence**, and Stage 2 recorded that the record is larger than that row —
  *"subsetting is a SUCCESS mode with its own consequence."* **Nothing is decided about glyphs, embedding
  or subsetting**, and a deferral at a scoring seam is not converted into a verdict here.
- **Not the other partial-failure regime.**
  `INTERMEDIATE_RENDER_ARTIFACT`
  (ManualReview, Stage-2 **SPANNING** with two separation candidates, none developed here) — named here
  because BO-1 requires it by name. Stage 2 draws the line in one sentence: that record is *"what a stage
  hands on when it cannot finish"*, this one is *"what a stage hands on when it thinks it did."*
- **Not send-time adaptation.** The registered
  `OUTBOUND_CHANNEL_ADAPTER`
  (compare-only) — named here because BO-1 requires it by name. The source names the resemblance and its
  own difference in one sentence: *"the same shape as the truncation rule already settled for delivery…
  the difference between the two cases is only **where** the loss happens."* A send-time split or attach is
  a **known, reported** adaptation; this subject is a loss that **reports success.**
- **Not a prohibition and not an attribution.** No act is forbidden and no loss is traced to a decision.
  The claim is compatible with every stage behaving impeccably — that is what *without knowing* means.
- **Not a repair.** The print-stylesheet remedy is carried as a fix for **one** mechanism. No stylesheet is
  chosen, no property is set, and fixing `overflow` is not claimed to make a render complete.
- **Not an engine comparison or a deployment choice.** Which renderer, what it weighs, whether it is still
  maintained — separate subjects in the same source document, outside this span.
- **Not a claim about a file's identity or its status mark.** Whether two files are the same document, and
  who may write `APPROVED`, are neither stated nor implied here.
- **Not a verification procedure.** No check is specified, no comparison method given, no threshold set.
  **The siting is fixed; the procedure is a recorded absence**, per step 7.

**Fences discharged:** BO-1 (named at task G2, method T2, the identity's `## What it is NOT` and here — all
four required members named, on the roster / compare-only / deferred channels; **nothing prohibited,
nothing attributed to intent**) · Stage 3's REFUSED `overflow` edge (named as refused, and no relation to
the roster's element 1 asserted anywhere) · the two hard-rejected `DirectionAmbiguous` edges to element 3
(honoured — `precedes` and `follows` both `none`) · the ManualReview deferrals (2 named, 0 developed) · the
compare-only registry channel (1 named, 0 re-specified, and the worked instance's Stage-2 observation
recorded as an observation and not as an edge) · the supply fence (no comparison method, no verification
procedure, no closed mechanism list invented; two absences written where the values would have stood).

## Derivation

- Identity → `_identity/SILENT_RENDER_LOSS.md`
- Goal → `_goal/silent_render_loss_goal.md`
- Task → `_task/silent_render_loss_task.md`
- Knowledge → `_knowledge/silent_render_loss_knowledge.md`
- Method → `_method/silent_render_loss_method.md`

**Chain position.** `SequenceOrder` **2 of 3**, and the position carries **no relation**. Stage 3 states it
directly: *"With no surviving edge to constrain it, its position comes from the uniform tie-break (C1
roster index 2) and from nothing else."* The ForwardBackbone is **EMPTY** this run — 3 nodes, 0 edges, 0
promoted — so `precedes` = **`none`** and `follows` = **`none`**, while the neighbour pointers carry a real
three-node line. `sequencePrevious` = the roster's element 1, whose identity file **exists on disk** (it
was sealed earlier in this same strict-serial sweep, so that pointer resolves today); `sequenceNext` = the
roster's element 3, whose identity file is **minted later in this same sweep and does not exist on disk at
the moment this file lands** — the pointer is written to where it will be, witnessed now by the sealed
Stage-3 record
`### S3-RENDER_AUTHORSHIP_BOUNDARY`.
A neighbour pointer says where on the line a member sits; a relation field says what advances into what.
**This run the first has an answer and the second does not, and nothing was manufactured to fill it — not
even where the pointer now resolves.**

Provenance chain (resolvable): Stage 3
`## CandidateSetForStage4`
← Stage 2 `## C1`
← Stage 1 `## C0 Roster`.
Admitted spans (**THREE — this candidate is CO-SOURCED**): PRIMARY
`rendered_artifact_semantics_2026_07_28.md`
§1 **L13-L40** · `SP-rendered_artifact_semantics_2026_07_28-02` ·
`SU-rendered_artifact_semantics_2026_07_28-02`; SECONDARY
`document_render_engine_reference_2026_07_28.md`
§4 **L68-L85** · `SU-document_render_engine_reference_2026_07_28-05`; SECONDARY
`presentation_form_reference_2026_07_28.md`
**L156-L158** · `SU-presentation_form_reference_2026_07_28-07`.

This terminal skill carries `## Derivation` back to the identity and **no outgoing chain edge** — and, the
run's backbone being empty, **no outgoing backbone edge either.**
