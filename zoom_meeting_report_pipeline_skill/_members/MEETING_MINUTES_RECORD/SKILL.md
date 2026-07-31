---
name: MEETING_MINUTES_RECORD
description: "Fix what a deliberative record IS a record of — the body's ACTS, not its speech — and fix the PROHIBITION list that follows from that subject, so the standard everything emitted toward the record is measured against is settled before anything is emitted. Minutes should contain mainly a record of what was DONE at the meeting, not what was said by the members: the prescribed content is acts — kind of meeting, body, date, time and place, all main motions except normally those withdrawn, the MAKER of each main motion, vote counts when a count was ordered and the full tellers' report on a ballot, points of order and appeals with their disposition and the chair's stated reasons, and disorderly words that got a member named. Minutes are not a transcript and are not a compressed transcript; a transcript answers what was said and minutes answer what the body did, and neither is derivable from the other by shortening — so converting a transcript into minutes is not summarization, it is a change of subject. The form carries a PROHIBITION list as well as an inclusion list, because a form that lists only what minutes must contain is half a form: never the secretary's opinion, do not summarize a speaker's remarks (record the guest speaker's name and the subject of the presentation and stop there), and not the seconder's name unless the assembly orders it — and the middle one is the specific act a transcript most naturally invites. The ground is that minutes are read adversarially: among the most scrutinized documents in the organization, used by courts to assess what directors knew, when they knew it, and how they exercised their duties. Use whenever a meeting record is being specified, reviewed for what belongs in it, or produced from a recording. Refuses three substitutions: summarizing better (the quality axis never reaches the subject axis), supplying a template (the sources give three inventories of different standing that disagree in scope, and deliberately give no ordering), and reviewing the output (the subject error is invisible to quality review). Does NOT specify the approval act, does NOT enumerate machine-drafting hazards, does NOT fix report field structure, and does NOT state what a pipeline may emit or what standing that emission has — it fixes the standard and stops there."
---

# MEETING_MINUTES_RECORD

Fix what minutes ARE as a record, and stop at the standard. The source states the rule and flags its
status before stating it:

> *"This is the field's oldest and most explicit rule, and it is not a style preference."*
>
> *"Minutes should contain mainly a record of what was **done** at the meeting, **not what was said** by
> the members."*

And the sentence a pipeline has to survive:

> *"**Minutes are not a transcript and are not a compressed transcript.** … A transcript answers *what was
> said*; minutes answer *what the body did*. These are different questions about the same hour, and
> **neither is derivable from the other by shortening**."*
>
> *"…converting a transcript into minutes is **not summarization**. It is a **change of subject**."*

And the half of the form that inclusion lists always lack:

> *"A form that lists only what minutes must contain is half a form."* — *"Never the secretary's
> opinion"* · *"Do not summarize a speaker's remarks. Record the name of a guest speaker and the subject of
> the presentation — and stop there."* · *"Not the seconder's name, unless the assembly orders it."*
>
> *"The second one is worth reading twice. *'Summarize what each person said'* is the most natural thing to
> do with a transcript, and **it is the specific act these rules forbid.**"*

**The forbidden act is the default act.** A transcript-fed system that does the obvious thing produces the
forbidden document, fluently and without any visible error. This skill settles the subject and the
prohibitions, and then stops: **it does not say what a pipeline may emit**, and **it does not confer
standing on anything** — *"No writer can produce approved minutes."*

## When to use it (and when NOT to)

- **Use** when a meeting record is being **specified** — what must be in it, what may not be.
- **Use** when a record is being **reviewed for what belongs in it**, as opposed to reviewed for quality.
- **Use** at the moment a pipeline is pointed from a recording at "minutes". **This is the use that gets
  skipped**, because at that moment the task looks like a summarization task with a format attached, and
  everything downstream inherits the mistake.
- **Do NOT use** to decide whether a particular minute file is accurate, complete or well written. This
  skill judges no document.
- **Do NOT use** to decide what a system may emit, or what an emission's standing is — that is this
  chain's successor, `TRANSCRIPT_DERIVED_MINUTES_DRAFT`, recorded at Stage 3 as
  `S3-TRANSCRIPT_DERIVED_MINUTES_DRAFT`
  (its identity file does not exist at the moment this skill lands — element 2 is authored next in the
  sweep's strict-serial walk, so the pointer targets the sealed Stage-3 record rather than a file that is
  not there).
