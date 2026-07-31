---
name: TRANSCRIPT_DERIVED_MINUTES_DRAFT
description: "Fix what a pipeline may honestly emit toward a minutes record — a DRAFT record of the acts a body APPEARS to have taken, derived from a recognizer's hypothesis of what was said, each entry stating what it stands on, official of nothing until the body approves it, in a form ABLE TO SAY four specific absences rather than leave them blank. The four, each paired with the state it must be distinguishable from: no decision was recorded (distinct from no decision section was produced) · this action item has no identified owner (distinct from omitting the item) · this speaker could not be identified (the transcript upstream may carry no speaker at all) · attendance is not derivable from the audio (presence is not a property of a mixed recording). The word 'able' is load-bearing: each of the four names a state a normal output form has nowhere to put, and a generator handed a required field with no grounds to fill it does not leave it blank — it fills it. The premise underneath is that no documented output form has a field for the reliability of its own source, because all of them presuppose a human author who knew what they heard, and no source documents how to derive any of these forms from a transcript at all. The defeater here is standing, not accuracy: not 'the model may be wrong' but 'no writer can make this official' — so a flawless emission is still official of nothing, and a system that emits 'the minutes' is naming something it cannot make. Use whenever a pipeline is about to emit a meeting record, or a form for one is being designed or reviewed. Refuses three substitutions: aiming at accuracy (accuracy is not the axis and the aim's own noun is unavailable), flagging uncertainty (three of the four absences are not uncertainty at all), and relying on human review (review reads the emitted form, so whatever the form could not represent is already gone — and review is not approval). Does NOT restate what a deliberative record IS, does NOT specify the approval act, does NOT bound what a transcript LINE supports, and does NOT design a review gate — it names those bounds and quantifies over them."
---

# TRANSCRIPT_DERIVED_MINUTES_DRAFT

Fix what a pipeline may honestly emit toward a minutes record, and stop at the object's specification. The
source assembles everything before it and then writes the object out rather than describing it:

> *"Assembling §1–§7, the strongest honest thing a pipeline can emit from a recording is:*
>
> *a **draft** record of the acts this body appears to have taken, derived from a recognizer's hypothesis
> of what was said, listing for each entry what it is standing on — **not** the minutes, and official of
> nothing until the body approves it."*

And then, separately, *"the things it must be able to say, rather than leave blank"*:

> - *"no decision was recorded — distinct from *no decision section was produced*"*
> - *"this action item has no identified owner — distinct from *omitting the item*"*
> - *"this speaker could not be identified — the transcript upstream may carry no speaker at all"*
> - *"attendance is not derivable from the audio — presence is not a property of a mixed recording"*

And the premise that makes all of it a requirement on the FORM:

> *"**None of the three forms has a documented field for the reliability of its own source.** They
> presuppose a human author who knew what they heard."* — *"**No source here says how to derive any of
> these three forms from a transcript.**"*

**The word "able" is the spine.** Each of the four names a state a normal output form has nowhere to put,
and a generator handed a required field and no grounds to fill it **does not leave it blank — it fills
it.** So the requirement lands on expressive power before it lands on anybody's diligence. This skill
fixes the object and then stops: **it does not say what the record IS**, and **it cannot confer standing on
anything** — *"no writer can make this official."*

## When to use it (and when NOT to)

- **Use** when a pipeline is about to emit a meeting record of any kind.
- **Use** when a **form** for such an output is being designed or reviewed — this is the use the pair test
  at step 5 exists for, and the one a completeness review passes right over.
- **Use** at the moment somebody proposes calling the output *the minutes*. **That is the moment the
  standing claim is made**, and it is made in a filename.
- **Do NOT use** to decide what a deliberative record IS, or what may not go in one — that is
  `MEETING_MINUTES_RECORD`, this chain's `follows`, sealed
  earlier in this same sweep.
- **Do NOT use** to decide what any transcript line is worth as evidence. That is the registered
  `TRANSCRIPT_EVIDENCE_CLAIM`, named by BO-2 as a compare-only bound.
- **Do NOT use** to design a review or approval step. That is a deployment component
  (`HUMAN_REVIEW_APPROVAL_GATE`, registered) and it is not the body's act.

## Steps (ordered — the form test at 5, the dated hunt at 6)

**1. Name the object at its level, and refuse the name it will be given.** *A draft record of the acts the
body **appears** to have taken, derived from a recognizer's hypothesis of what was said.* Two words carry
the level — **draft** and **appears** — and neither is hedging: one fixes standing, the other fixes what is
being claimed about the acts.

