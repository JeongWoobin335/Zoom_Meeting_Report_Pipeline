---
name: TRANSCRIPTION_ENGINE_PROFILE
description: "Record what produced a transcript — checkpoint, runtime and settings as ONE attribution, written while the recognizer is running and bound to the text it emitted — because Whisper is a set of published checkpoints, the runtime that executes them is a separate choice that does not change the checkpoint, and all three common runtimes call the same checkpoints with essentially identical word-error-rate, differing only in throughput and memory. That invariance is real and is scoped to the runtime: in the same settings block, the long-form strategy (sequential/sliding-window with optional previous-text conditioning versus chunked) is documented as NOT equivalent, and nothing in a settings record says which field changes the words and which only changes the speed. Use at every transcription production, before any consumer reads the output — no caption format has a field for engine or settings, only JSON carries them if the producer writes it, and Zoom's transcript is always VTT and therefore arrives with no engine provenance regardless of what its recognizer computed internally, so the attribution is written at production time or the producer is permanently unnameable. Writes the tuple whole rather than by relevance, names the text-affecting settings individually, carries the checkpoint's language behaviour as structure with every published figure typed as dated, and records which models were resident. Does NOT grade the recognizer or say what an aggregate accuracy figure can mean, does NOT settle batch versus streaming or which emission is the record (timing mode is not one of these settings), does NOT state what a line may finally be claimed to show, does NOT describe the pre-recognition gate (the gate is not one of these settings), does NOT settle where the audio may go, what grounds a speaker label, what non-speech audio produces, any confidence number, the capture topology, the legal basis or the carrier format — and recommends no checkpoint, runtime, quantization or strategy."
---

# TRANSCRIPTION_ENGINE_PROFILE

Name what produced a transcript, while it is producing it. The source document separates the two choices in
its opening sentences:

> *"Whisper is a set of published checkpoints. The runtime that executes them is a separate choice, and the
> choice does not change the checkpoint."*

> *"All three call the same checkpoints, so **word-error-rate is essentially identical across them**. What
> differs is throughput and memory. **A pipeline that swaps runtime does not change what the model says; it
> changes how fast and on what hardware.**"*

That last sentence is true, and it is about **the runtime**. In the same record, in the same field as the
quantization setting, sits the long-form strategy — and of its two options the same document says
*"**These are not equivalent.**"* This skill writes the attribution **whole**, at production time, bound to
the text, and then stops: it is the subject three later obligations attach to, and it states none of them.

## When to use it (and when NOT to)

- **Use** at every transcription production, before any consumer reads the output: at runtime selection, at
  configuration, and at every capture whose producer is not already recorded. **While the recognizer is
  running, not afterwards** — no caption format has a field for engine or settings, so afterwards there is
  nothing to read it off.
- **Do not use** to grade the recognizer, or to say what an aggregate accuracy figure can mean, weight or
  localize. That is
  `TRANSCRIPT_ACCURACY_METRIC_LIMIT`,
  the next element, whose identity file does not exist yet. Stage 3 promoted the edge from here to there and
  **hard-rejected the inverse**: *"An aggregate lexical grade is a grade OF a recorded recognizer; **the
  subject precedes the grade.**"* **This skill produces the subject.**
- **Do not use** to settle whether recognition ran in batch or streaming, whether those are one system, or
  which of a recognizer's emissions — provisional or final — is the record. That is
  `TRANSCRIPTION_TIMING_MODE`,
  element 6, not yet authored. Stage 3 hard-rejected the inverse edge naming the exact misreading: it *"would
  make **timing mode a decoding setting inside the profile**, which the sealed `## SingleAxisSeparation`
  explicitly denies."* **`mode: batch` is not one of these settings.**
- **Do not use** to state what a line of the resulting text may finally be said to show. That is
  `TRANSCRIPT_EVIDENCE_CLAIM`,
  element 7, not yet authored, which **composes** this node — *"the claim states a bound; the three state the
  facts the bound quantifies over."* This skill supplies the engine bound. It does not state the claim.
- **Do not use** to describe the pre-recognition gate or what it costs. That is
  `VOICE_ACTIVITY_DETECTION_STAGE`, **sealed**, the
  previous element of this chain. **The gate is not one of this profile's settings** — 4-DIAG called the
  absorption *"the live hazard of this set"* and said why: *"Folding it into TEP would delete that claim."*
