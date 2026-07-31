---
name: FONT_EMBEDDING_STATE
description: "Fix whether a rendered file is self-sufficient for its own glyphs — ONE property with three positions, read where the artifact records it. 'A PDF may embed a font, embed a subset of it, or merely reference it by name.' A referenced font 'is not in the file. Whether the document renders correctly then depends on what is installed where it is opened' — the dependency is RELOCATED outside the artifact, not damaged, so the same file is correct in one place and not in another with nothing about it having changed. The state is written in the artifact's own metadata, not diagnosed from output: 'in a PDF viewer, referenced fonts are the ones without the (Embedded) or (Embedded Subset) marker in Document Properties' — a three-position vocabulary matching the three states, which means reading it establishes a state and never a fault. Subsetting is a SUCCESS mode with its own consequence and NOT a weaker embed: it 'ships the glyphs actually used, under a custom font name — so your version of the font is used for viewing and printing rather than the recipient's or the print service's', so two files that look identical may be committed to two different typefaces. CJK specifically: 'PDF 1.3 added CID fonts for large character sets with 16-bit encoding. Korean is a supported CJK configuration' — so this is no format limitation — and the documented failure modes when embedding goes wrong are 'garbled characters and, in at least one reported case, all text invisible', a bound kept at one reported case and never generalised. The stake is categorical, not graded: 'for a Korean-language document, whether the font is embedded is not a quality setting. It decides whether the recipient sees the document at all.' Use wherever a file is about to be treated as delivered and what its legibility depends on is not yet settled — never from the rendered page, since a referenced file renders perfectly wherever the font happens to be installed, including on the machine that made it. DESCRIBES A STATE AND PRESCRIBES NOTHING: it does not say a font must be embedded, does NOT claim anything was lost or that a render lost something, sites no detection, decides no conformance profile, chooses no engine, and says nothing about where a line may break."
---

# FONT_EMBEDDING_STATE

Fix which of three positions a file occupies on one self-sufficiency property, and stop at what that
position fixes. The source states the whole axis in one line:

> *"A PDF may **embed** a font, embed a **subset** of it, or merely **reference** it by name."*

One question — *does this file carry the glyph program it needs?* — answered three ways. Every line below
is that question worked out.

## The three positions, and what each one fixes

| position | what is in the file | what legibility then depends on | its own consequence |
|---|---|---|---|
| **embedded** | the font's glyph program | **the file** | — |
| **embedded subset** | *"the glyphs actually used, under a custom font name"* | **the file** | **your** version of the typeface — for viewing **and printing**, rather than the recipient's or the print service's |
| **referenced** | the font's **name** | *"what is installed where it is opened"* | the dependency sits **outside** the artifact |

**Two of the three are not failures**, and a pass/fail reading gets both wrong. A referenced file is not
defective; it is a **request** — satisfiable where the font is installed, unsatisfiable where it is not.
The same file is correct in one place and not in another and nothing about it changed in between.

**And subsetting is a success mode, not a weaker embed.** The glyphs actually used **are in the file**;
self-sufficiency holds. What it costs is different in kind:

> *"**Subsetting** ships the glyphs actually used, under a custom font name — so **your** version of the
> font is used for viewing and printing rather than the recipient's or the print service's."*

Not size, not risk — **whose typeface the artifact carries.** Two files may look identical on screen today
and be committed to two different typefaces. Stage 2 fixed this reading before the closure could get it
wrong: subsetting is *"a **SUCCESS mode with its own consequence**"*,
which is why this record is larger than the single failed-embed row it occupies in a neighbour's evidence
table.

## The state is written in the file, not read off the page

> *"In a PDF viewer, referenced fonts are the ones **without** the '(Embedded)' or '(Embedded Subset)'
> marker in Document Properties."*

**A three-position vocabulary matching the three positions** — present in two forms, absent in the third.
Reading it establishes a **state**, never a fault, and it is not a check on output.

**This is why the page proves nothing.** A referenced file renders perfectly wherever the font happens to
be installed, **including on the machine that produced it**. *The preview looked fine* is a claim about a
rendering; it is not an answer to this question.

## CJK, the two failure modes, and the bound on the second

> *"**CJK specifically**: PDF 1.3 added **CID fonts** for large character sets with 16-bit encoding. Korean
> is a supported CJK configuration. Documented failure modes when embedding goes wrong are **garbled
> characters** and, **in at least one reported case**, **all text invisible** in the output."*

- **The format is not the obstacle.** Korean is *a supported CJK configuration*. This closes the reading in
  which the state is a limitation of PDF.
- **Two documented failure modes**, and they belong to embedding *going wrong* — not to any of the three
  positions as such.
- **The second carries its evidence bound and the bound is kept.** *"In at least one reported case."* One
  reported case is held as one reported case: **no rate, no tendency, no typical outcome.**

## The stake — categorical, and scoped

> *"So for a **Korean-language document**, whether the font is embedded **is not a quality setting**. It
> decides **whether the recipient sees the document at all**."*

*Not a quality setting* removes the whole better/worse axis the question would otherwise sit on. What
replaces it is legibility as such, **at the recipient's end**.