> **Refuse *the minutes*.** *"A system that emits 'the minutes' is naming something it cannot make."* And
> refuse both collapses: *a summary of the transcript* drops to the line level, *the record of the meeting*
> jumps to the record level. The object is the one in between.

**2. Fence, before authoring.** Out of scope, by name: what the record IS; what a transcript LINE supports;
and any review gate. A fence written afterwards is a retraction of text already on the page.

**3. Declare the standing, and name the defeater correctly.** **Official of nothing until the body approves
it.** The defeater is **not** *the model may be wrong* but ***no writer can make this official***.

> **Do not phrase standing as a quality caveat.** *"May contain errors"* is a different claim, it shrinks
> with better work, and it invites the one response — improve the model — that leaves the real defeater
> exactly where it was. And **do not name a deployment's review step as the approval**: the corpus locates
> the act in *"parties who were present"*, on *"a different clock."*

**4. Require the per-entry standing-on, at the grain that travels.** Every entry states what it stands on.
**Test it by lifting one entry out of the document and reading it alone** — if what it rests on lived in a
header or a banner, the requirement is not met, because lifting entries out is precisely what happens to
them.

**5. Run the pair test — and ask it of the FORM, not of the text.**

| # | must be sayable | must be distinguishable from |
|---:|---|---|
| 1 | *no decision was recorded* | *no decision section was produced* |
| 2 | *this action item has no identified owner* | *omitting the item* |
| 3 | *this speaker could not be identified* | a named speaker |
| 4 | *attendance is not derivable from the audio* | an attendance list |

> **This is the step that makes the whole skill checkable, and it is the step that gets skipped**, because
> a document can pass a completeness review and fail every pair. *"We write 'unknown' there"* is not a yes
> unless *unknown* is distinguishable from *not generated* **and** from *none exists* — three states, not
> two. And a confidence score cannot carry pairs 3 and 4: **there is no low-confidence version of *there is
> no speaker channel*.**

**6. Hunt the ungroundable required fields — BEFORE emitting.** Walk the form's required fields against
what the capture actually carries, and mark every field that must be filled and cannot be grounded.

> **This step cannot be moved later.** After emission an invented value and a derived value are **the same
> string**. No artifact-side test separates them and no reviewer can perform one. The only moment the
> question is answerable is before the field is filled.

**7. Write the missing derivation procedure as missing.** *"No source here says how to derive any of these
three forms from a transcript. They describe the artifacts, produced by people who were present."* **Both
failures are live:** supplying a procedure presents a local invention as documented practice; omitting the
question leaves a hole a later author fills silently.

**8. State the specification — then stop.** An object: level, standing, per-entry obligation, expressive
power. No pipeline, no schema, no score, and nothing about what any transcript line is worth.

## Worked instance — this vault, as it stands on 2026-07-27

Run against this pipeline's actual deployment, and reported rather than repaired.

1. **Level.** The available input is a transcript; the intended output has been called *minutes*. **Step 1
   fails on the name as posed** — the object that can honestly be emitted is a draft of apparent acts.
2. **Fence.** Named: the record standard (sealed as element 1 of this same roster), the line-evidence
   identity, and the review gate. Nothing below reaches into any of the three.
3. **Standing.** Nothing this pipeline emits is official, at any quality.
4. **Per-entry standing-on.** No inherited form in this vault carries the field; it has to be added.
5. **Pair test — 2 of 4 permanently live, 1 unrepresentable.**
   - **Pair 3 — live, and standing rather than occasional.** The capture is a **single mixed loopback
     stream carrying no speaker attribution at all**. *This speaker could not be identified* is therefore
     the condition of **every** entry, not an occasional per-entry outcome.
   - **Pair 4 — live, and true of the capture itself.** *Attendance is not derivable from the audio*,
     exactly as the corpus states the reason: *"presence is not a property of a mixed recording."*
   - **Pair 1 — not representable in the vault's registered report shape.** That shape carries an executive
     summary plus judged sections — one slot where the pair needs two states — so *no decision was
     recorded* and *no decision section was produced* are **not distinguishable** in it. Reported; the
     schema is not modified from here.
   - **Pair 2 — representable in principle**, and it is the one where the record standard's own line bites:
     **"An action item with no owner is not a weaker action item. It is a sentence."**