- **Do NOT use** to design a report. A report field structure is
  `MEETING_REPORT_SCHEMA`'s,
  registered and compare-only; minutes are *"not derivable"* from it *"by shortening"*.

## Steps (ordered — the kind question first, the stop at 7)

**1. Ask the kind question, of the object and not of the title.** Is this a record of the body's **acts**,
or of what was **said**? Two answers, not a scale. *"A shorter version of the discussion"* is not a third
answer — it is the second one with a length attached.

> **This step is one-way.** A document assembled under the speech subject cannot be re-subjected by
> relabelling: its selections were made against the wrong question, so what got in and what got left out
> are both wrong. Ask this late and the honest outcome is *rebuild*, not *revise*.

**2. Name what this is not, before authoring anything.** Out of scope, by name: what a pipeline may emit
and what standing it has (element 2 of this chain); and, compare-only, the registered report schema. A
fence written afterwards is a retraction of text already on the page.

**3. Enumerate the prescribed acts.** Kind of meeting · body, date, time, place · all main motions except
normally those withdrawn · the **maker** of each main motion · vote counts when a count was ordered, plus
the full tellers' report on a ballot · points of order and appeals with disposition **and the chair's
stated reasons** · disorderly words that got a member named.

Then run the two instinct checks: **is a seconder named** without the assembly having ordered it? **Does
reasoning appear** anywhere other than a chair's ruling? Both are the marks of speech leaking into an
acts record.

**4. Attribute every element to its authority — and keep the three lists apart.**

