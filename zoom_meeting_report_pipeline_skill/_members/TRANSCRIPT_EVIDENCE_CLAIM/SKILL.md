---
name: TRANSCRIPT_EVIDENCE_CLAIM
description: "Fix the ceiling on what a transcript line may be asserted to support — as a WRITTEN claim of a fixed form that names the bounds actually in force, carries its own defeater in-band, keeps the speaker claim separate with its source named, and states the distance from 'X said Y' explicitly rather than leaving it to be inferred. A machine transcript line is the model's best guess rendered as ordinary declarative text: nothing in the artifact distinguishes a word the model was certain of from a word it invented, the file format has no grammar for doubt, and there is no typographic, structural or lexical signal separating the two — so consumers read a hypothesis the way they read a written record. The strongest honest statement therefore has a form with named slots: this text is the model's hypothesis for the audio in interval [t0, t1] of channel C, produced by engine E at settings S; the model's own confidence signals report normal, which is also what they report on fabricated text. A speaker label supports a SECOND and separate claim: these turns were acoustically distinguished from the others, and the binding of this label to a person came from outside the audio, from a named source. Neither of these is 'X said Y', and the gap is not a gap in instrumentation that better models close — it is a property of what the evidence contains. Use wherever a transcript line is about to be cited as evidence: in a report, a judgment set, or an audit trail. Refuses three substitutions: improving accuracy (a perfectly accurate line is still a hypothesis with the same four bounds), flagging low-confidence lines (the two instruments that exist to detect fabrication both report normal during it, so the flag is silent exactly where it was needed), and attaching a score to the claim (the score IS the thing the in-band caveat defeats). Does NOT restate what a recognizer attribution is, what an aggregate accuracy figure cannot localize, what grounds a speaker label, or which emission is the record — it names those four bounds and quantifies over them. And it decides nothing downstream: it does not say whether the line is true, does not rank it, does not set a usability threshold, and does not decide how any report, index, judgment or audit trail may cite it."
---

# TRANSCRIPT_EVIDENCE_CLAIM

State the strongest honest claim a line of machine transcript supports, and stop at the statement. The source
section is titled by its own subject — *"What the strongest honest claim looks like"* — and it does not
describe the claim, it writes it out:

> *"the most a sending-side transcription pipeline can state about a line of transcript is roughly:*
>
> *This text is the model's hypothesis for the audio in interval [t₀, t₁] of channel C, produced by engine E
> at settings S; the model's own confidence signals report normal, which — see §3 — is also what they report
> on fabricated text."*

And, as a second and separate claim:

> *"These turns were acoustically distinguished from the others; the binding of this label to a person came
> from outside the audio, from [source]."*

> *"**Neither of these is *'X said Y.'* The gap between them is not a gap in instrumentation that better
> models close; §3, §6, and §7 are each properties of what the evidence contains.**"*

And the premise that makes a written claim necessary at all:

> *"Nothing in the artifact distinguishes a word the model was certain of from a word it invented. **The file
> format has no grammar for doubt.** … Consumers downstream read a transcript line the way they read a
> written record. **There is no typographic, structural, or lexical signal that separates the two.**"*

**The line arrives already looking like a quotation, and every honest thing that can be said about it is
weaker than that.** The ceiling is not under-stated in the artifact; it is absent from it. This skill writes
the ceiling as a sentence that travels with the line, and then stops: **it does not say whether the line is
true**, and **it does not decide how anybody may cite it.**

## When to use it (and when NOT to)

- **Use** wherever a transcript line is about to be cited as evidence — in a report, a judgment set, an audit
  trail, a summary, or a decision log. **The second use is the one a pipeline will skip**: at every point a
  line is copied out of the transcript, because that is where the claim and the line separate if the claim is
  not attached to the line itself.