**The scope is the source's, in both directions.** The trichotomy is stated of *a PDF*, generally; the
stake is stated of *a Korean-language document*. Neither is stretched to cover the other.

## When to use it (and when NOT to)

- **Use** wherever a file is about to be treated as delivered and what its legibility depends on has not
  been settled.
- **Use** to settle **which position** a file occupies — from the artifact's own metadata.
- **Do NOT use** it from the rendered page. The page is the wrong subject, and a working render is
  compatible with every one of the three positions.
- **Do NOT use** it to find out whether anything was lost. It supplies no detection and makes no claim
  about loss.
- **Do NOT use** it to decide which position a file *should* be in. It describes a state and prescribes
  nothing.

## Steps

1. **Fix the subject at the file, not at the page.** Ask what the file contains. Make no statement about
   what the output shows, whether anything is absent from it, or whether the render reported success.
2. **Discharge the fences, by act rather than by omission.** BO-1's named member; BO-2's named member and
   the *which failure is this* answer; BO-3 **in both directions**; the three remaining ManualReview
   deferrals named and not developed.
3. **Read the axis before reading any position on it.** One property, three positions, no ranking. A
   position named before the axis is fixed is only a label.
4. **Read the state where the artifact records it.** The Document Properties marker. This is a reading, not
   a check, not a validation and not a detection.
5. **Settle what each position fixes — three settlements, no verdicts.** Do not grade them, and do not drop
   the subset commitment: *your* version of the typeface, for viewing **and printing**.
6. **Carry the CJK material and the stake at the source's own weights.** Format not an obstacle · two
   failure modes belonging to embedding going wrong · the invisible-text mode at one reported case · the
   stake categorical and scoped to a Korean-language document.
7. **Write the three absences where the answers would have stood, and exit.** No cause and no procedure ·
   no reader for the marker · the one-case bound kept. Invent none of them, and **borrow none of them from
   a neighbour's evidence.**

## Worked instance

**A Korean-language PDF has been produced and is about to be treated as delivered.**

- *Step 1* — the question is what this file carries, not what the last preview looked like.
- *Step 2* — this is not a claim that anything was lost, not a claim about where lines may break, and not a
  decision about which profile the file takes; and this record's own admission settles nothing about the
  profile record.
- *Step 3* — the file sits somewhere on one axis with three positions.
- *Step 4* — Document Properties reads **(Embedded Subset)**. Read, not diagnosed.
- *Step 5* — the glyphs actually used are in the file, so legibility depends on the file; **and the file is
  committed to this sender's version of the typeface, for viewing and for printing, rather than the
  recipient's or the print service's.** A settlement, not a defect.
- *Step 6* — Korean is a supported CJK configuration, so the format is not in the way; the two documented
  modes belong to embedding going wrong; the invisible-text mode stands at one reported case; and for this
  document the state is not a quality setting.
- *Step 7* — nothing admitted says what would have put this file in a different position, nobody is named
  as the reader of the marker, and the invisible-text mode is carried at its one reported case. **All three
  written as absences.**

## Recorded absences — carried, not filled

- **No cause and no procedure.** The source says what happens *when embedding goes wrong* and never what
  going wrong consists of, what produces it, or what prevents it. No configuration, no remedy, no advance
  warning is supplied anywhere in the admitted material.
- **The readable marker has no reader.** Where the state is visible is named; **when it is read, by whom,
  and what follows a `referenced` reading are not stated.** The state is established as inspectable; no
  inspection is sited.
- **The one-case bound is kept as a bound.** *"In at least one reported case, all text invisible."* How
  often, under what conditions, with which engines — not stated, and not supplied here.

## Boundary — what this skill is NOT

- **Not `SILENT_RENDER_LOSS`** (REGISTERED, compare-only; named
  because **BO-1** requires it by name). That record's subject is a transformation that **reports success
  and still lost content**, undetectably in its own output. **Nothing here says content went missing**, no
  loss mechanism is named, no detection is sited, and the Document Properties marker is **not** offered as
  one. A failed embed appears there as one row of a three-row evidence table; **that row is that record's,
  and the loss claim is cited here as a neighbour and never asserted** — which is BO-1's instruction
  verbatim: *"The closure may cite the loss claim as a neighbour; it may not assert it."* The frozen bytes
  disown this ground themselves — *"**NOT `FONT_EMBEDDING_STATE`** … **This file decides nothing about
  glyphs**"* — and **that disownment is honoured in the direction it runs**: it refutes duplication, and it
  is not read as a licence to take the neighbouring claim.
- **Not `KOREAN_TEXT_LINE_BREAKING`** (REGISTERED,
  compare-only; named because **BO-2** requires it by name). Its own bytes draw the line and BO-2 requires
  this skill to say which side it is on: *"A syllable block that is broken **was rendered**; a syllable
  block whose font did not embed **was not.** Those are **different failures**."* **This is about the
  second.** Nothing here concerns where a line may break, Hangul syllable-block integrity, KS X 1026,
  kinsoku, wrapping, justification or the overflow setting. A shared domain is not a shared grain.