6. **Ungroundable required fields.** Any form used here that **requires** a speaker per entry or an
   attendance list has fields that can only be filled by invention. **Two manufacturing sites, identified
   before emission** — which is the only moment they could have been.
7. **Derivation procedure.** None is documented. Whatever this pipeline does is a local invention, recorded
   as one.

**The honest outcome of the ladder:** measured against the specification, this deployment can emit a draft
of apparent acts — but two of the four absences are permanently live in it, a third has nowhere to be
recorded in the vault's registered report shape, and two required-field sites can only be filled by
invention. **The specification does not move to accommodate that.** What the record itself must be is not
this skill's question; it is this chain's `follows`, and it was settled before this one was authored.

## Boundary

- **Not the record standard.** `MEETING_MINUTES_RECORD` —
  named here because **BO-2** requires it by name. The seam is a negation, and a negation is a distinctness
  statement: this object is *"an attempt at, and explicitly not"*, the minutes. The 4-DIAG sweep classified
  the pair **`IndependentSkillSurface`**; the inverse edge was **hard-rejected** upstream as a
  `DuplicateInverseEdge`, on the ground that a pipeline emitting a draft *does not produce* a minutes
  record. **The prohibition list is not re-derived here.**
- **Not what a transcript LINE supports.** `TRANSCRIPT_EVIDENCE_CLAIM`, registered — named here because
  BO-2 requires it on the compare-only channel. This skill bounds an emitted **record**; each entry must
  **carry** what it stands on, and **what that support is worth is entirely that identity's.**
- **Not a review or approval gate.** `HUMAN_REVIEW_APPROVAL_GATE`, registered — named here because BO-2
  requires it on the compare-only channel. A gate is a deployment component; **the existence of a review
  step is not the body's vote.**
- **Not the approval act.**
  `RECORD_OFFICIALIZATION_ACT`
  is a ManualReviewSet record, never an ordered member, and per Stage 3 *"unusable even as a waypoint."*
- **Not the hazard set.**
  `MACHINE_DRAFTED_RECORD_HAZARD`
  (ManualReview) — no hazard is enumerated here, and none of the four is this object's defeater.
- **Not a schema.** No field list, no ordering, no file format. The requirement is that the form be **able
  to say** four things; which form, and how, is not fixed here.
- **Not a quality standard.** No emission is scored and no accuracy threshold appears. **The defeater is
  standing**, and a flawless emission has exactly the same standing as a sloppy one.
- **Not a derivation procedure.** Carried as a recorded absence, per step 7.

**Fences discharged:** BO-2 (named at step 2 and again here, all three required members named — the record
standard plus the two compare-only registered identities) · the ManualReview exclusions (2 named, 0
developed) · the Stage-2 composition fence (three bounds NAMED and quantified over, none absorbed —
*"naming a bound does not absorb the bounded"*) · the deployment fence (the operator's capture arrangement
and any review stage appear only as reported deployment findings in the worked instance, never as claims
about what the documents contain, and no stage is named as the approval act's referent).

## Derivation

- Identity → `_identity/TRANSCRIPT_DERIVED_MINUTES_DRAFT.md`
- Goal → `_goal/transcript_derived_minutes_draft_goal.md`
- Task → `_task/transcript_derived_minutes_draft_task.md`
- Knowledge → `_knowledge/transcript_derived_minutes_draft_knowledge.md`
- Method → `_method/transcript_derived_minutes_draft_method.md`

**Chain position.** `SequenceOrder` **2 of 2** — the **ForwardBackbone SINK**: `sequenceNext` = `none` and
`precedes` = `none` (no admitted member consumes this node's outcome, because the act that would carry it
onward is a ManualReviewSet record excluded from the ordered members). `sequencePrevious` and `follows`
both target `MEETING_MINUTES_RECORD` — **a real identity file
on disk, sealed earlier in this same strict-serial sweep** — and pointer and relation **agree**, because
the run's one promoted edge (`defines`) runs into this node from exactly that member.

Provenance chain (resolvable): Stage 3
`## CandidateSetForStage4`
← Stage 2 `## C1`
← Stage 1 `## C0 Roster`.
Admitted spans:
`meeting_minutes_record_semantics_2026_07_27.md`
§8 L138-L154 (primary) and
`derived_output_form_reference_2026_07_27.md`
§5 L121-L132 (the premise span, grouped onto this row at Stage 1).

This terminal skill carries `## Derivation` back to the identity and **no outgoing chain edge** — and,
being the roster's sink, **no outgoing backbone edge either.**