- **Do not use** to name the recognizer, its checkpoint, its runtime or its decoding settings. That is
  `TRANSCRIPTION_ENGINE_PROFILE`, **sealed**, element 3,
  and **one of this skill's four `follows`** — named first in 4-DIAG's BO-2. Its span **shares §10 with this
  one**: L195-L212 is that member's `derivedFromSourceSpanSecondary` as well as this skill's primary span,
  and that sealed file states from its own side exactly what it took — *"exactly the phrase 'produced by
  engine E at settings S' as evidence that the tuple is a required subject … **it does not state the claim,
  does not state the claim's caveat about confidence signals, and does not state its distance from 'X said
  Y'**."* **This skill states all three and takes no attribution content.** 4-DIAG's **P5**: *"TEC
  **composes** TEP … **naming a bound is not containing it.**"*
- **Do not use** to re-derive what an aggregate accuracy figure can be read to mean. That is
  `TRANSCRIPT_ACCURACY_METRIC_LIMIT`, **sealed**,
  element 4, `follows` by `measures`, named second in BO-2. What this skill takes is the consequence Stage 3
  named — *"an aggregate figure cannot underwrite a per-unit guarantee, which is what bounds the per-line
  claim"* — **inherited by citation and re-argued nowhere.** **No WER figure, no uniform-cost argument, no
  rate-versus-location argument and no measurement-scope argument appears here.** 4-DIAG's **P17**:
  *"Composition: TEC quantifies over the limit; **it does not restate what WER is or why it is
  uniform-cost.**"*
- **Do not use** to argue what grounds a speaker label. That is
  `SPEAKER_ATTRIBUTION_BASIS`, **sealed**, element 5,
  `follows` by `defines`, named third in BO-2 — and **4-DIAG called this pair the strongest containment
  temptation in the run.** This skill writes the second claim's **sentence** and states none of the argument:
  no anonymous-label finding, no acoustic-versus-linguistic ground, no separate-act claim, no
  overlapping-speech limitation, no ASR-reconciliation problem and no Diarization-Error-Rate observation.
  Stage 3 HARD-REJECTED the inverse edge: *"TEC's stated distance from 'X said Y' **quantifies over** SAB's
  distinction; **the distinction does not quantify over the claim.**"* **P19**: *"**Quantifying over is
  composition.**"*
- **Do not use** to settle which emission is the record. That is
  `TRANSCRIPTION_TIMING_MODE`, **sealed**, element 6,
  `follows` by `grounds` **and** this skill's `sequencePrevious` — named fourth in BO-2, and **the one
  neighbour pointer in this closure that coincides with a real edge.** **No batch-versus-streaming
  comparison, no forward-look argument, no provisional/final pair and no located-penalty finding appears
  here.** 4-DIAG's **P21**: *"the claim quantifies over whichever emission the record turns out to be;
  **it does not settle which one that is.**"*
- **Do not use** to describe the confidence instruments or the fabrication mechanism —
  `TRANSCRIPT_CONFIDENCE_SIGNAL` and `TRANSCRIPT_HALLUCINATION_RISK`, **both held at
  ManualReview**
  this run, and **the two sharpest fences on this skill**, because step 5 is built directly against their
  ground. **No `avg_logprob` value, no `no_speech_prob` value, no threshold, no exponentiation rule, no
  word-level-confidence construction, no repeating-phrase artifact, no temperature-0 note and no propagation
  mechanism appears here.** This skill states that **the report is not evidence and the clause must be
  carried**; it describes neither instrument and no mechanism.
- **Do not use** to describe the capture topology (`CAPTURE_CHANNEL_ORIGIN`, **held** — channel `C` is a
  named slot here and nothing more), to say what a file leaving transcription can physically carry
  (`TRANSCRIPT_HANDOFF_FORMAT`, **held** — **no format is named**), to settle a legal basis
  (`TRANSCRIPTION_CONSENT_THRESHOLD`, **held**), or to settle a policy boundary or a Zoom capability
  (`ZOOM_SECURITY_CONSENT_POLICY`, `ZOOM_AI_SERVICES`, **held**).