- **Not `RENDERED_ARTIFACT_PROFILE`**
  (Stage-2 **ManualReview**; named because **BO-3** requires it by name) — drawn from unit **-07** of the
  *same source document* as this skill's unit **-06**, which is exactly why it is fenced. **No conformance
  profile is decided here**: nothing about PDF/A, PDF/UA, PDF/A-3a, archival restriction, tagging, WCAG or
  accessibility. Stage 2 refused the adjacency on the material's own terms — the profile mechanisms
  *restrict the features permitted* and *require the page content be TAGGED* and say **nothing about
  fonts**, so no admitted evidence links
  them — and
  they sit in different Stage-1 units, so no Merge was ever eligible. **BO-3's second direction, stated
  because it is the one nobody looks for:** this candidate being admitted while that record stays deferred
  is a fact about **that record's own blockers**, and **this closure does not present itself as having
  settled the profile question.**
- **Not `RENDER_ENGINE_SELECTION_BASIS`**
  (Stage-2 ManualReview) — no engine is chosen, and nothing here says which renderer embeds correctly or
  that any does.
- **Not `PRESENTATION_FORM`**
  or **`PAGE_FURNITURE`**
  (both Stage-2 ManualReview) — nothing here says what a form is, what it contains, or whether typeface
  selection belongs to it.
- **Not `RENDER_AUTHORSHIP_BOUNDARY`** (REGISTERED,
  compare-only) — **this skill prohibits nothing and binds no stage.** *Not a quality setting* says what
  kind of thing the state is; it does not say which state to be in.
- **Not a procedure, and not a diagnosis.** No cause of a failed embed is named, no configuration is given,
  and no way to tell in advance is supplied — because none is in the admitted material.
- **Not a claim about documents the source does not speak for.** The stake is stated of a Korean-language
  document and is not extended; the trichotomy is stated of a PDF and is not narrowed.

**Fences discharged:** BO-1 (named at task G2, method T2, the identity's `## What it is NOT` and here;
glyph self-sufficiency stated **as a state of the file**, the loss claim cited as a neighbour and **never
asserted**, no detection sited, the marker explicitly not offered as one) · BO-2 (named on all four
surfaces; **the question *which failure* answered explicitly**; nothing taken from line breaking, wrapping
or overflow) · BO-3 **in both directions** (no profile decided; **and this admission declared not to have
settled the deferred neighbour**) · the ManualReview deferrals (4 named — `RENDERED_ARTIFACT_PROFILE`,
`RENDER_ENGINE_SELECTION_BASIS`, `PRESENTATION_FORM`, `PAGE_FURNITURE` — 0 developed, 0 converted into a
verdict) · the compare-only registry channel (3 named, 0 re-specified) · the supply fence (no cause, no
procedure, no reader, no frequency invented; **zero out-of-span material borrowed**, including the
better-evidenced invisible-text material sitting in a frozen neighbour's loss table; three absences written
where the answers would have stood).

## Derivation

- Identity → `_identity/FONT_EMBEDDING_STATE.md`
- Goal → `_goal/font_embedding_state_goal.md`
- Task → `_task/font_embedding_state_task.md`
- Knowledge → `_knowledge/font_embedding_state_knowledge.md`
- Method → `_method/font_embedding_state_method.md`

**Chain position.** `SequenceOrder` **1 of 1** — the roster is a **SINGLETON**, and first and last are the
same fact. Stage 3 states it: *"First because nothing precedes it; last because nothing follows it; the
same fact from both
ends."*
The `ForwardBackbone` is **EMPTY** — 1 node, 0 arcs, 0 promoted — so `precedes` = **`none`** and `follows`
= **`none`**, and **both neighbour pointers are `none` as well**: `sequencePrevious` because nothing
precedes, `sequenceNext` because nothing follows. **All four relation fields carry the declared token, and
that is the only shape a singleton can have.** `none` is the declared form for an absent relation — not a
bare name, and not a link this member failed to write. **No neighbour was invented**, and this closure
leaves **no dated forward reference behind**: every link in its six files resolves at the moment of
landing.

**A one-element roster is a legitimate run, not a degraded one.** Stage 2 settled **40** of 41 C0 members
to `ManualReview` at a score-gated seam and promoted **1**; Stage 3 refused to admit the excluded
neighbours as waypoints. The line is short because the seam held.

Provenance chain (resolvable): Stage 3
`## CandidateSetForStage4`
← Stage 2 `## C1` row 1
← Stage 1 `## C0 Roster`
row 27. Admitted span (**ONE — this candidate is SINGLE-SOURCED**):
`document_render_engine_reference_2026_07_28.md`
§5 **L86-L103** · `SP-document_render_engine_reference_2026_07_28-06`.
`derivedFromSourceSpanSecondary` is **`none`** because no secondary span was admitted — Stage 1 recorded
that this candidate *"receive[s] no span at all from the three new origins"* — and **the ground of its
promotion is registry growth, not this cycle's new corpus.**

This terminal skill carries `## Derivation` back to the identity and **no outgoing chain edge** — and, the
run's backbone being empty and the roster a singleton, **no outgoing backbone edge either.**