| authority | force |
|---|---|
| deliberative-practice minimum (Robert's Rules) | **prescriptive** |
| governance / evidentiary expectation | what courts and regulators **look for** |
| contemporary operational practice | **commonly listed**, not prescriptive |

> **The failure that looks like good work is merging them.** They are *"kept separate here because they
> disagree in scope."* One flattened checklist is a fourth list no authority states, carrying the borrowed
> authority of all three.

**5. Write the prohibitions together with the ground that makes them bind.** The three prohibitions, and
in the same place: minutes are *"among the most scrutinized documents in the organization"*, courts use
them to assess *"what directors knew, when they knew it, and how they exercised their duties"*, and failure
to preserve them raises spoliation exposure. *"This is why §1's rule is not pedantry."*

> **A prohibition list separated from its ground is a house style**, and it is negotiated away the first
> time it is inconvenient. Do not, however, develop the ground into an account of discovery obligations —
> it is the reason the rule binds, not a second subject.

**6. Write the missing ordering where the ordering would have stood.** The sources give none, *"because
the sources do not agree on one and none of them claims to."* **Both failures are live:** inventing an
order fabricates documented practice; omitting the question leaves a hole a later author fills silently.
An unwritten absence is indistinguishable from an oversight.

**7. Name standing and fixity — then stop.** Approval, not writing, makes minutes official. Draft minutes
are *"official of nothing"*; approved minutes are made *"by the body, by vote."* **"No writer can produce
approved minutes."** After approval the text is fixed; correction is a further act by formal motion, and
*"an in-place rewrite destroys the very thing the record is for."*

> **Stop here.** The act itself, the machine-drafting hazards, and what a pipeline may emit are three other
> records' subjects. And name approval as a **constitutive act performed by the body** — by *"parties who
> were present"*, on *"a different clock"*. Naming any one deployment's review stage as its referent
> converts a claim about records into a claim about one project's plumbing.

## Worked instance — this vault, as it stands on 2026-07-27

Run against this pipeline's actual deployment, and reported rather than repaired.

1. **Kind question.** The pipeline's input is a transcript — a record of what was said. Its intended output
   is named *minutes*. **The two subjects differ**, so the operation is a change of subject and not a
   summarization with a format attached. Answering this first is what makes every step below a finding
   rather than a complaint.
2. **Fence.** Named: element 2 of this roster, and the registered report schema. Nothing below reaches into
   either.
3. **Prescribed acts, checked against what this deployment can actually supply.** Two prescribed elements
   are **not derivable from this pipeline's audio at all**: the **maker** of a main motion, and
   **attendance**. The capture is a single mixed loopback stream carrying no speaker attribution, so no
   utterance can be bound to a person from the audio. This is a fact about one operator's capture
   arrangement, not a claim about the corpus.
4. **Authorities.** All three inventories apply to the record being aimed at; none of the three is the
   pipeline's to choose between, and no merged checklist exists in this vault to inherit.
5. **Prohibitions.** The middle prohibition — *do not summarize a speaker's remarks* — is aimed exactly at
   what a transcript-fed generator does by default. **In this deployment the default path and the forbidden
   act coincide.**
6. **Ordering.** No documented ordering exists to adopt. Recorded here as absent.
7. **Standing.** Nothing this pipeline produces can be *the minutes*, at any quality. *"A system that emits
   'the minutes' is naming something it cannot make."*

**The honest outcome of the ladder:** measured against the standard, this deployment's inputs cannot supply
the prescribed record on their own — two prescribed elements are unavailable from the audio, the default
generation path is the forbidden act, and no output of it can be official. **The standard does not move to
accommodate that.** What an emission may honestly say under those conditions is a real question, and it is
not this skill's: it is element 2's, and it is the reason element 2 exists.

## Boundary

- **Not a template, and not a checklist.** The one artifact the documented practice explicitly declines to
  supply is a single agreed element order; supplying one here would present a local convention as
  documented practice.
- **Not a quality standard.** No minute is scored, called good or bad, or checked for accuracy. **The
  subject error this skill exists to catch is invisible to quality review** — a fluent, accurate summary of
  the discussion is a fully successful summary and is not minutes.
- **Not the approval act.**
  `RECORD_OFFICIALIZATION_ACT`
  is a ManualReviewSet record, never an ordered member, and per Stage 3 *"unusable even as a waypoint."*
- **Not the hazard set.**
  `MACHINE_DRAFTED_RECORD_HAZARD`
  holds over-capture, chilling, no privilege and misleading characterization — *"none of them is inaccuracy
  alone."* **No hazard is enumerated here.**
- **Not the cross-form generalization.**
  `DERIVED_OUTPUT_FORM_INVARIANT`
  generalizes over this record and two other forms; it is ManualReview.
- **Not what a pipeline may emit.** This is **BO-1**, the boundary obligation authored against this member
  by name in the sealed
  4-DIAG concept-thinning artifact.
  Its trigger is recorded there: the source document *"itself performs the sprawl"* at §8, so *"an author
  following the document's own arc would write TDMD as MMR's closing section."* This skill ends at the
  standard.

**Fences discharged:** BO-1 (named at step 2 and again in this Boundary, both required members named) ·
the ManualReview exclusions (3, none developed) · the compare-only registered references
(`MEETING_REPORT_SCHEMA`, and — as the successor's neighbourhood, not this skill's — nothing else drawn in)
· the single-axis fence from Stage 2 (the adversarial-reading material carried as GROUND, never developed
into a second subject).

## Derivation

- Identity → `_identity/MEETING_MINUTES_RECORD.md`
- Goal → `_goal/meeting_minutes_record_goal.md`
- Task → `_task/meeting_minutes_record_task.md`
- Knowledge → `_knowledge/meeting_minutes_record_knowledge.md`
- Method → `_method/meeting_minutes_record_method.md`

**Chain position.** `SequenceOrder` **1 of 2** — the **ForwardBackbone SOURCE**: `sequencePrevious` =
`none` and `follows` = `none` (no admitted member feeds it; its only stated feeders are one registered
identity and three ManualReviewSet records, all non-members). `sequenceNext` and `precedes` both target
`S3-TRANSCRIPT_DERIVED_MINUTES_DRAFT`,
and pointer and relation **agree**, because the run's one promoted edge (`defines`) runs from here into
exactly that member — a consequence of a two-node graph, not a merging of the fields.

Provenance chain (resolvable): Stage 3
`## CandidateSetForStage4`
← Stage 2 `## C1`
← Stage 1 `## C0 Roster`.
Admitted spans:
`meeting_minutes_record_semantics_2026_07_27.md`
§1 L10-L31 (primary) and
`derived_output_form_reference_2026_07_27.md`
§1 L12-L48 (companion inventory).

This terminal skill carries `## Derivation` back to the identity and **no outgoing chain edge**.