- **Do not use** to describe the pre-recognition gate
  (`VOICE_ACTIVITY_DETECTION_STAGE`, **sealed**, element
  2 — 4-DIAG's **P14**: *"a completeness loss and a per-line claim ceiling are different assertions"*) or to
  settle where the audio may go
  (`AUDIO_PROCESSING_LOCALITY`, **sealed**, element 1 —
  **P10**: *"TEC's ceiling holds identically under all three postures"*).
- **And do not use it to decide anything downstream.** **Citability** is the registered
  `MULTIMEDIA_EVIDENCE_UNIT_MODEL`'s and
  `MEETING_REPORT_EVIDENCE_INDEX`'s (**held**); **truth** is the registered
  `AI_MEETING_JUDGMENT_POLICY`'s; the report's shape and its
  trail are `MEETING_REPORT_SCHEMA`'s,
  `ZOOM_REPORT_GENERATION`'s and
  `ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL`'s. Stage 1
  admitted this candidate on exactly that: *"citability is not truth"*, and **this candidate answers
  neither** — *"it bounds what the **input** is evidence of, **before any judgement is invited**."*

## Steps (ordered — the kind question first, the double refusal at 5 and 9)

1. **What kind of limit is this: a property of the evidence, or a gap in instrumentation?** Before any bound
   is read and before any sentence is drafted, settle that *"**the gap between them is not a gap in
   instrumentation that better models close; §3, §6, and §7 are each properties of what the evidence
   contains**."* Settle the consequence both ways: **a better recognizer changes the content of the
   hypothesis, not its kind**, and **a form written as an interim caveat gets shortened at every release
   until only the text is left.** Name the three constituents **by owner, not by argument**. If the work is
   being asked to improve accuracy or flag weak lines, **say here that the question underneath is not how
   good the transcript is but what kind of thing it is.** This step is what makes everything below a
   permanent form rather than a note pending an upgrade.
2. **Fix what the line IS, before composing anything about it.** *"The model's best guess at what was said,
   **rendered as ordinary declarative text**"*; *"**nothing in the artifact distinguishes a word the model
   was certain of from a word it invented**"*; *"the file format has no grammar for doubt"*; consumers *"read
   a transcript line the way they read a written record"* with *"**no typographic, structural, or lexical
   signal**"* between the two. **Never introduce the line as a record** — that grants on sight the thing the
   claim exists to withhold. **And never address the repair to the reader**: the misreading is produced by
   the artifact.
3. **Gather the bounds in force BY NAME. Compute none of them.** Read, and only read: the recognizer at its
   settings (`TRANSCRIPTION_ENGINE_PROFILE`, sealed);
   what an aggregate grade cannot underwrite
   (`TRANSCRIPT_ACCURACY_METRIC_LIMIT`, sealed); what
   grounds any label (`SPEAKER_ATTRIBUTION_BASIS`, sealed);
   which emission the record is
   (`TRANSCRIPTION_TIMING_MODE`, sealed); and which channel
   the audio came from (`CAPTURE_CHANNEL_ORIGIN`, **held**). **This is the step 4-DIAG's BO-2 is written
   against by name**, and it discharges it mechanically: **you cannot restate a bound you deliberately only
   read the name of.** **Never paraphrase a bound into the claim.**
4. **Compose the claim over exactly those bounds, in the corpus's own form.** *"This text is the model's
   hypothesis for the audio in interval [t₀, t₁] of channel C, produced by engine E at settings S."* Four
   elements and no fifth — *a hypothesis* refuses *a record*, *for an interval* refuses *of the meeting*,
   *of channel C* refuses *of the room*, *by engine E at settings S* refuses the unattributed passive.
   Record the form **as a form**, so a claim missing a slot is visibly missing it. **Never add a strength, a
   rating, a probability or a hedge word.**
5. **Carry the defeater IN-BAND, with its reason.** Inside the claim, not after it: *"the model's own
   confidence signals report normal, **which — see §3 — is also what they report on fabricated text**."*
   Record why it cannot be dropped: hallucinated outputs are *"often generated with **high confidence —
   elevated `avg_logprob` — while `no_speech_prob` remains unexpectedly low**"*, so *"**the two instruments
   that exist to detect this failure both report normal during it**"*, and *"a threshold tuned tighter does
   not fix it; **the signal is on the wrong side**."* **Never cite the confidence report without the
   clause** — that is not a weaker claim but a false one, in exactly the case the claim exists for. **And
   never substitute a number for the clause**: a score attached to the claim is the thing the clause says is
   not evidence. Name the two held candidates; **describe neither instrument and no mechanism.**
6. **State the SPEAKER claim as a second, separate claim, with its `[source]`.** *"These turns were
   acoustically distinguished from the others; the binding of this label to a person came from outside the
   audio, from [source]."* **Never insert a name into step 4's claim** — that asserts both claims on the
   evidence for one, the conflation the corpus says *"must not be conflated."* The `[source]` is a required
   field: **a label carrying a name and not carrying where the name came from has asserted the second claim
   on the evidence for the first.**
7. **State the distance from *"X said Y"*, and state why it does not close.** Both halves together:
   *"**Neither of these is 'X said Y.'** The gap between them is **not a gap in instrumentation that better
   models close**; §3, §6, and §7 are each **properties of what the evidence contains**."* **Never state the
   distance without the reason** — a bare distance reads as a current limitation, and a current limitation
   gets a ticket rather than a form. **Name the three constituents by owner; re-argue none of the three.**
8. **Where a named bound is UNRECORDED, write the absence where the bound would have stood.** Do not drop the
   slot, do not default it, and do not state the claim as though the bound did not apply. *This claim cannot
   say which channel, because no channel was recorded* is a checkable statement about the record; a claim
   with the channel clause quietly missing is indistinguishable from a claim about a system with one channel.
   **Not recording a bound makes the question unaskable** — state that, and **stop there**. Whether any given
   format has somewhere to put it is `TRANSCRIPT_HANDOFF_FORMAT`'s, **held**. **Naming no format is this
   step's boundary, not its weakness.**
9. **State the boundary by owner, then stop: decide no truth, and decide no citation.** Name each withheld
   question with the party that holds it — the recognizer and its settings
   (`TRANSCRIPTION_ENGINE_PROFILE`, sealed, element 3);
   what an aggregate grade can mean
   (`TRANSCRIPT_ACCURACY_METRIC_LIMIT`, sealed,
   element 4); what grounds a speaker label
   (`SPEAKER_ATTRIBUTION_BASIS`, sealed, element 5); which
   emission is the record (`TRANSCRIPTION_TIMING_MODE`,
   sealed, element 6) — **those four by name, which is BO-2 discharged literally**; which audio reached any
   recognizer (`VOICE_ACTIVITY_DETECTION_STAGE`,
   sealed, element 2); where the audio may go
   (`AUDIO_PROCESSING_LOCALITY`, sealed, element 1); the
   confidence instruments (`TRANSCRIPT_CONFIDENCE_SIGNAL`, held); the fabrication mechanism
   (`TRANSCRIPT_HALLUCINATION_RISK`, held); the capture topology (`CAPTURE_CHANNEL_ORIGIN`, held); the
   carrier (`TRANSCRIPT_HANDOFF_FORMAT`, held); the legal basis (`TRANSCRIPTION_CONSENT_THRESHOLD`, held);
   the policy boundary and Zoom's capability surface (`ZOOM_SECURITY_CONSENT_POLICY`, `ZOOM_AI_SERVICES`,
   held); **citability**, the registered
   `MULTIMEDIA_EVIDENCE_UNIT_MODEL`'s and
   `MEETING_REPORT_EVIDENCE_INDEX`'s (held); and **truth**, the registered
   `AI_MEETING_JUDGMENT_POLICY`'s. Then **stop**: do not say
   whether the line is correct, do not score or rank it, do not set a usability threshold, do not decide
   which lines may be quoted or how an index binds them, do not state what a judgment may conclude, and do
   not propose a schema change to any registered identity. **This is the only step discharged by an omission,
   and this omission is owed to files that already exist.** The node has just assembled everything those
   parties need, and **a file in that position is one sentence from saying whether the line may be quoted.**
   It must not: an over-reach here would not merely be out of scope, it would **contradict sealed material
   already in the vault** — one of those registered files records the split in its own words, *"citability is
   not truth."*