- **Do not use** to settle where the audio may go, or what obligations that carries. That is
  `AUDIO_PROCESSING_LOCALITY`, **sealed**, element 1; Stage 3
  rejected the direct edge on `ChainNecessity`. This skill records **what recognized, not where it ran.**
- **Do not use** to say what grounds a speaker label (`SPEAKER_ATTRIBUTION_BASIS`, element 5), to describe
  what non-speech audio produces or how one wrong window affects later ones
  (`TRANSCRIPT_HALLUCINATION_RISK`, **held at
  ManualReview**),
  to supply or interpret any per-segment number (`TRANSCRIPT_CONFIDENCE_SIGNAL`, **held**), to describe the
  capture topology (`CAPTURE_CHANNEL_ORIGIN`, **held**), to settle a legal basis
  (`TRANSCRIPTION_CONSENT_THRESHOLD` / `ZOOM_SECURITY_CONSENT_POLICY`, **held**), to name a carrier as
  correct (`TRANSCRIPT_HANDOFF_FORMAT`, **held**), or to name a Zoom capability (`ZOOM_AI_SERVICES`,
  **held**).
- **Do not use** to choose an engine. **This skill records which producer ran and at what settings, never
  which one is right.**

## Steps (ordered — the scope question first, the stop last)

1. **Scope first: which field is the invariance claim about, and is that scope marked in this record?**
   Before the configuration is opened, settle that *"a pipeline that swaps runtime does not change what the
   model says"* is a claim about **the runtime** — grounded in *"all three call the same checkpoints, so
   word-error-rate is essentially identical across them"* — and that the same document says of the two
   long-form strategies *"**These are not equivalent.**"* If the work is being asked to record less, say here
   that **the sentence licensing it covers one field.** This step is what makes the field set a construction
   rather than a selection.
2. **Establish that a record is being written at production time — and that nothing downstream will supply
   it.** *"It will be in the transcript"* is **not an answer**: TXT, SRT and WebVTT carry **✗** for engine
   and settings; JSON carries them *"**if the producer writes it**"*; and Zoom's transcript is **always VTT**,
   arriving with *"no confidence, no per-word timing, **no engine provenance — regardless of what Zoom's
   recognizer computed internally.**"* Three admissible answers — **this profile, recorded at production**,
   **no profile, recorded as `unrecorded`**, **unknown** — and **`unrecorded` and `unknown` are written as
   values**, never left blank. Reconstruction is not a slower version of recording: a caption format *"is not
   a lossy carrier … it is a carrier with no place to put it"*, so there is no artifact against which a later
   reconstruction could be checked.
3. **Write the tuple whole: checkpoint, runtime, settings, as one record.** Checkpoint because it is the
   model and carries the language behaviour. Runtime because it is the field the corpus certifies as
   output-neutral, and **a certification of neutrality is only checkable against a value someone wrote
   down** — an unrecorded runtime is an unverifiable claim, not an irrelevant one. Settings because that is
   where the text-affecting choices live. **Never write one field as though it were the attribution:**
   *"engine E at settings S"* is one phrase with two variables.
4. **Write the settings at the grain that separates speed from words, and say which is which.** Name the
   **long-form strategy** — sequential/sliding window, *"advance the window to the last decoded timestamp,
   and optionally condition the next window's decoder on the previous transcript"*, versus chunked,
   *"transcribe each independently, stitch at the boundaries"* — because *"the sequential strategy carries
   text forward between windows; the chunked strategy does not."* Name whether **previous-text conditioning**
   was disabled, which the corpus calls *"**the documented mitigation**"*. Name the **quantization** and mark
   it as speed-side: *"~40 % memory reduction, little added latency."* **Never write `settings: default`** —
   a default is a value somebody shipped, not a value somebody recorded. Record the mitigation flag
   **without its failure**: what it mitigates is **held elsewhere**.
