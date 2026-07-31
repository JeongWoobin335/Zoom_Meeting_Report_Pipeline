---
name: TRANSCRIPTION_TIMING_MODE
description: "Make the timing mode an explicit, recorded property of the record rather than a side effect of the architecture — and where the mode emits more than one transcript of the same speech, require that exactly ONE emission be DESIGNATED the record and that the designation travel with it. Batch and streaming are different SYSTEMS, not one system at two speeds: vendors commonly run a separate ASR system for streaming, trading accuracy for speed, so the difference is not a setting anybody can flip. The cause is structural — streaming has only the audio that has arrived and may not look forward past the current point, because looking forward IS latency, so it is not done; batch has the whole recording and can look forward to disambiguate the current point. Streaming APIs show a significantly higher error rate on the same audio, and the gap is largest on noisy audio, heavily accented speech and code-switched sentences — the cases where context is the primary disambiguation mechanism — so the mode choice is not a uniform accuracy dial: three separate sources converge to place its maximum exactly where a Korean-language technical corpus lives. And the output shapes differ: batch emits one final, streaming emits provisional partials, revised, then a final, which disagree — so a live pipeline must additionally decide WHICH of them is the record, while a pipeline beginning after the recording is complete has the full audio by construction and gives up nothing by not streaming. Use at pipeline configuration, and again at every segment where a streaming pipeline emits both. Refuses three substitutions: benchmarking the two modes into one number (the gap is located, and what an aggregate figure can mean is TRANSCRIPT_ACCURACY_METRIC_LIMIT's, inherited not re-argued), attaching a confidence to each emission (a designation is a decision, not a measurement), and reconciling the two into a third text no system emitted. Does NOT name the recognizer or its settings, does NOT re-derive what an accuracy figure can mean, does NOT touch what grounds a speaker label, does NOT describe the pre-recognition gate or where the audio may go, does NOT say what any file format can physically carry, and does NOT state what a line of the designated record may be claimed to show — and it makes NO choice: it selects no mode, sets no latency budget, prefers no emission, and recommends no product."
---

# TRANSCRIPTION_TIMING_MODE

Fix which recognition system produced the record, and which emission the record is. The source section is
titled by its own finding — *"Batch and streaming are different systems, not one system at two speeds"* —
and it fixes the axis in one table and one sentence:

> | | streaming / real-time | batch / offline |
> |---|---|---|
> | audio available to the model | only what has arrived | **the whole recording** |
> | may look forward past the current point | no — that is latency | **yes** |
> | output shape | **provisional partials, revised, then a final** | one final |
> | accuracy | lower | **meaningfully higher** |

> *"**Vendors commonly run a separate ASR system for streaming**, trading accuracy for speed. So the two
> modes are not one model under two settings."*

> *"A pipeline in which transcription begins **after** the recording is complete has the full audio by
> construction and gives up nothing by not streaming. A pipeline that transcribes live pays the streaming
> penalty and **additionally must decide which of provisional and final is the record — because both were
> emitted, and they disagree.**"*

**The recognizer emits and stops — *the record* is not one of the things it emits.** Something outside it
has to say which text is the record, and in a pipeline where nobody says, the choice is still made by
whichever code path wrote first. This skill writes the mode and the designation into the record's own
provenance rather than into a configuration file. It fixes the record and then stops twice: **it does not
choose the mode**, and **it does not say what the chosen record proves.**

## When to use it (and when NOT to)

- **Use** at pipeline configuration, when it is settled whether recognition runs on a completed recording or
  on one still arriving — and **again at every segment where a streaming pipeline emits both a provisional
  and a final.** The second use is where the whole second half lives, and it is the one a pipeline will
  otherwise skip, because a provisional already in hand is the path of least resistance.
- **Do not use** to name the recognizer, its checkpoint, its runtime or its decoding settings. That is
  `TRANSCRIPTION_ENGINE_PROFILE`, **sealed**, element 3,
  and **this skill's `follows`** — the one inbound obligation, and **not** its line neighbour. Stage 3
  promoted `TEP → TTM` (`structures`) and **hard-rejected the inverse**, because the reverse reading *"would
  make **timing mode a decoding setting inside the profile**, which the sealed `## SingleAxisSeparation`
  explicitly denies."* That sealed file says the same from its own side: *"`mode: batch` is **not** one of
  this profile's settings … the one thing it records is that **whichever emission is the record, this
  profile is the profile that produced it.**"* **In particular, do not use this for the long-form
  strategies** — sequential / sliding-window with optionally conditioned previous text, versus chunked with
  overlap and stitching, *"these are not equivalent"*, and the 30-second receptive field. **Both run on a
  completed recording, both emit one final, and neither raises the designation question.** That is a
  within-batch choice and it belongs to the profile.