## Worked instance

*Run against this vault's own deployment as it actually stands on **2026-07-27**, using only what this vault
and this run's sealed records contain. Nothing about the deployment is assumed beyond what is recorded.*

- **Step 1 (what kind of limit):** the question this vault would naturally ask is *how accurate is our
  transcription* — a question with a benchmark behind it. The kind question is asked instead: **is the
  ceiling on a line something a better engine removes?** **It is not**, and this run's own chain is the
  evidence: element 4 settled that an aggregate grade cannot say which words were lost, element 5 settled
  that acoustics contain no names, and the held confidence candidate's subject is an instrument that reads
  normal during the failure it exists to detect. **Three constituents, three owners, none of them a
  roadmap.**
- **Step 2 (what the line is):** recorded structurally. This vault stores recognized lines through the
  registered `TRANSCRIPT_SEGMENT_MODEL`, whose own sealed text
  says the grain exists *"for citation"* and that *"a claim has to be able to point at something smaller than
  the whole meeting."* **The vault is already built to cite these lines** — which is exactly the condition
  under which a line's nature has to be stated, because a citable hypothesis in declarative text is a
  quotation waiting to happen. **That file's verdict is not re-decided and no field of it is renamed.**
- **Step 3 (gather the bounds):** all four bound-owners were read as sealed files on disk —
  `TRANSCRIPTION_ENGINE_PROFILE`,
  `TRANSCRIPT_ACCURACY_METRIC_LIMIT`,
  `SPEAKER_ATTRIBUTION_BASIS` and
  `TRANSCRIPTION_TIMING_MODE` — **and none was recomputed.**
  This is the first element of this roster for which that sentence is a measurement rather than an intention:
  every neighbour existed before this closure was written.