5. **Carry the checkpoint's language behaviour as structure, with every figure typed as dated.** The training
   mix is *"~680 K hours, of which **non-English is 17 % (117,113 h) spread across 98 languages**"*, so *"any
   single non-English language is a small fraction of training"*; the documented weak point is
   **code-switching** — *"multiple languages inside one sentence — performs poorly"* — and *"Korean technical
   meetings routinely mix English product and library names into Korean sentences."* Published Korean figures
   on this date: whisper-large **15.2 % WER**, large-v2 **14.3 % WER**, whisper-small **18.05 % CER** on one
   Korean test set. **These are dated measurements of specific versions on specific test sets and are typed
   as dated**; they are evidence that **a profile naming no checkpoint has recorded no language behaviour**,
   and they are not a grade this skill issues or interprets.
6. **Record which models were resident, and record a deferral as a deferral.** *"A transcription model and a
   separate diarization model are **two resident models**. On a single consumer GPU they compete for the same
   VRAM, so pipelines that use both commonly load and release them in phases rather than holding both."* The
   corpus records this as a fact rather than an inference, and **the profile is what says which models were
   loaded when the text was produced.** Where a second model is deferred rather than absent, write
   **`deferred`** — a scheduling fact — and make **no claim about what its output would be evidence of.**
7. **Bind the profile to the text, and record whether the carrier can hold it.** Attach the attribution to
   the **interval**, not to the deployment, because the successors quantify over a line and a profile can
   change between captures. Then record, in the same place, whether the carrier the text is leaving in can
   hold the attribution at all — if it is TXT, SRT or VTT it cannot, and **the binding does not survive the
   handoff.** State that rather than assuming it travels.
8. **State the boundary, by owner.** Record that this is a statement about **which recognizer at which
   settings produced this text** and nothing else, naming each withheld question with the party that holds
   it: what a grade of it can mean (`TRANSCRIPT_ACCURACY_METRIC_LIMIT`, next element); which emission is the
   record (`TRANSCRIPTION_TIMING_MODE`, element 6 — **timing mode is not one of these settings**); what a
   line may show (`TRANSCRIPT_EVIDENCE_CLAIM`, element 7, which composes this); what grounds a speaker label
   (`SPEAKER_ATTRIBUTION_BASIS`, element 5); which audio reached the recognizer
   (`VOICE_ACTIVITY_DETECTION_STAGE`, sealed — **the
   gate is not one of these settings**); where the audio may go
   (`AUDIO_PROCESSING_LOCALITY`, sealed); what non-speech
   audio produces (`TRANSCRIPT_HALLUCINATION_RISK`, held); any confidence number
   (`TRANSCRIPT_CONFIDENCE_SIGNAL`, held); the capture topology (`CAPTURE_CHANNEL_ORIGIN`, held); the legal
   basis (`TRANSCRIPTION_CONSENT_THRESHOLD`, `ZOOM_SECURITY_CONSENT_POLICY`, held); the carrier
   (`TRANSCRIPT_HANDOFF_FORMAT`, held); Zoom's capability surface (`ZOOM_AI_SERVICES`, held). This step
   exists because **a named producer reads as a characterized producer**, and the distance between *this is
   what made the words* and *this is how good the words are* is the whole of what is not being said.
9. **Stop: name the producer, and say nothing about it.** Do not grade the engine, do not recommend a
   checkpoint, runtime, quantization or strategy, do not state which emission is the record, do not state
   what a line may be claimed to show, do not declare the transcript trustworthy because its producer is
   named. Hand forward the tuple, the settings at their grain, the language behaviour as structure, the
   residency, the binding and its survival, and the boundary; hand each withheld decision to its owner **by
   name**. This is the only step discharged by an omission, and it is a hard one: the file will read as
   unfinished, **because the three things a reader wants next are owned by three members that do not exist
   yet.** 4-DIAG made it an obligation on this closure by name — *"**TEP's closure records the
   checkpoint/runtime/settings attribution and stops there.**"*

## Worked instance

*Run against this vault's own deployment as it actually stands on **2026-07-27**, using only what this vault
and this run's sealed records contain. Nothing about the deployment is assumed beyond what is recorded.*

- **Step 1 (scope):** the question this pipeline would naturally ask is *which runtime should we use* — a
  question with three documented answers and a benchmark to settle it. The scope question is asked instead:
  **which field is the invariance claim about?** The runtime. So the answer to *which runtime* changes
  throughput and memory and **not the words**, and the fields that do change the words are still unrecorded
  and still unasked about. That reordering is the whole of step 1.
