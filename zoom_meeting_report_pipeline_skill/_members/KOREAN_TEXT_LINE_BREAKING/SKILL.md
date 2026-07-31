---
name: KOREAN_TEXT_LINE_BREAKING
description: "Fix where a line in Hangul text may and may not break, and name the setting that violates it. Korean uses spaces between words — unlike Chinese and Japanese, which do not — and does not hyphenate at line breaks, so authors choose between syllable-based wrapping and whole-word wrapping: TWO acceptable behaviours and exactly ONE forbidden one, a break inside a Hangul syllable block, which KS X 1026 (Korea's standard, first issued 2007) formalized Hangul syllable handling to prevent. The forbidden break is not a poor break: 'a syllable block is a unit; splitting it produces something that is not a word fragment but a damaged character cluster' — the failure is at the character level, not the word level. Carried in the same constraint at a different placement is kinsoku, the line-boundary prohibition (a comma or full stop must not start a line; an opening bracket or quotation mark must not be stranded at a line end), fixed for Japanese by JIS X 4051. And carried with it is the trap that makes the constraint bite: 'the CSS commonly reached for when text overflows — word-break: break-all — is exactly the setting that breaks anywhere, including inside a Hangul syllable. It solves an overflow problem by producing the one break the Korean standard exists to prevent. The overflow was a layout problem; the fix damaged the text.' Use before a form is applied to Hangul content, and again at the moment an overflow is about to be fixed by a break setting — which is the only moment the substitution is catchable, because afterwards the overflow is gone, the page looks correct, and the damage is inside a character cluster no layout review inspects. Refuses three substitutions: aiming at appearance (the failure is exactly what made the page look right), importing a CJK rule set wholesale (a script without word spaces has no whole-word wrapping to permit), and answering with word-break: auto-phrase (Chrome 119, 2023, BudouX — 'one engine's feature, dated, not a cross-engine baseline'). Does NOT state what a presentation form IS, does NOT enumerate page furniture, does NOT decide whether a file embeds its glyphs, and does NOT claim that a bad break loses content silently — that last relation was manufactured upstream from a shared 'overflow' token, examined, and REFUSED."
---

# KOREAN_TEXT_LINE_BREAKING

Fix where a line in Hangul text may break, and stop at the constraint. The source declares its own scope
before it states anything:

> *"This section is load-bearing for a Korean-language report and **has no Latin-text equivalent**."*

What Korean does:

> - *"Korean **uses spaces between words** — unlike Chinese and Japanese, which do not."*
> - *"Korean **does not hyphenate** at line breaks."*
> - *"Authors choose between **syllable-based wrapping** and **whole-word wrapping**. Syllable-based
>   wrapping is common, *especially in fully justified text*."*
> - *"**KS X 1026** (Korea's standard, first issued 2007) formalized Hangul syllable handling **to prevent
>   breaks inside a syllable**."*

And the conclusion the source draws itself:

> *"So there are two acceptable Korean behaviours (break between words, or break between syllables) and one
> unacceptable one: **breaking inside a Hangul syllable**. A syllable block is a unit; splitting it produces
> something that is **not a word fragment but a damaged character cluster**."*

And the trap that makes all of it a check on a **setting** rather than a thing to know:

> *"The practical trap: the CSS commonly reached for when text overflows — `word-break: break-all` — is
> exactly the setting that breaks anywhere, including **inside** a Hangul syllable. It solves an overflow
> problem by producing the one break the Korean standard exists to prevent. **The overflow was a layout
> problem; the fix damaged the text.**"*

**The trap is the spine.** Nobody sets out to break a syllable. `break-all` is what a capable person reaches
for when a column overflows, it works, and the page afterwards looks right — better than before. This skill
fixes the break positions and then stops: **it does not say what a form IS**, and **it does not repair the
layout** — the overflow is a layout problem and remains one.

## When to use it (and when NOT to)

- **Use** before a form is applied to any Hangul-bearing content.
- **Use at the moment an overflow is about to be fixed by a break setting.** This is the use step 6 exists
  for, and **the only moment the substitution is catchable** — afterwards the overflow is gone, the page
  looks correct, and the evidence is inside a character cluster.
- **Use** when reviewing a stylesheet, a print profile or a template that will carry Korean text, since the
  setting outlives the document it was added for.
- **Do NOT use** to decide what a presentation form IS or whether it is separable from content — that is
  `PRESENTATION_FORM`,
  a Stage-2 ManualReview record.
- **Do NOT use** to decide what a page's repeating parts are — that is
  `PAGE_FURNITURE`,
  likewise ManualReview.
- **Do NOT use** to decide whether a rendered file carries its own glyphs — that is
  `FONT_EMBEDDING_STATE`,
  likewise ManualReview.
- **Do NOT use** to claim that a bad break loses content silently. That relation was **refused** upstream;
  see Boundary.

## Steps (ordered — the same-constraint fold at 5, the dated setting test at 6)

**1. Establish the line carries Hangul, and refuse the imported rule set.** The constraint is about **a
line**, not a document, so a mixed-script line is in scope.