- **Steps 4-5 (compose, and carry the defeater):** and here the instance turns. **The vault has nowhere to
  put three of the five things the claim needs.** That registered segment schema's 10-key per-utterance
  object — `segment_id`, `sequence`, `start_ms`, `end_ms`, `speaker{3}`, `text`, `language`, `confidence`,
  `source_offsets{3}`, `classification{3}` — **has the interval, has a speaker field and has a confidence
  number; and has no field for the channel, no field for the engine or its settings, and nowhere to put the
  clause that the confidence number reads the same on fabricated text.** That file's own text says *"it
  carries its own uncertainty, and that is not decoration"* — **and this skill's finding is that a number
  carried without its defeater is uncertainty recorded in the one form that misleads**, because a reader who
  sees `confidence: 0.87` and no clause has been handed the exact signal §3 says is on the wrong side.
  **Reported and repaired nowhere**: no field is renamed, none is proposed, no schema is corrected, and that
  identity's verdict stands untouched — its own text already types the object as *"a dated instance shape"*,
  which is the typing quoted here rather than a judgement made here.
- **Step 6 (the speaker claim):** recorded as the shape any future label must take. **The operator has
  DEFERRED building speaker diarization — deferred, not excluded** — so no label exists in this vault yet,
  and the sentence is written at full strength for the first one that ever does. **The deferral softened
  nothing in this step.**
- **Step 7 (the distance):** recorded with its reason, and the reason is checkable against this run's own
  sealed chain rather than only against the source document.
- **Step 8 (unrecorded bounds):** and this is where the instance becomes a measurement of the whole run.
  **Every bound the claim names is unrecorded in this vault**, and each was measured by the element that owns
  it: the posture `unsettled` (element 1), the gate `unrecorded` (element 2), the profile `unrecorded`
  (element 3), the grade `ungradeable-as-recorded` (element 4), the basis `unrecordable-as-schematized`
  (element 5), the mode `undesignated` (element 6). **So the claim this vault can currently state, written
  out honestly with step 8 applied, is:** *this text is a model's hypothesis for the audio in some interval,
  of an unrecorded channel, produced by an unrecorded engine at unrecorded settings, from an undesignated
  emission; a confidence number is stored and what it means here is unrecorded.* **Every slot but the
  interval is an absence written where a bound would have stood.**