- **Step 2 (is a record being written):** the two preceding closures in this run measured what this vault
  holds. Element 1 recorded the audio-processing posture as **`unsettled`**
  (`AUDIO_PROCESSING_LOCALITY`, sealed) on the ground that
  **this vault records no engine**; element 2 recorded the pre-recognition gate as **`unrecorded`**
  (`VOICE_ACTIVITY_DETECTION_STAGE`, sealed) because no
  engine recorded means no gate recorded either. **The value written here is therefore `unrecorded`** — and
  the finding is stated with its teeth in: **`unrecorded` is not `default`.** A pipeline whose profile is
  unrecorded is not running no engine; it is running whatever the runtime shipped, at whatever settings the
  runtime shipped them, with nobody who can say which. **This is the third consecutive measured absence in
  this run's chain, and it is the one the other two were derived from.**
- **Step 3 (the tuple):** no checkpoint, no runtime and no settings are recorded, because no profile is. What
  **is** recorded is the shape the record must take when one exists — three fields, one attribution — so that
  whoever first writes one inherits the tuple rather than a model name. The empty record is written with all
  three field names present and all three values `unrecorded`, which is the only form in which the absence is
  legible as three absences rather than one.
- **Step 4 (settings grain):** recorded as unrecorded **at the grain**, which is the step that would
  otherwise silently collapse. The strategy field and the conditioning flag are named individually and
  marked **words-side**; quantization is named and marked **speed-side**. Had this record said
  `settings: unknown`, it would have hidden the fact that the two questions are of different kinds — which
  is exactly the substitution step 4 exists to refuse.
- **Step 5 (language behaviour):** recorded structurally and **not** as a number about this deployment. This
  vault's meetings are the Korean technical case the corpus names — mixing English product and library names
  into Korean sentences — and the corpus's documented weak point is **code-switching**. That is recorded as
  a structural property attaching to whatever checkpoint is eventually named. **The percentages are quoted
  once, typed as dated, and no accuracy claim about this deployment is derived from them** — the meaning of
  such a figure is the next element's.
- **Step 6 (residency):** recorded as **one resident model when a profile exists, and speaker diarization
  `deferred`.** The deferral is the operator's own scheduling decision — **deferred by the operator, not
  excluded** — recorded as such and weakening nothing; every stage of this run recorded that the deferral was
  given no weight, and it is given none here. What a diarization model's output would be evidence of is
  `SPEAKER_ATTRIBUTION_BASIS`'s, element 5, and is not derived here.
- **Step 7 (bind, and carrier capacity):** the profile is written as a property of the produced text rather
  than of the deployment, because there will be nothing later to read it off. **This step is where the
  instance turns:** the transcript path this vault already models most richly is Zoom's, and Zoom's
  transcript is **always VTT** — so **even a perfectly recorded Zoom-side profile would not arrive**, and no
  care at the receiving end recovers it. The corpus is explicit that this is not a criticism of the
  recognizer: *"A more accurate Zoom transcript would arrive with exactly the same missing fields."* Which
  carrier should be used instead is `TRANSCRIPT_HANDOFF_FORMAT`'s, **held at ManualReview**, and is not
  settled here.
- **Step 8 (boundary, by owner):** recorded — the grade is element 4's, the emission choice element 6's, the
  claim element 7's, the speaker label element 5's, the gate and the posture the two sealed predecessors',
  and the fabrication behaviour, the confidence instruments, the capture topology, the legal basis, the
  carrier and Zoom's capability surface all belong to candidates **held at ManualReview this run.** Also
  recorded, and carefully: **this system's capture is a single mixed system-output loopback stream with no
  separate microphone channel.** That is a **deployment fact about this one system** — not a claim about what
  the corpus says and not a general property of captures — and what such a topology costs is
  `CAPTURE_CHANNEL_ORIGIN`'s, **held**, and is not derived here.