> **Refuse the wholesale CJK rule set.** Korean *"uses spaces between words — unlike Chinese and Japanese,
> which do not"*, and word spaces are what make whole-word wrapping available at all; a rule set from a
> space-less script silently deletes one of the two permitted behaviours. **And refuse hyphenation** —
> *"Korean does not hyphenate at line breaks."* It is the Latin reflex, and the source removes it flatly.

**2. Fence, before authoring.** Out of scope, by name: what a presentation form IS; what page furniture is
made of; whether a file embeds its glyphs. And out of scope by refusal: any claim that a bad break loses
content silently. A fence written afterwards is a retraction — and with no neighbouring constraint to push
back, nothing else will catch the sprawl.

**3. State where a line MAY break — two positions, as a choice.** **Between words**, or **between syllable
blocks**. Syllable-based wrapping is *"common, especially in fully justified text."*

> **Do not elect a winner.** The source names both acceptable and attaches to one only an observation about
> where it is common. Picking one makes conforming documents fail. And permission comes first for a
> practical reason: a prohibition with no sanctioned alternative leaves the operator with an overflowing
> column and nowhere to go.

**4. State where a line MAY NOT break, and attach the standard.** **Inside a Hangul syllable block** —
**KS X 1026** (2007), which formalized syllable handling *"to prevent breaks inside a syllable."*

> **State the failure at the character level, not the word level.** *"Not a word fragment but a damaged
> character cluster."* Said as *the word got split*, this is an aesthetic defect that trades against a
> deadline. Said as the source says it, it is a different kind of fact — which is why a national standard
> exists rather than a style-guide entry. **And never state the prohibition without its standard**;
> unattached, it is one party's opinion about legibility.

**5. State the boundary prohibition — the SAME constraint, at the line's two ends.** Kinsoku: a comma or
full stop must not start a line; an opening bracket or quotation mark must not be stranded at a line end.
Categories fixed for Japanese by **JIS X 4051** (*kinsoku shori*, 禁則処理).

| placement | prohibited | authority |
|---|---|---|
| **inside** a syllable block | a break within the block | **KS X 1026** (Korea, 2007) |
| at the line's **two ends** | a comma or full stop starting a line; an opening bracket or quotation mark stranded at a line end | **JIS X 4051** (Japan) |

> **One constraint, two placements — not two topics.** That separation was run upstream and rejected:
> *"both sub-rules have the same role… the same scope… the same outcome"*, **0 fragments generated.** And
> **do not produce a kinsoku character table** — the source gives categories and two examples; a table is
> supplied rather than admitted.

**6. Ask the setting question — at the overflow moment, of the FORM and not of the page.**

**The one question: *when this text overflows its column, what breaks it?*** If the answer is
`word-break: break-all`, the answer is the violation.

> **This step cannot be moved later.** After the fix, the overflow is gone and **the page looks correct** —
> the column is clean, nothing spills, and what changed is inside a character cluster no layout review
> inspects. *"The overflow was a layout problem; the fix damaged the text"*, and only the first half of that
> is visible in the artifact.
>
> **`break-all` is the common instance, not the constraint.** Another property, an engine default, a
> hand-rolled truncation or a hard-wrapping editor produces the same forbidden break with the named token
> nowhere in the file. **And `word-break: auto-phrase` is not an answer**: *"one engine's feature, dated,
> not a cross-engine baseline"* — a capability of one renderer at one version, not a satisfaction of a
> constraint fixed by a standard.
>
> **Stop at the identification.** The overflow is a layout problem and stays one; this skill chooses no
> column width, font size or page geometry — and could not, because the measure that would settle it is a
> recorded absence (step 7).

**7. Write the two missing values as missing — then stop.** No Hangul line-length measure: *"the 50–75
character line-length range comes from Latin reading research; the sources found here do not give an
equivalent measure for Hangul, whose character density per line differs."* No verification procedure: *"no
source states how to verify a form was applied correctly — only what the values should be."* **Both failures
are live:** supplying either presents a local invention as documented practice; omitting either leaves a
hole a later author fills silently.

## Worked instance — this vault, as it stands on 2026-07-28

Run against this pipeline's actual situation, and reported rather than repaired.

1. **Applicability.** This pipeline produces Korean-language meeting output. **Step 1 holds across the
   whole output path**, not for an edge case, and it holds line by line even where a line mixes scripts.
2. **Fence.** Named: the presentation-form layer, page furniture, and font embedding — all three Stage-2
   ManualReview records. Nothing below reaches into any of the three, and nothing below asserts a relation
   to the roster's element 2.
3. **Permitted positions.** Both remain available here: Korean's word spaces are a property of the script,
   not of the deployment.
4. **Forbidden position.** A break inside a syllable block, per KS X 1026. Unchanged by any deployment
   fact.
5. **Boundary prohibition.** Applies at every line end in every rendered form the pipeline emits — screen
   HTML, print PDF, a plain-text mail body are *"three presentations of one content"*, and each has line
   ends.
6. **The setting question — the trap is LIVE here, and the preventing measure is UNAVAILABLE.** The corpus
   supplies **no Hangul column measure**, so a column width for Korean text cannot be derived from anything
   cited. That makes overflow the **expected condition rather than an edge case** — and overflow is
   precisely what `break-all` is reached for. **The trap's trigger is standing, not occasional.**
   Identified before the setting is chosen, which is the only moment it could have been.