- **Step 9 (boundary, then stop):** recorded — the four bounds are the sealed predecessors', the gate and the
  posture theirs, the instruments and the mechanism and the topology and the carrier and the legal basis
  belong to candidates **held at ManualReview this run**, and **citability and truth belong to registered
  identities with standing verdicts.** **No line is judged anywhere in this instance**, although by step 8
  everything a judgement would need has been assembled. **That is step 9 discharged rather than described.**

**Outcome:** **the claim is `unstatable-as-recorded`** — not one of its four named bounds is recorded
anywhere in this vault, and the one schema that would hold a recognized line has the interval, a speaker
field and a confidence number, but no channel, no engine-at-settings, and no place for the defeater. This is
**the seventh and last measured absence in this run's chain** (posture `unsettled`, gate `unrecorded`,
profile `unrecorded`, grade `ungradeable-as-recorded`, basis `unrecordable-as-schematized`, mode
`undesignated`, claim `unstatable-as-recorded`) — and **the only one that is the SUM of the others.** The six
before it are each a gap in one record. **This one is what those six gaps jointly amount to**: a vault that
is already built to cite transcript lines, and that can currently state almost nothing about what any of them
is evidence of. **And it matches what this run already found:** Stage 1 admitted this candidate because *"it
bounds what the input is evidence of, before any judgement is invited"*; Stage 2 kept it whole because
*"naming a bound is composition, not containment"*; Stage 3 placed it seventh *"because it is the only sink
of the ForwardBackbone, carrying four inbound obligations"*; and 4-DIAG authored **BO-2** against this
closure by name, requiring it to name those four bounds and restate none of them. **The gap is measured, not
theoretical — and unlike the six before it, closing it requires all six of them to be closed first.**

## Boundary

This skill states **what a line of transcript may honestly be asserted to support**, and **stops at the
statement**. **A 4-DIAG boundary obligation is authored against this closure by name — the only one in this
run written against an unwritten member — and this section is where it is discharged literally.**
`ConceptThinningRisk`'s
**BO-2** requires that the closure *"names its four bounds and quantifies over them; it does not restate what
a recognizer attribution is, what WER cannot localize, what grounds a speaker label, or which emission is the
record"*, and that its `## What it is NOT` name **`TRANSCRIPTION_ENGINE_PROFILE`,
`TRANSCRIPT_ACCURACY_METRIC_LIMIT`, `SPEAKER_ATTRIBUTION_BASIS` and `TRANSCRIPTION_TIMING_MODE` by name.**
All four are named there and all four are named here.