- **Step 9 (stop):** the record does **not** name a recommended checkpoint or runtime, does **not** say
  whether to quantize, does **not** choose a long-form strategy, does **not** say when transcription should
  run, does **not** state what any resulting line may be claimed to show, and does **not** call the pipeline
  trustworthy on the strength of an attribution it does not yet have. Each withheld decision is named with
  its owner.

**Outcome:** this system's transcription engine profile is **`unrecorded` as of 2026-07-27, and `unrecorded`
is not `default`** — recorded as three field-level absences rather than one, with the words-side settings
named individually so the gap is legible at the grain that matters; **the carrier finding stands independently
of the gap**, since Zoom's always-VTT path would not carry a profile even if one were written, which is the
one claim this record can make at full strength today. **And it matches what this run already found:**
Stage 1 admitted this candidate because *"which recognizer, at which settings, produced the words is a slot no
registered identity fills"*, Stage 2 kept it whole because checkpoint/runtime/settings are *"separable fields
of one identification"* and *"the tuple is the unit of attribution"*, and Stage 3 placed it third and called
it the hub — *"an attribution 'engine E at settings S produced these words' presupposes which audio reached
E… three distinct obligations leave it."* The gap is measured, not theoretical — and this file is the first
thing in the vault that can hold the answer.

## Boundary

This skill records **which recognizer, at what settings, produced a transcript**, and **stops at the
record**. It does **not** grade the recognizer or state what an aggregate accuracy figure can mean, weight or
localize — that is
`TRANSCRIPT_ACCURACY_METRIC_LIMIT`,
the next element, not yet authored, and *"the subject precedes the grade."* It does **not** settle batch
versus streaming or which emission is the record —
`TRANSCRIPTION_TIMING_MODE`,
element 6, not yet authored — and **timing mode is not one of these settings**, which Stage 3 fixed by
hard-rejecting the inverse edge. It does **not** state what a line may finally show —
`TRANSCRIPT_EVIDENCE_CLAIM`,
element 7, not yet authored, which **composes** this node; its span §10 is one of this node's own co-harvested
spans, and what is taken from it is exactly the phrase *"produced by engine E at settings S"* as evidence
that the tuple is a required subject — **not the claim, not its caveat, and not its distance from "X said
Y".** It does **not** describe the pre-recognition gate or its costs
(`VOICE_ACTIVITY_DETECTION_STAGE`, **sealed**, the
previous element — **the gate is not one of these settings**), and does **not** settle where the audio may go
(`AUDIO_PROCESSING_LOCALITY`, **sealed**, the direct edge
rejected on `ChainNecessity`). It does **not** say what grounds a speaker label
(`SPEAKER_ATTRIBUTION_BASIS`), describe what non-speech audio produces or how errors propagate
(`TRANSCRIPT_HALLUCINATION_RISK`, **held** — the flag that mitigates it is recorded, the failure is not
described), supply or interpret any per-segment number (`TRANSCRIPT_CONFIDENCE_SIGNAL`, **held**, against the
registered `TRANSCRIPT_SEGMENT_MODEL`), describe the capture
topology (`CAPTURE_CHANNEL_ORIGIN`, **held**), settle any legal basis (`TRANSCRIPTION_CONSENT_THRESHOLD`,
`ZOOM_SECURITY_CONSENT_POLICY`, **held**), name any carrier as correct (`TRANSCRIPT_HANDOFF_FORMAT`,
**held**), or name any Zoom capability (`ZOOM_AI_SERVICES`, **held**). It **reports** — compare-only, in the
direction Stage 1 and Stage 2 recorded it — that no registered identity says which recognizer produced the
words, and that a transcript arriving on Zoom's always-VTT path carries no engine provenance, and **repairs
nothing**: `ZOOM_TRANSCRIPT_ARTIFACT`,
`TRANSCRIPT_SEGMENT_MODEL`,
`ZOOM_CLOUD_RECORDING` and
`MULTIMEDIA_EVIDENCE_UNIT_MODEL` are **registered**, and
no verdict of theirs is re-decided, no field renamed, no schema corrected. It defines none of the dated
ENTITIES and **rebuilds none of the tables Stage 1 dropped** — the checkpoint parameter counts, the measured
VRAM and real-time figures, the published accuracy percentages and the hosted-API prices are cited only as
dated evidence of a structural claim, typed as dated wherever they appear. **It chooses nothing, benchmarks
nothing, grades nothing, and recommends no checkpoint, runtime, quantization or strategy.**