- **Do not use** to re-derive what an aggregate accuracy figure can be read to mean. That is
  `TRANSCRIPT_ACCURACY_METRIC_LIMIT`, **sealed**,
  element 4 — which assigns the comparative fact here by name (*"that streaming 'shows a significantly
  higher error rate' is **that member's**"*) and keeps the bound. **The bound is cited here and re-argued
  nowhere.** 4-DIAG's **P18**: *"one is about **which system**, the other about **what any figure can
  mean**."*
- **Do not use** to say what grounds a speaker label
  (`SPEAKER_ATTRIBUTION_BASIS`, **sealed**, element 5 — this
  skill's `sequencePrevious` **by line position only**, since Stage 3 promoted no edge between them; 4-DIAG's
  **P20**: *"What grounds a label and which emission is the record are unrelated"*), to describe the
  pre-recognition gate (`VOICE_ACTIVITY_DETECTION_STAGE`,
  **sealed**, element 2 — **P15**: *"the mode does not change what the gate loses"*), or to settle where the
  audio may go or what a provider charges
  (`AUDIO_PROCESSING_LOCALITY`, **sealed**, element 1 —
  **P11**: *"any posture can run batch or streaming"*).
- **Do not use** to say what a file leaving transcription can physically carry. That is
  `TRANSCRIPT_HANDOFF_FORMAT`, **held at
  ManualReview**
  this run and **this skill's ONLY stated consumer** — the sealed Stage-2
  `## RelationshipMap`
  records that *"`TRANSCRIPTION_TIMING_MODE` **determines which emission** `TRANSCRIPT_HANDOFF_FORMAT`
  **carries** (provisional vs final)"*, and Stage 3 excluded the relation because *"far endpoint is never an
  ordered member."* **Its span sits in this skill's own source document**, which is what makes the fence
  sharp: this skill requires the mode and the designation to travel with the record, and **says nothing
  about whether any carrier has somewhere to put them.**
- **Do not use** to state what a line of the designated record may finally be said to show. That is
  `TRANSCRIPT_EVIDENCE_CLAIM`,
  element 7, **this skill's only outbound obligation**, whose identity file does not exist yet. Stage 3
  named the contribution — *"the claim quantifies over whichever emission the record turns out to be"* — and
  4-DIAG's **P21** named the other half: *"**it does not settle which one that is.**"* **This skill settles
  which one. It does not state the claim.**
- **Do not use** to decide which arm delivered the audio. Live-versus-persisted **collection** is the
  registered `ZOOM_REALTIME_MEDIA_STREAMS` and
  `ZOOM_CLOUD_RECORDING`'s, under
  `ZOOM_MEETING_CONTENT_COLLECTION`. Stage 1 admitted
  this candidate on exactly that distinction: *"That identity's two arms are post-meeting vs. realtime
  **collection of media**. This names batch vs. streaming **recognition of speech** — a different
  subject."* **A stream that arrived live can still be recognized after the meeting ends.**
- **Do not use** to describe what non-speech audio produces (`TRANSCRIPT_HALLUCINATION_RISK`, **held**), to
  supply or interpret any per-segment number (`TRANSCRIPT_CONFIDENCE_SIGNAL`, **held**), to describe the
  capture topology (`CAPTURE_CHANNEL_ORIGIN`, **held**), to settle a legal basis
  (`TRANSCRIPTION_CONSENT_THRESHOLD`, **held**), or to settle a policy boundary or a Zoom capability
  (`ZOOM_SECURITY_CONSENT_POLICY`, `ZOOM_AI_SERVICES`, **held**).
- **And do not use it to make the choice.** It selects no mode, sets no latency budget, prefers no emission,
  and recommends no product. **The one decision whose structure this skill states is the one decision this
  skill may not make.**

## Steps (ordered — the who-decides question first, the double stop last)

1. **Who decides: does anything state which emission is the record, or did the code path decide?** Before
   any comparison is drawn and before any flag is added, settle that *"a pipeline that transcribes live …
   must decide **which of provisional and final is the record — because both were emitted, and they
   disagree**"*, and that a pipeline beginning after the recording is complete *"has the full audio by
   construction and **gives up nothing by not streaming**."* Settle the consequence both ways: **the
   recognizer emits and stops — the record is not one of the things it emits** — and **a pipeline where
   nobody decides still ends up with one text in storage, chosen by whichever code path wrote first.** If
   the work is being asked to pick the faster mode or benchmark the two, **say here that the question
   underneath is not which is better but which one the record IS.** This step is what makes everything
   below a provenance fact rather than a performance note.
2. **Fix that these are two SYSTEMS, before any comparison.** *"Vendors commonly run a separate ASR system
   for streaming, trading accuracy for speed. So the two modes are not one model under two settings."*
   **Never introduce them as two speeds** — that names them as the same thing going quicker, and every later
   qualification then correctly describes a tuning gap, with no later step re-opening what the two modes
   are. Record where the mode does **not** live: not in the recognizer's settings.
3. **Record the structural cause, and close the wait-for-a-better-model repair.** Streaming has *"only what
   has arrived"*; batch has *"the whole recording."* In batch the network *"can look forward past the
   current point to disambiguate the current point"*; in streaming, *"**looking forward IS latency, so it is
   not done**."* State what they jointly mean: **the omission is constitutive** — a streaming system that
   looked forward would have stopped being one at the moment it did. **Never record the gap as a state of
   the art.**
4. **Record the penalty as LOCATED, and inherit the aggregate bound.** Streaming APIs show *"a
   **significantly higher error rate** than batch on the same audio"*, and the gap is *"largest on **noisy
   audio, heavily accented speech, and code-switched sentences — cases where context is the primary
   disambiguation mechanism**."* Then record the corpus's own convergence: *"(1) Whisper performs **poorly
   on code-switching** … (2) Korean technical discussion routinely mixes English product, library, and API
   names into Korean sentences. (3) Batch's advantage over streaming is **largest precisely on code-switched
   sentences**"* — therefore *"the mode choice is **not a uniform accuracy dial. It is largest exactly where
   this corpus lives**."* **Cite
   `TRANSCRIPT_ACCURACY_METRIC_LIMIT`**, sealed, as
   the owner of what an aggregate figure can mean, and **re-derive none of it.** **Never record the penalty
   as a rate** — a rate gets traded at a general exchange rate, and the exchange rate is wrong here.
5. **Record the OUTPUT SHAPE: how many transcripts now exist.** Batch: *"one final."* Streaming:
   *"**provisional partials, revised, then a final**"* — *"provisional is faster and less accurate; final is
   more accurate and later."* **Record the count before the quality.** **Never record the pair as a draft
   and a correction**: they disagree because the later one had more context, which is the design working,
   and the draft-and-correction reading is what makes a merge look reasonable.
6. **Where more than one emission exists, DESIGNATE one and mark the other superseded.** Record the
   designation as a **stated choice**, made at the moment the emissions exist, by whoever owns the pipeline
   — and record the non-designated emission as **superseded rather than deleted**, so the record says two
   existed. **This is a DESIGNATION and never a measurement**: a per-emission confidence still leaves two,
   still leaves them disagreeing, and still leaves somebody choosing. **And never reconcile them into a
   third text** — a merge produces a transcript no system emitted, where the corpus asks which of the
   emitted ones IS the record.
7. **Record the batch branch as an ANSWERED question, not a skipped one.** One final, so the designation is
   forced by construction: write *mode batch; one emission; the designation question does not arise* rather
   than leaving the field empty. **A pipeline that omits the record under batch is indistinguishable from
   one that never implemented it**, and on the day the mode changes there is nothing anywhere to notice that
   the answer stopped being automatic.
8. **Carry the mode and the designation WITH the record; answer nothing about carriers.** The configuration
   is a fact about the pipeline at a moment; the record outlives it, and **the lines are what travel.**
   Require that every line be readable together with which system produced it and which emission it is —
   then **stop at the requirement.** Whether any given format has somewhere to put it is
   `TRANSCRIPT_HANDOFF_FORMAT`'s, **held**, this skill's only stated consumer. **Naming no format is this
   step's boundary, not its weakness.**
9. **State the boundary by owner, then stop twice: choose no mode, and state no claim.** Name each withheld
   question with the party that holds it — the recognizer and its settings, including the long-form
   strategies and the receptive field, which are a within-batch choice
   (`TRANSCRIPTION_ENGINE_PROFILE`, sealed, element 3,
   this skill's `follows`); what an aggregate grade can mean
   (`TRANSCRIPT_ACCURACY_METRIC_LIMIT`, sealed,
   element 4); what grounds a speaker label
   (`SPEAKER_ATTRIBUTION_BASIS`, sealed, element 5); what a
   line may finally show (`TRANSCRIPT_EVIDENCE_CLAIM`, element 7, the only outbound obligation); which audio
   reached any recognizer
   (`VOICE_ACTIVITY_DETECTION_STAGE`, sealed, element
   2); where the audio may go (`AUDIO_PROCESSING_LOCALITY`,
   sealed, element 1); the carrier (`TRANSCRIPT_HANDOFF_FORMAT`, held); the fabrication behaviour
   (`TRANSCRIPT_HALLUCINATION_RISK`, held); any confidence number (`TRANSCRIPT_CONFIDENCE_SIGNAL`, held);
   the capture topology (`CAPTURE_CHANNEL_ORIGIN`, held); the legal basis
   (`TRANSCRIPTION_CONSENT_THRESHOLD`, held); the policy boundary and Zoom's capability surface
   (`ZOOM_SECURITY_CONSENT_POLICY`, `ZOOM_AI_SERVICES`, held); and **which arm delivered the audio**, which
   is the registered collection identities'. Then **stop**: do not select a mode or set a latency budget, do
   not choose between the emissions, do not recommend a product, do not state what any line of the record
   may be claimed to show, do not propose a schema change to any registered identity, and do not convert the
   designation into a confidence by any route. **This is the only step discharged by an omission, and here
   the omission is double.** The claim is withheld because it belongs to a member that does not exist yet.
   **The decision is withheld because it belongs to somebody this skill cannot see** — and that is the hard
   one, because the corpus's own three converging sources and its *"gives up nothing by not streaming"*
   sentence assemble the argument for one answer, and **the file will read as evasive until it writes the
   conclusion.** It must not: the latency requirement is not here, the pipeline that cannot take the advice
   is the one that needs steps 5-8 most, and **a recommendation is something to follow or ignore where a
   recorded mode is a fact somebody downstream can read.**

## Worked instance

*Run against this vault's own deployment as it actually stands on **2026-07-27**, using only what this vault
and this run's sealed records contain. Nothing about the deployment is assumed beyond what is recorded.*

- **Step 1 (who decides):** the question this pipeline would naturally ask is *how fast do we need the
  transcript* — a question with a latency budget behind it. The who-decides question is asked instead:
  **does anything in this vault state which emission is the record?** **Nothing does.** No identity, no
  schema and no artifact in this vault names a provisional or a final emission, or records which of them a
  stored line came from. That is a measurement, and it is the whole finding of this instance.
- **Step 2-3 (two systems, structural cause):** recorded structurally. **This vault holds both arrival
  regimes as registered identities**, and both draw the same shape of line this skill draws — about media
  rather than about recognition. `ZOOM_REALTIME_MEDIA_STREAMS`
  says in its own sealed words that its defining property *"is a preposition: **while**"*, and that *"a
  source read **while** the meeting is still running is a different kind of thing from a source read after
  it ends — **not a faster version of it**."* `ZOOM_CLOUD_RECORDING`
  is *"the persisted meeting-media artifact surface … **after the meeting has ended**."* **Two registered
  files already refuse the same reduction on the collection side that this skill refuses on the recognition
  side** — and they are two different lines: a stream that arrived live can still be recognized after the
  meeting ends. **Which arm delivered the audio is theirs; which system recognized it is this skill's, and
  the vault records no mode against either arm.**
- **Step 4 (located penalty):** recorded as stated, with the bound inherited. And the corpus's convergence
  has a measured foothold in this vault rather than only in the source document: the registered
  `TRANSCRIPT_SEGMENT_MODEL`'s sample utterance object
  carries **`language: "ko"`** — which that file itself types as *"a dated example instance"*. **The corpus
  this vault serves is the corpus the code-switching convergence is about**, so the mode gap here is not a
  general tax; it lands hardest on the sentences where a Korean speaker names an English library, which in
  a technical meeting are the sentences that carry decisions. **The key and its value are that registered
  file's, cited once as dated evidence and re-decided nowhere**, and no accuracy figure appears.
- **Step 5-6 (output shape, designation):** and here the instance turns. **The vault has nowhere to put
  either answer.** That registered segment schema's 10-key per-utterance object — `segment_id`, `sequence`,
  `start_ms`, `end_ms`, `speaker{3}`, `text`, `language`, `confidence`, `source_offsets{3}`,
  `classification{3}` — has **no field for the timing mode and no field for which emission a line came
  from.** And `source_offsets: { raw_line, raw_start, raw_end }`, which that file describes as *"a pointer
  back into the raw"*, is **singular**: a shape that presumes there was one raw. **Under streaming there
  were two, and they disagreed.** **This is reported and repaired nowhere**: no field is renamed, none is
  proposed, no schema is corrected, and that identity's verdict stands untouched — its own text already
  types the object as *"a dated instance shape"*, which is the typing quoted here rather than a judgement
  made here.
- **Step 7 (the batch branch):** recorded as the shape any future record must take even when the answer is
  automatic — *mode batch; one emission; the designation question does not arise* — so that the day the mode
  changes is a day something notices. **In this vault that day is live rather than hypothetical**, because
  both arrival regimes are already registered capability.
- **Step 8 (carry with the record):** recorded as a requirement and no further. **No format is named**, no
  carrier is assessed, and no claim is made about what any file type can hold — that is
  `TRANSCRIPT_HANDOFF_FORMAT`'s, **held at ManualReview**, **this skill's only stated consumer**, whose two
  spans sit in this skill's own source document and were read in order **not** to be used.
- **Step 9 (boundary, then stop twice):** recorded — the recognizer, the aggregate bound, the label basis,
  the gate and the posture are the sealed predecessors'; the claim is element 7's; the carrier, the
  fabrication behaviour, the confidence instruments, the capture topology, the legal basis and Zoom's
  capability surface belong to candidates **held at ManualReview this run**; and the collection arms are the
  registered identities'. **And no mode is chosen anywhere in this instance**, although the evidence
  assembled in step 4 points one way and the source document says in terms that a post-recording pipeline
  *"gives up nothing by not streaming."* **That sentence is quoted and not acted on**, which is step 9
  discharged rather than described.

**Outcome:** **the mode is `undesignated`** — no timing mode is recorded anywhere in this vault, no emission
is designated anywhere, and the one schema that would hold a recognized line has a field for neither and a
raw-pointer that presumes one emission. This is **the sixth consecutive measured absence in this run's
chain** (posture `unsettled`, gate `unrecorded`, profile `unrecorded`, grade `ungradeable-as-recorded`,
basis `unrecordable-as-schematized`, mode `undesignated`) and **the first that is the absence of a QUESTION
rather than of a VALUE.** The five before it are things that happened, or will happen, and were not written
down. **This one is a decision that the architecture makes either way** — a pipeline with no mode field
still runs in exactly one mode, and a streaming pipeline with no designation still stores exactly one of the
two texts. **So it is the only absence in the chain that is already being answered**, silently, by whatever
is configured, and the record does not show that it was answered. **And it matches what this run already
found:** Stage 1 admitted this candidate because *"collection of media"* and *"recognition of speech"* are
different subjects; Stage 2 kept it whole because the provisional/final pair is *"a property OF the
streaming mode — evidence for the axis, not a second axis"*; Stage 3 placed it sixth, following the engine
profile *"because it operates on a recorded recognizer's emissions"* and grounding the claim *"because the
claim quantifies over whichever emission the record turns out to be"*; and 4-DIAG named this member as
ground to be left whole in **both** of the run's two boundary obligations. The gap is measured, not
theoretical — and unlike the five before it, it does not wait for anything.

## Boundary

This skill states **which recognition system produced the record and which emission the record is**, and
**stops at the record**. It does **not** name the recognizer, its checkpoint, its runtime or its decoding
settings — that is `TRANSCRIPTION_ENGINE_PROFILE`,
**sealed**, element 3, **this skill's `follows`**, whose sealed text draws the line from its own side
(*"`mode: batch` is not one of this profile's settings"*), and whose ground includes the long-form
sequential-versus-chunked strategies, the previous-text conditioning option and the 30-second receptive
field, **none of which appears here**, because those are a within-batch choice on a completed recording. It
does **not** re-derive what an aggregate accuracy figure can be read to mean
(`TRANSCRIPT_ACCURACY_METRIC_LIMIT`, **sealed**,
element 4 — the comparative fact is stated here because that file assigns it here by name, and **no WER
figure, no uniform-cost argument, no rate-versus-location argument and no measurement-scope argument
appears**). It does **not** say what grounds a speaker label
(`SPEAKER_ATTRIBUTION_BASIS`, **sealed**, element 5, this
skill's `sequencePrevious` **by line position only** — 4-DIAG's P20 found no grounded predicate): **no
acoustic partition, no anonymous label, no binding from outside the audio and no diarization limitation
appears here.** It does **not** describe the pre-recognition gate
(`VOICE_ACTIVITY_DETECTION_STAGE`, **sealed**, element
2) and does **not** settle where the audio may go or what a provider charges
(`AUDIO_PROCESSING_LOCALITY`, **sealed**, element 1) — **no
posture, no DPA, no entitlement gate and no price appears here.**

It does **not** state what a line of the designated record may finally be said to show —
`TRANSCRIPT_EVIDENCE_CLAIM`,
element 7, not yet authored, **this skill's only outbound obligation** — so **no per-line assertion, no
hypothesis formulation, no interval-and-channel composition, no four-bounds enumeration and no statement of
distance from *"X said Y"* appears anywhere**, including for the case this skill makes most vivid, where the
stored line is a provisional that was later revised. It does **not** say what a file leaving transcription
can physically carry (`TRANSCRIPT_HANDOFF_FORMAT`, **held at
ManualReview**,
**this skill's only stated consumer**, whose §1 and §2 sit in this skill's own source document): **no format
is named, no capability grid is restated, no per-format detail, no voice-tag or prefix convention, no
conversion-lossiness claim, no no-field-for-confidence claim and no statement that Zoom's transcript is
always VTT appears here.** It does **not** describe what non-speech audio produces
(`TRANSCRIPT_HALLUCINATION_RISK`, **held**), supply or interpret any per-segment number
(`TRANSCRIPT_CONFIDENCE_SIGNAL`, **held**) or propose one as a way of choosing between the emissions,
describe the capture topology (`CAPTURE_CHANNEL_ORIGIN`, **held**), settle any legal basis
(`TRANSCRIPTION_CONSENT_THRESHOLD`, **held**), or settle any policy boundary or Zoom capability
(`ZOOM_SECURITY_CONSENT_POLICY`, `ZOOM_AI_SERVICES`, **held**).

It **reports** — compare-only, in the direction Stage 1 and Stage 2 recorded it — that this vault holds both
arrival regimes as **registered** identities
(`ZOOM_REALTIME_MEDIA_STREAMS`,
`ZOOM_CLOUD_RECORDING`, under
`ZOOM_MEETING_CONTENT_COLLECTION`) with no recognition
mode recorded against either, and that the registered
`TRANSCRIPT_SEGMENT_MODEL` carries a per-utterance object
with no field for the mode, no field for the emission, and a singular pointer back into *"the raw"* — and
**repairs nothing**: those identities, together with
`ZOOM_TRANSCRIPT_ARTIFACT`,
`MULTIMEDIA_EVIDENCE_UNIT_MODEL`,
`AI_MEETING_JUDGMENT_POLICY`,
`MEETING_TIMELINE_ALIGNMENT` and
`MEETING_MODALITY_COVERAGE_MAP`, are **registered**, and
no verdict of theirs is re-decided, no field renamed, no field proposed, no schema corrected. It defines
none of the dated ENTITIES and **rebuilds none of the tables Stage 1 dropped** — the hosted-API prices, the
checkpoint parameter counts, the measured resource figures and the published accuracy percentages are cited
only as dated evidence of a structural claim, typed as dated wherever they appear, and **no price and no
percentage appears anywhere.** And it **makes no choice: it selects no mode, sets no latency budget, prefers
no emission, reconciles nothing, and recommends no product.**

## Derivation

Generated LAST in the concept-to-skill closure for `TRANSCRIPTION_TIMING_MODE`, by reading each prior
stage's finalized file and deriving the next — no stage from memory, none skipped:

- Identity → `_identity/TRANSCRIPTION_TIMING_MODE.md`
  (the meaning: batch and streaming are two different recognition SYSTEMS rather than one system at two
  speeds, because vendors commonly run a separate ASR system for streaming; the difference is structural —
  streaming has only the audio that has arrived and may not look forward because looking forward IS latency,
  while batch has the whole recording and can; the penalty is located rather than uniform, largest exactly
  where this corpus lives; and the two modes emit different NUMBERS of transcripts, so a live pipeline must
  decide which of provisional and final is the record, because both were emitted and they disagree)
- Goal → `_goal/transcription_timing_mode_goal.md`
  (`definesGoal` — make the mode an explicit, recorded property of the record and require exactly one
  emission to be designated: as a MODE not a speed / carried with the record not the configuration / with
  the penalty recorded as LOCATED / with exactly one emission designated where more than one exists)
- Task → `_task/transcription_timing_mode_task.md`
  (`requiresTask` — the G1–G9 gate ladder, G1 uniquely one-way because modes introduced as two speeds are
  described correctly and about the wrong kind of difference thereafter, and G9 uniquely discharged by
  **two** withholdings: the claim that belongs to element 7, and the decision that belongs to the operator)
- Knowledge → `_knowledge/transcription_timing_mode_knowledge.md`
  (`requiresKnowledge` — K1–K5, K5 underneath: **the recognizer does not say which emission is the record**,
  and the determination is made by default when it is not made on purpose)
- Method → `_method/transcription_timing_mode_method.md`
  (`appliedThrough` → `developsSkill` — the T1–T9 ordered tests these 9 steps realize)
- Source → `transcript_handoff_format_reference_2026_07_27.md`
  **§3 L54-L91**, the **SOLE** admitted span `SP-transcript_handoff_format_reference_2026_07_27-05`: the
  four-row comparison of streaming against batch; *"vendors commonly run a separate ASR system for
  streaming, trading accuracy for speed"*; *"looking forward IS latency, so it is not done"*; the
  significantly higher streaming error rate and the gap's location on noisy, accented and code-switched
  speech; the three-source convergence and *"it is largest exactly where this corpus lives"*; and the
  closing paragraph that a post-recording pipeline *"gives up nothing by not streaming"* while a live one
  *"must decide which of provisional and final is the record — because both were emitted, and they
  disagree."* Stage 1
  `## HarvestedCandidates`
  row 12 lists **one** source unit against this candidate
- Declared cross-span read (**cited, not admitted**) →
  `transcription_engine_reference_2026_07_27.md`
  **§1 L44-L57** (the 30-second receptive field and the two long-form strategies — read **in order to draw
  the boundary against it**, since it is a within-batch strategy choice belonging to
  `TRANSCRIPTION_ENGINE_PROFILE`, **sealed**) and **§2
  L84-L86** (the dated vendor notes that a provider shipped multilingual streaming and that another
  positions on latency — one dated entity, used once, carrying no price; the posture and the prices are
  `AUDIO_PROCESSING_LOCALITY`'s, **sealed**)
- Chain neighbours — **they differ in kind, which is new here**: `sequencePrevious` =
  `SPEAKER_ATTRIBUTION_BASIS` (**sealed this run**, so the
  pointer targets the real identity file, but a **LINE POSITION and not an edge** — 4-DIAG's P20) ·
  `sequenceNext` = `TRANSCRIPT_EVIDENCE_CLAIM`
  (**its identity file does not exist yet**, so the pointer targets the sealed Stage-3 ordering record — and
  here the pointer and the relation **agree**)
- Chain obligations — **one in, one out, and the inbound one does NOT run along the line**: `follows` =
  `TRANSCRIPTION_ENGINE_PROFILE` (`structures`,
  **sealed**, element 3 — two positions back on the line, which is why the identity carries a
  `followsIdentities` key, the first in this roster) · `precedes` =
  `TRANSCRIPT_EVIDENCE_CLAIM`
  (`grounds`). Stage 3's own
  `## InterlockCheck`
  licenses the divergence: *"neighbours are line positions, `precedes`/`follows` are backbone edges"*
- Held consumer (**cited by name, never absorbed**): `TRANSCRIPT_HANDOFF_FORMAT`, this node's only stated
  consumer in the sealed Stage-2
  `## RelationshipMap`,
  a `## ManualReviewSet`
  record excluded from the ordered members — and the owner of the two other sections of this node's own
  source document
- Provenance chain (resolvable): Stage 3 `## CandidateSetForStage4`
  ← Stage 2 `## C1`
  ← Stage 1 `## C0 Roster`

This terminal skill carries `## Derivation` back to the identity and **no outgoing chain edge**.