It does **not** name the recognizer, its checkpoint, its runtime or its decoding settings — that is
`TRANSCRIPTION_ENGINE_PROFILE`, **sealed**, element 3,
this skill's `follows` by `composes`, **whose span shares §10 with this skill's own** and which states its
half of the boundary from its own side. It does **not** re-derive what an aggregate accuracy figure can be
read to mean (`TRANSCRIPT_ACCURACY_METRIC_LIMIT`,
**sealed**, element 4 — **no WER figure, no uniform-cost argument, no rate-versus-location argument and no
measurement-scope argument appears**; that file records the reciprocal, *"this file supplies the bound. It
does not state the claim"*). It does **not** argue what grounds a speaker label
(`SPEAKER_ATTRIBUTION_BASIS`, **sealed**, element 5 — **no
anonymous-label finding, no acoustic-versus-linguistic claim, no separate-act argument, no overlapping-speech
limitation, no ASR-reconciliation problem and no Diarization-Error-Rate observation appears**). It does
**not** settle which emission is the record
(`TRANSCRIPTION_TIMING_MODE`, **sealed**, element 6 — **no
batch-versus-streaming comparison, no forward-look argument, no provisional/final pair and no located-penalty
finding appears**).

It does **not** describe the confidence instruments or the fabrication mechanism
(`TRANSCRIPT_CONFIDENCE_SIGNAL` and `TRANSCRIPT_HALLUCINATION_RISK`, **both held at
ManualReview**
— **no `avg_logprob` value, no `no_speech_prob` value, no threshold, no exponentiation rule, no word-level
confidence construction, no repeating-phrase artifact, no temperature-0 note, no receptive-field arithmetic
and no propagation mechanism appears**). It does **not** describe the capture topology
(`CAPTURE_CHANNEL_ORIGIN`, **held** — channel `C` is a named slot and nothing more: **no microphone, no
loopback and no single-mixed-stream claim appears anywhere**). It does **not** say what a file leaving
transcription can physically carry (`TRANSCRIPT_HANDOFF_FORMAT`, **held** — **no format is named, no
capability grid restated, no conversion claim and no Zoom-VTT statement appears**). It settles **no** legal
basis (`TRANSCRIPTION_CONSENT_THRESHOLD`, **held**), including where the `[source]` slot invites a question
about what may lawfully fill it, and **no** policy boundary or Zoom capability
(`ZOOM_SECURITY_CONSENT_POLICY`, `ZOOM_AI_SERVICES`, **held**). It does **not** describe the pre-recognition
gate (`VOICE_ACTIVITY_DETECTION_STAGE`, **sealed**,
element 2) and does **not** settle where the audio may go
(`AUDIO_PROCESSING_LOCALITY`, **sealed**, element 1) — **no
gate, threshold, clipped-word-beginning, dropped-phrase, posture, DPA, entitlement or price appears here.**

It **reports** — compare-only, in the direction Stage 1 and Stage 2 recorded it — that the registered
`TRANSCRIPT_SEGMENT_MODEL` carries a per-utterance object with
an interval, a speaker field and a confidence number and **no field for the channel, none for the engine at
its settings, and nowhere to put the defeater**; and that the registered
`MULTIMEDIA_EVIDENCE_UNIT_MODEL` and
`AI_MEETING_JUDGMENT_POLICY` answer **citability** and
**truth** respectively while **the question underneath both — what the cited thing is evidence of — is
answered nowhere.** It **repairs nothing**: those identities, together with
`ZOOM_TRANSCRIPT_ARTIFACT`,
`ZOOM_MEETING_CONTENT_COLLECTION`,
`ZOOM_CLOUD_RECORDING`,
`ZOOM_REALTIME_MEDIA_STREAMS`,
`MEETING_TIMELINE_ALIGNMENT`,
`MEETING_MODALITY_COVERAGE_MAP`,
`MEETING_REPORT_SCHEMA`,
`ZOOM_REPORT_GENERATION` and
`ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL`, are
**registered**, and no verdict of theirs is re-decided, no field renamed, no field proposed, no schema
corrected. It defines none of the dated ENTITIES and **rebuilds none of the tables Stage 1 dropped** — **no
price and no percentage appears anywhere.** And it **judges nothing: no line is called correct or incorrect,
no line is scored or ranked, no usability threshold is proposed, and no citation rule is written.**

## Derivation

Generated LAST in the concept-to-skill closure for `TRANSCRIPT_EVIDENCE_CLAIM`, by reading each prior stage's
finalized file and deriving the next — no stage from memory, none skipped:

- Identity → `_identity/TRANSCRIPT_EVIDENCE_CLAIM.md`
  (the meaning: a transcript line is a hypothesis rendered in the voice of a fact, with nothing in the
  artifact and no typographic, structural or lexical signal marking it as one; so the most it supports is a
  stated claim of a fixed form naming the interval, the channel and the engine-at-settings, carrying in-band
  that the producer's own confidence report reads the same on fabricated text; a speaker label supports a
  second claim naming an external source; and neither is *"X said Y"*, because the gap is a property of what
  the evidence contains rather than a gap better models close)
- Goal → `_goal/transcript_evidence_claim_goal.md`
  (`definesGoal` — fix the ceiling as a WRITTEN claim: written because the artifact carries nothing / of a
  fixed form with named slots / carrying the defeater in-band / with the speaker claim separate and its
  source named / with the distance stated as a property of the evidence)
- Task → `_task/transcript_evidence_claim_task.md`
  (`requiresTask` — the G1–G9 gate ladder, G1 uniquely one-way because a line introduced as a record is
  annotated correctly and asserted wrongly thereafter, G2 the mechanical discharge of BO-2, G7 forced into
  existence by the unrecorded-bound failure mode, and G9 uniquely discharged by a withholding owed to
  **registered** identities)
- Knowledge →
  `_knowledge/transcript_evidence_claim_knowledge.md`
  (`requiresKnowledge` — K1–K5, distinguishing the document's own load-bearing fact (K3 — **both instruments
  report normal during the failure**) from this node's underneath item (K5 — **the gap is a property of what
  the evidence contains**))