## Derivation

Generated LAST in the concept-to-skill closure for `TRANSCRIPTION_ENGINE_PROFILE`, by reading each prior
stage's finalized file and deriving the next — no stage from memory, none skipped:

- Identity → `_identity/TRANSCRIPTION_ENGINE_PROFILE.md`
  (the meaning: what produced a transcript is a tuple of independently variable choices that is one act of
  attribution, whose fields differ in whether they change the words or only the speed, which nothing in the
  record distinguishes and no carrier is obliged to hold — so it is recorded whole at production time or the
  producer is unnameable)
- Goal → `_goal/transcription_engine_profile_goal.md`
  (`definesGoal` — make the producer of every transcript line nameable: whole because the fields are not of
  one kind / at the grain that includes the text-affecting settings / at the moment of production / bound to
  the text)
- Task → `_task/transcription_engine_profile_task.md`
  (`requiresTask` — the G1–G9 gate ladder, G1 uniquely one-way and G9 uniquely discharged by leaving a record
  that reads as unfinished because its three natural continuations are owned by unwritten members)
- Knowledge → `_knowledge/transcription_engine_profile_knowledge.md`
  (`requiresKnowledge` — K1–K5, K5 underneath: the invariance claim is scoped to the runtime and the record
  does not mark its scope, which is what makes an incomplete profile defensible rather than merely thin)
- Method → `_method/transcription_engine_profile_method.md`
  (`appliedThrough` → `developsSkill` — the T1–T9 ordered tests these 9 steps realize)
- Source → `transcription_engine_reference_2026_07_27.md`
  (engine-reference material, **§1 L9-L23** the admitted span
  `SP-transcription_engine_reference_2026_07_27-02`: Whisper as a set of published checkpoints, the runtime as
  a separate choice that does not change the checkpoint, the three runtimes and their formats, word-error-rate
  essentially identical across them, and *"a pipeline that swaps runtime does not change what the model says;
  it changes how fast and on what hardware"*)
- Source (secondary, **co-harvested at Stage 1**, `## HarvestedCandidates` row 1) →
  `transcription_evidence_semantics_2026_07_27.md`
  **§10 L195-L212**, `SP-transcription_evidence_semantics_2026_07_27-11`: the requirement that the strongest
  honest claim name *"engine E at settings S"* — taken as evidence that the tuple is a required **subject**,
  the claim itself belonging to element 7
- Source (tertiary, **co-harvested at Stage 1**, same row) →
  `transcript_handoff_format_reference_2026_07_27.md`
  **§4 L92-L109**, `SP-transcript_handoff_format_reference_2026_07_27-06`: what a downstream consumer
  receives, that JSON can carry the engine and settings *"written by a producer that chose to record it"*, and
  *"Recording the signals does not make them sufficient. Not recording them makes the question unaskable."*
- Chain neighbours: `sequencePrevious` = `VOICE_ACTIVITY_DETECTION_STAGE`
  (**sealed this run**, so the pointer targets the real identity file; the ForwardBackbone edge `produces`
  inbound — the gate's outcome is literally this node's input) ·
  `sequenceNext` = `TRANSCRIPT_ACCURACY_METRIC_LIMIT`
  (the ForwardBackbone edge `measures` outbound; **its identity file does not exist yet**, so the pointer
  targets the sealed Stage-3 ordering record — a real, heading-exact anchor rather than a dangling file link)
- Chain obligations (`precedes`, **three** — this node is the hub):
  `TRANSCRIPT_ACCURACY_METRIC_LIMIT`
  (`measures`) ·
  `TRANSCRIPTION_TIMING_MODE`
  (`structures`) ·
  `TRANSCRIPT_EVIDENCE_CLAIM`
  (`composes`) — **none of the three identity files exists yet**, so all three pointers target sealed Stage-3
  ordering records
- Provenance chain (resolvable): Stage 3 `## CandidateSetForStage4`
  ← Stage 2 `## C1`
  ← Stage 1 `## C0 Roster`

This terminal skill carries `## Derivation` back to the identity and **no outgoing chain edge**.