7. **Verification.** The corpus supplies **no way to verify a form was applied correctly**, so the check
   cannot be relocated to the rendered artifact even in principle. This is not a preference for
   setting-side checking; **the artifact-side check does not exist in anything cited.**

**The honest outcome of the ladder:** measured against the constraint, this deployment can state where a
Hangul line may break and can refuse the setting that violates it — but the measure that would prevent the
overflow is a recorded absence, and the procedure that would confirm compliance after the fact is another
one. **The constraint does not move to accommodate that.** Whether a bad break also loses content silently
is not this skill's question, and this run **refused to assert that it does.**

## Boundary

- **Not the presentation form.**
  `PRESENTATION_FORM`
  (Stage-2 ManualReview, deferred at a scoring seam) — named here because **BO-3** requires it by name.
  That record is the LAYER; the relation Stage 2 stated runs the other way — this is *"a script constraint
  the layer must obey"* — and naming the layer you constrain is not describing it. Stage 2 found it
  **SPANS** three claims and generated three separation candidates; **none is developed here.**
- **Not page furniture.**
  `PAGE_FURNITURE`
  (ManualReview) — named here because BO-3 requires it by name. **No page part is enumerated.** A break
  constraint applies to a line wherever the line sits.
- **Not font embedding.**
  `FONT_EMBEDDING_STATE`
  (ManualReview) — named here because BO-3 requires it by name. **Nothing is decided about glyphs,
  embedding or subsetting.** A block that was broken was rendered; a block whose font did not embed was
  not.
- **Not the claim that a bad break loses content silently — and this refusal is on the record.** The shared
  token is real: this constraint's remedy is reached for *when text overflows*, and the roster's element 2
  tabulates `overflow` clipping as a loss mechanism. The sealed Stage-3 artifact built that edge, examined
  it, and **REFUSED** it —
  *"Manufacturing an edge out of a token both entries happen to use would be this stage inventing a
  relation Stage 2 declined to state… Recorded, not
  used."*
  **This skill asserts no relation to that member at all.**
- **Not a page measure.** Margins, line length, line spacing, font size, alignment, and the interlock among
  them (*"two of the three fix the third"*) are a different subject in the same document. A break
  constraint says where a line may end, not how long it should be.
- **Not a browser capability.** `word-break: auto-phrase` is carried only as the source bounds it: *"one
  engine's feature, dated, not a cross-engine baseline."*
- **Not a rule for Chinese or Japanese text.** The contrast is used only to fix what Korean does; **no rule
  for setting either script is stated here.**
- **Not a verification procedure, and not a Hangul column width.** Both carried as recorded absences, per
  step 7.

**Fences discharged:** BO-3 (named at step 2 and again here, all three required members named on the
deferred channel) · Stage 3's REFUSED `overflow` edge (named as refused, and no relation to the roster's
element 2 asserted anywhere) · the ManualReview deferrals (3 named, 0 developed — a deferral at a scoring
seam is not converted into a verdict here) · the supply fence (no kinsoku table, no Hangul measure, no
check procedure invented; two absences written where the values would have stood).

## Derivation

- Identity → `_identity/KOREAN_TEXT_LINE_BREAKING.md`
- Goal → `_goal/korean_text_line_breaking_goal.md`
- Task → `_task/korean_text_line_breaking_task.md`
- Knowledge → `_knowledge/korean_text_line_breaking_knowledge.md`
- Method → `_method/korean_text_line_breaking_method.md`

**Chain position.** `SequenceOrder` **1 of 3**, and the position carries **no relation**. Stage 3 states it
directly: *"Its position is fixed entirely by the declared uniform tie-break (smallest C1 roster index)…
**Position 1 is not primacy.**"* The ForwardBackbone is **EMPTY** this run — 3 nodes, 0 edges, 0 promoted —
so `precedes` = **`none`** and `follows` = **`none`**, while the neighbour pointers carry a real three-node
line: `sequencePrevious` = **`none`** (first on the line) and `sequenceNext` = the roster's element 2, whose
identity file is **minted later in this same strict-serial sweep and does not exist on disk at the moment
this file lands** — the pointer is written to where it will be, witnessed now by the sealed Stage-3 record
`### S3-SILENT_RENDER_LOSS`.
A neighbour pointer says where on the line a member sits; a relation field says what advances into what.
**This run the first has an answer and the second does not, and nothing was manufactured to fill it.**

Provenance chain (resolvable): Stage 3
`## CandidateSetForStage4`
← Stage 2 `## C1`
← Stage 1 `## C0 Roster`.
Admitted span (ONE, and the whole of it):
`presentation_form_reference_2026_07_28.md`
§3 **L67-L99** · `SP-presentation_form_reference_2026_07_28-04` ·
`SU-presentation_form_reference_2026_07_28-04`.

This terminal skill carries `## Derivation` back to the identity and **no outgoing chain edge** — and, the
run's backbone being empty, **no outgoing backbone edge either.**