- Method → `_method/transcript_evidence_claim_method.md`
  (`appliedThrough` → `developsSkill` — the T1–T9 ordered tests these 9 steps realize)
- Source (PRIMARY) →
  `transcription_evidence_semantics_2026_07_27.md`
  **§10 L195-L212**, `SP-transcription_evidence_semantics_2026_07_27-11`: the two claim sentences written out
  in full, and *"neither of these is 'X said Y' … the gap … is not a gap in instrumentation that better
  models close; §3, §6, and §7 are each properties of what the evidence contains."* **This is the only span
  in this roster admitted against TWO members** — it is also
  `TRANSCRIPTION_ENGINE_PROFILE`'s
  `derivedFromSourceSpanSecondary`
- Source (SECONDARY) → the same document **§1 L11-L21**,
  `SP-transcription_evidence_semantics_2026_07_27-02`: *"the model's best guess … rendered as ordinary
  declarative text"*, *"the file format has no grammar for doubt"*, *"no typographic, structural, or lexical
  signal."* Stage 1
  `## HarvestedCandidates`
  row 10 lists **both** spans and types the second in its own words: *"a real structural statement, but it is
  **the premise of row 10** rather than a second unit of meaning"*
- Declared cross-span read (**cited, not admitted**) → the same document **§3 L39-L63** (the two signals and
  the finding that both read healthy on hallucinated segments — read **in order to state the caveat's
  obligation without describing the instruments**, which are `TRANSCRIPT_CONFIDENCE_SIGNAL`'s and
  `TRANSCRIPT_HALLUCINATION_RISK`'s, **both held**) and
  `transcript_handoff_format_reference_2026_07_27.md`
  **§4 L92-L109** (only the one clause that is about the CLAIM rather than the carrier — that not recording a
  signal *"makes the question unaskable"*; the format table and the carrier findings are
  `TRANSCRIPT_HANDOFF_FORMAT`'s, **held**)
- Chain neighbours — **one exists and one does not, by construction**: `sequencePrevious` =
  `TRANSCRIPTION_TIMING_MODE` (**sealed this run**, so the
  pointer targets the real identity file, **and here the pointer and the relation AGREE** — the `grounds`
  edge runs in from exactly that member) · `sequenceNext` = **`none`**, an absent relation exactly as Stage 3
  rendered it
- Chain obligations — **four in, none out**: `follows` =
  `TRANSCRIPTION_ENGINE_PROFILE` (`composes`) ·
  `TRANSCRIPT_ACCURACY_METRIC_LIMIT` (`measures`) ·
  `SPEAKER_ATTRIBUTION_BASIS` (`defines`) ·
  `TRANSCRIPTION_TIMING_MODE` (`grounds`) — **all four sealed
  and all four pointers targeting real identity files**, carried on the identity's `followsIdentities` key ·
  `precedes` = **`none`**. Stage 3's own
  `## InterlockCheck`
  licenses the shape: *"neighbours are line positions, `precedes`/`follows` are backbone edges"*
- Held bounds (**cited by name, never absorbed**): `CAPTURE_CHANNEL_ORIGIN` (channel `C`),
  `TRANSCRIPT_CONFIDENCE_SIGNAL` (the caveat's referent) and `TRANSCRIPT_HALLUCINATION_RISK` (why the caveat
  is true) — all three named in the sealed Stage-2
  `## RelationshipMap`
  as what this node **composes**, all three
  `## ManualReviewSet`
  records excluded from the ordered members by Stage 3's MembershipInvariant
- Provenance chain (resolvable): Stage 3
  `## CandidateSetForStage4`
  ← Stage 2 `## C1`
  ← Stage 1 `## C0 Roster`

This terminal skill carries `## Derivation` back to the identity and **no outgoing chain edge** — and, being
the roster's only sink, **no outgoing backbone edge either.**
