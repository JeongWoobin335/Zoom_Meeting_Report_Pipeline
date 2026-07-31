---
name: TRANSCRIPT_ACCURACY_METRIC_LIMIT
description: "Bound what an aggregate accuracy figure can be read to mean — carry, inseparably from the figure itself, what it was measured over and the explicit statement that it cannot say WHICH words were lost — because Word Error Rate is the field's default metric, is computed at the lexical level, and assigns uniform cost to every token and every edit operation, so a misrecognized personal name, product name, figure or decision verb counts exactly the same as a misrecognized function word. It captures no semantic similarity and carries no context about the error — only substitution, insertion and deletion counts — an improvement in it guarantees no perceptible improvement for a consumer of the transcript, it varies with background noise, accent, audio quality and crosstalk, and the literature describes it as unable to fully characterize a system. So '15 % WER' states that roughly one word in seven is wrong and states nothing about which word, while a meeting's value is concentrated in exactly the tokens it weights like every other: names, numbers, and the words that carry a decision. Use wherever an accuracy figure is quoted as evidence about a transcript, and before any figure reaches a schema with a per-unit slot to put it in. The figure is not wrong — that is why the misuse is undetectable, and why the limit is written into the figure's own record rather than attached as a caution. Refuses two substitutions: a better metric (Diarization Error Rate shows the same blindness in a different instrument) and a per-segment confidence instrument (a different object). Does NOT name or re-derive the recognizer the grade is OF, does NOT state what a line may finally be claimed to show, does NOT say what grounds a speaker label or what a diarization metric grades, does NOT compare batch and streaming error rates, does NOT describe the pre-recognition gate or where the audio may go, does NOT describe fabrication or error propagation, supplies no confidence number, settles no capture topology, legal basis or carrier format — and proposes no replacement metric, threshold or acceptance criterion."
---

# TRANSCRIPT_ACCURACY_METRIC_LIMIT

Bound what a grade of a recognizer can mean. The source document is titled by its own finding — *"The
standard accuracy number cannot tell you which words were lost"* — and it fixes the level in its first
sentence:

> *"Word Error Rate is the field's default metric and is computed at the **lexical level**."*

> *"It **assigns uniform cost to every token and every edit operation**, so a misrecognized personal name,
> product name, figure, or decision verb counts exactly the same as a misrecognized function word."*

> *"So '15 % WER' states that roughly one word in seven is wrong. It states nothing about **which** word, and
> a meeting's value is concentrated in exactly the tokens WER weights like every other: **names, numbers, and
> the words that carry a decision.**"*

**The figure is not wrong.** It is correct, sourced, reproducible and non-localizing — which is why there is
nothing for any check to catch, and why this skill writes the limit into the figure's own record rather than
attaching it as a caution. It bounds a grade and then stops: what may be asserted once the bound is stated is
the whole subject of the one member this node precedes.

## When to use it (and when NOT to)

- **Use** wherever an accuracy figure is quoted as evidence about a transcript — in a vendor comparison, an
  engine selection note, a quality report, or an evidence record — and **before any figure reaches a schema
  with a per-unit slot to put it in.** The registered
  `MULTIMEDIA_EVIDENCE_UNIT_MODEL` carries
  `evidence_quality` and `confidence` as **per-unit** slots; an aggregate figure fits one without a type
  error, a conversion, or a moment at which anybody chose to do it.
- **Do not use** to name, describe or re-derive the recognizer the grade is a grade OF. That is
  `TRANSCRIPTION_ENGINE_PROFILE`, **sealed**, the previous
  element of this chain. Stage 3 promoted the edge from there to here and **hard-rejected the inverse**: *"An
  aggregate lexical grade is a grade OF a recorded recognizer; **the subject precedes the grade.**"* **This
  skill is the grade; the subject is already sealed.**
- **Do not use** to state what a line of transcript may finally be said to show. That is
  `TRANSCRIPT_EVIDENCE_CLAIM`,
  element 7, **this skill's only outbound obligation**, whose identity file does not exist yet. Stage 3 named
  the contribution exactly: this bound is *"what stops a per-line claim from being read as a per-unit
  guarantee."* **This skill supplies the bound. It does not state the claim.**
- **Do not use** to say what grounds a speaker label, or what a diarization metric is a grade of. That is
  `SPEAKER_ATTRIBUTION_BASIS`,
  element 5, not yet authored — and this skill's `sequenceNext` **by line position only**, since Stage 3
  promoted no edge between them. The corpus's own remark that Diarization Error Rate *"can be dominated by
  long speakers … **the same blindness as §6, in a different metric**"* is taken here as evidence of a
  **shape** and of nothing else. 4-DIAG swept the pair: *"Same genus, different content … neither derives the
  other, and bucket co-membership licenses nothing."*
- **Do not use** to compare batch and streaming error rates or to say when recognition should run. That is
  `TRANSCRIPTION_TIMING_MODE`,
  element 6, not yet authored; 4-DIAG fixed the pair as independent because *"one is about which system, the
  other about what any figure can mean."*
- **Do not use** to describe the pre-recognition gate or what it costs. That is
  `VOICE_ACTIVITY_DETECTION_STAGE`, **sealed**, element
  2 — and 4-DIAG called this pair *"the nearest approach to a duplicate in the whole set."* Stage 3
  manufactured the direct edge and **rejected it on `ChainNecessity`**: the shared claim, *a silent loss is
  one an aggregate grade cannot localize*, is *"a common limitation, **not a hand-off obligation.**"*
- **Do not use** to settle where the audio may go
  (`AUDIO_PROCESSING_LOCALITY`, **sealed**, element 1 — 4-DIAG
  found **no grounded predicate at all** between them), to describe what non-speech audio produces or by what
  mechanism one wrong window poisons later ones (`TRANSCRIPT_HALLUCINATION_RISK`, **held at
  ManualReview**),
  to supply or interpret any per-segment number (`TRANSCRIPT_CONFIDENCE_SIGNAL`, **held**), to describe the
  capture topology (`CAPTURE_CHANNEL_ORIGIN`, **held**), to settle a legal basis
  (`TRANSCRIPTION_CONSENT_THRESHOLD` / `ZOOM_SECURITY_CONSENT_POLICY`, **held**), to name a carrier as correct
  (`TRANSCRIPT_HANDOFF_FORMAT`, **held**), or to name a Zoom capability (`ZOOM_AI_SERVICES`, **held**).
- **Do not use** to improve, replace or compute a metric. **This skill states what a figure cannot mean,
  never what a better figure would.**

## Steps (ordered — the nothing-to-correct question first, the stop last)

1. **Nothing to correct: is anything here incorrect, and if not, where exactly is the defect?** Before the
   figure is written and before any qualification is drafted, settle that everything the metric reports it
   reports accurately — *"computed at the lexical level"* — so **the defect is not in the value, it is in the
   question the value is being read as answering.** Settle also that there is **no moment of misuse**: the
   step from *one word in seven is wrong* to *this word is probably right* is assumed by the shape of the
   question a consumer asks, never written, therefore never reviewed, so there is no authoring step for a
   control to attach to. If the work is being asked to improve or replace the number, **say here that the
   number is not the thing that is wrong.** This step is what makes the record a prohibition rather than a
   caution.
2. **Fix the object before quoting the figure.** State the **level** (lexical), the **operation** being
   counted (*"only substitution, insertion, deletion counts"*), and the **extent** — an aggregate over a body
   of material, not a per-item score. **Never introduce it as "the transcript's accuracy":** that names it as
   a property of the transcript, and every later qualification then correctly qualifies the wrong object,
   with no later step re-opening the question.
3. **State the uniform cost, and name what it flattens.** *"Assigns uniform cost to every token and every edit
   operation, so a misrecognized personal name, product name, figure, or decision verb counts exactly the
   same as a misrecognized function word."* **Name the four classes and the contrast**, and state the
   uniformity **twice** — over tokens and over operations — because holding only the token half leaves a
   weighted variant looking like a fix while the number still cannot say what *kind* of failure occurred.
4. **State the three absences separately.** (a) *"Does not capture semantic similarity"* — a substitution that
   preserves meaning and one that inverts it are the same edit, and the figure is identical under both. (b)
   *"Carries no context about the error"* — the errors are not carried, so a breakdown is a **different
   measurement**, not a finer read of this one. (c) *"Does not necessarily correlate with downstream task
   performance: an improvement in WER does not guarantee any perceptible improvement for a consumer of the
   transcript"* — **record this in both directions**: a better figure is not a promise, and an unchanged
   figure is not a reassurance. **Never collapse the three into "it's a rough measure"**, which loses all
   three and concedes that a less rough measure would settle it.
5. **State the asymmetry, and state it as ADVERSE.** *"'15 % WER' states that roughly one word in seven is
   wrong. It states nothing about **which** word, and a meeting's value is concentrated in exactly the tokens
   WER weights like every other: names, numbers, and the words that carry a decision."* Record that the two
   distributions run **against** each other, so the figure is least informative exactly where the transcript
   is most load-bearing. **Never record the uniformity as a neutral property** — a neutral-sounding limit is
   one a reader files as pedantry. And **type every figure as dated**: the illustrative *"15 %"*, and the
   published Korean figures whisper-large **15.2 % WER**, large-v2 **14.3 % WER**, whisper-small **18.05 %
   CER** on one Korean test set, are dated measurements of specific versions on specific test sets — they
   appear as evidence that the limit has bite on this corpus's language case, **never as substance and never
   as a grade this skill issues.**
6. **State that the rate is not uniform inside one recording, and name the mechanism's owner.** *"Transcript
   errors are **not necessarily independent**, and error rate is **not necessarily uniform across a
   recording**. One bad minute at 00:04 can be the cause of bad minutes at 00:40."* So the aggregate averages
   a **clustered** distribution — a second, independent reason it cannot localize, and a stronger one than
   uniformity alone. **Record the consequence for the average and nothing else**: what produces the
   clustering belongs to `TRANSCRIPT_HALLUCINATION_RISK`, **held**.
7. **Record the measurement scope with the figure.** It *"varies with background noise, accent, audio quality,
   and crosstalk, and is explicitly described in the literature as **unable to fully characterize a
   system**."* Record the material, the conditions, and that last sentence — it is what forbids reading the
   figure as a property of the recognizer rather than of a measurement. **A figure without its material is not
   an imprecise fact; it is a number with no subject**, and it looks exactly like one that has one.
8. **Bind the limit to the figure, and refuse the two substitutions.** Write the limit into the **same record
   that carries the value**, never as a note beside it: the value travels through every copy, summary and
   schema migration, and the note does not. Then refuse both substitutions in the record, with reasons: **a
   better metric** — Diarization Error Rate shows *"the same blindness … in a different metric"*, so a
   replacement relocates the problem and arrives with the authority of having addressed it; **a per-segment
   instrument in place of the bound** — a different object, whose behaviour is `TRANSCRIPT_CONFIDENCE_SIGNAL`'s,
   **held**.
9. **State the boundary by owner, then stop: bound the grade and assert nothing.** Name each withheld question
   with the party that holds it — the recognizer the grade is of
   (`TRANSCRIPTION_ENGINE_PROFILE`, sealed, the previous
   element); what a line may finally show (`TRANSCRIPT_EVIDENCE_CLAIM`, element 7, this skill's only outbound
   obligation); what grounds a speaker label and what DER grades (`SPEAKER_ATTRIBUTION_BASIS`, element 5);
   which mode ran (`TRANSCRIPTION_TIMING_MODE`, element 6); which audio reached the recognizer
   (`VOICE_ACTIVITY_DETECTION_STAGE`, sealed); where the
   audio may go (`AUDIO_PROCESSING_LOCALITY`, sealed); the
   fabrication behaviour (`TRANSCRIPT_HALLUCINATION_RISK`, held); any confidence number
   (`TRANSCRIPT_CONFIDENCE_SIGNAL`, held); the capture topology (`CAPTURE_CHANNEL_ORIGIN`, held); the legal
   basis (`TRANSCRIPTION_CONSENT_THRESHOLD`, `ZOOM_SECURITY_CONSENT_POLICY`, held); the carrier
   (`TRANSCRIPT_HANDOFF_FORMAT`, held); Zoom's capability surface (`ZOOM_AI_SERVICES`, held). Then **stop**:
   do not state what any line may be claimed to show, do not propose a replacement metric, threshold or
   acceptance criterion, do not grade any recognizer or rank any checkpoint, do not say whether a transcript
   is good enough for a purpose, and do not convert the bound into a per-unit score by any route including a
   conservative one. **This is the only step discharged by an omission, and it is a hard one: the file will
   read as unfinished, because the constructive half of its own finding — what you CAN say once the bound is
   stated — is the entire subject of the one member this node precedes, and that member does not exist yet.**

## Worked instance

*Run against this vault's own deployment as it actually stands on **2026-07-27**, using only what this vault
and this run's sealed records contain. Nothing about the deployment is assumed beyond what is recorded.*

- **Step 1 (nothing to correct):** the question this pipeline would naturally ask is *what is our WER, and is
  it good enough* — a question with a published answer available for every checkpoint in the corpus. The
  nothing-to-correct question is asked instead: **is anything here incorrect?** No. The published figures are
  right; the vault simply has no figure of its own, and would not know what a figure of its own licensed if
  it had one. That reordering is the whole of step 1.
- **Step 2 (fix the object):** the object is a count of edit operations over word-forms, aggregated over a
  body of material. **The vault holds no such count for its own recognizer**, and the counts it can reach are
  aggregates over **somebody else's** material.
- **Step 3–4 (uniform cost, three absences):** recorded structurally. This vault's downstream consumers —
  the registered report schema, the judgment set, the evidence index — are built to carry **names, decisions
  and figures**, which are exactly the four classes the metric flattens. Recorded as the reason the
  uniformity is not a neutral property here specifically.
- **Step 5 (asymmetry, and the dated figures):** the corpus's published Korean figures — whisper-large
  **15.2 % WER**, large-v2 **14.3 % WER**, whisper-small **18.05 % CER** — are quoted **once**, typed as
  dated, and **no accuracy claim about this deployment is derived from them.** They are evidence of bite:
  the documented weak point of the checkpoint family is code-switching, and this vault's meetings are the
  Korean technical case that mixes English product and library names into Korean sentences — **which is to
  say, the case where the flattened classes are exactly the tokens most at risk.** That is a statement about
  where the limit bites, not a grade of anything, and interpreting either figure as a grade is refused at
  step 9.
- **Step 6 (non-uniformity inside the recording):** recorded as the consequence for the average and no
  further. **The mechanism is named by owner and described nowhere**, and its own spans (§2 and §4) were read
  in order not to use them.
- **Step 7 (measurement scope):** and here the instance turns. **There is no scope to record, because there
  is no figure.** Element 3 sealed this system's engine profile as **`unrecorded`**
  (`TRANSCRIPTION_ENGINE_PROFILE`), on the finding that
  *"this vault records no engine."* **A grade requires a subject**, and Stage 3 said so in advance — an
  aggregate lexical grade *"is a grade OF a recorded recognizer and is unattributable without it."* So the
  honest value here is not `unrecorded` in the sense the three previous elements meant it. It is
  **`ungradeable-as-recorded`**: not a figure somebody failed to write down, but a figure that **could not
  have been written down** while the producer is unnamed. Any figure quoted against this pipeline today is a
  figure about a checkpoint the vault has not recorded using, on material the vault did not supply.
- **Step 8 (bind, and refuse the substitutions):** the binding is recorded as the shape any future figure
  must take — value, material, conditions and the non-localization statement in one record — so that whoever
  first measures one inherits the bound rather than a percentage. Both substitutions are refused in the same
  place: **no better metric is proposed**, and **no per-segment instrument is offered as a stand-in**, the
  second mattering here because the registered
  `TRANSCRIPT_SEGMENT_MODEL` already carries a per-segment
  confidence field and is therefore the nearest available thing to reach for.
- **Step 9 (boundary, then stop):** recorded — the recognizer is element 3's, sealed; the claim is element
  7's; the label basis and DER are element 5's; the mode is element 6's; the gate and the posture are the two
  sealed predecessors'; and the fabrication behaviour, the confidence instruments, the capture topology, the
  legal basis, the carrier and Zoom's capability surface all belong to candidates **held at ManualReview this
  run.** Also recorded, and carefully: **this system's capture is a single mixed system-output loopback
  stream with no separate microphone channel.** **Crosstalk** is one of the four conditions the corpus says
  the figure varies with, and a single mixed stream is the topology in which crosstalk is maximal — so the
  deployment fact is recorded **as a reason the eventual figure's measurement scope will matter**, and
  nothing more. It is a **deployment fact about this one system**, not a claim about what the corpus says and
  not a general property of captures; what such a topology costs is `CAPTURE_CHANNEL_ORIGIN`'s, **held**, and
  is not derived here. And the operator's speaker diarization is **deferred by the operator, not excluded** —
  recorded as such, weakening nothing here and shrinking nothing of element 5's.

**Outcome:** this system has **no aggregate grade of its own recognizer, and could not have one as recorded**
— the fourth consecutive measured absence in this run's chain (posture `unsettled`, gate `unrecorded`,
profile `unrecorded`, grade `ungradeable-as-recorded`) and **the first that is a CONSEQUENCE rather than an
omission.** The three before it were things that could have been recorded and were not; this one could not
have been recorded even with perfect discipline, because a grade needs a named subject and the subject is
unrecorded. **That is a stronger finding than a fourth gap**, and it is the one claim this record can make at
full strength today. **And it matches what this run already found:** Stage 1 admitted this candidate against
the registered evidence-unit model because it names *"why an aggregate lexical accuracy figure cannot be read
as a per-unit guarantee — a bound on what a grade can mean, not a grade"*; Stage 2 kept it whole as *"a bound
on what an aggregate uniform-cost lexical grade can mean … one source unit, one role, one outcome"*; and
Stage 3 placed it fourth and hard-rejected the inverse edge because *"the subject precedes the grade."* The
gap is measured, not theoretical — and it is the first one in this chain that the chain itself predicted.

## Boundary

This skill states **what an aggregate lexical grade can be read to mean**, and **stops at the bound**. It does
**not** name, describe or re-derive the recognizer the grade is a grade OF — that is
`TRANSCRIPTION_ENGINE_PROFILE`, **sealed**, the previous
element, and *"the subject precedes the grade."* **No checkpoint, runtime, decoding setting, long-form
strategy, quantization, residency fact or carrier-capacity claim appears here.** It does **not** state what a
line may finally be said to show —
`TRANSCRIPT_EVIDENCE_CLAIM`,
element 7, not yet authored, **this skill's only outbound obligation** — so no per-line assertion, no
hypothesis formulation and no distance from *"X said Y"* appears anywhere. It does **not** say what grounds a
speaker label or what a diarization metric is a grade of
(`SPEAKER_ATTRIBUTION_BASIS`,
element 5, not yet authored; the DER remark is taken as **shape**, and nothing of diarization's subject is
taken); does **not** compare recognition modes
(`TRANSCRIPTION_TIMING_MODE`,
element 6 — streaming's higher error rate is that member's and is neither stated nor interpreted here); does
**not** describe the pre-recognition gate or its two-sided cost
(`VOICE_ACTIVITY_DETECTION_STAGE`, **sealed**, element 2
— the direct edge rejected on `ChainNecessity`, the shared claim *"a common limitation, not a hand-off
obligation"*); and does **not** settle where the audio may go
(`AUDIO_PROCESSING_LOCALITY`, **sealed**, element 1 — no
grounded predicate at all). It does **not** describe what non-speech audio produces or the mechanism by which
errors propagate (`TRANSCRIPT_HALLUCINATION_RISK`, **held** — the consequence for the average is recorded,
the cause is not), supply or interpret any per-segment number (`TRANSCRIPT_CONFIDENCE_SIGNAL`, **held**,
against the registered `TRANSCRIPT_SEGMENT_MODEL`), describe
the capture topology (`CAPTURE_CHANNEL_ORIGIN`, **held** — *crosstalk* appears only as one of the four named
measurement conditions), settle any legal basis (`TRANSCRIPTION_CONSENT_THRESHOLD`,
`ZOOM_SECURITY_CONSENT_POLICY`, **held**), name any carrier as correct (`TRANSCRIPT_HANDOFF_FORMAT`,
**held**), or name any Zoom capability (`ZOOM_AI_SERVICES`, **held**). It **reports** — compare-only, in the
direction Stage 1 and Stage 2 recorded it — that the registered
`MULTIMEDIA_EVIDENCE_UNIT_MODEL` carries a per-unit
`evidence_quality` and `confidence` that an aggregate figure would fit without resistance, and that
`AI_MEETING_JUDGMENT_POLICY` answers truth where the evidence
model answers citability and an accuracy figure answers neither — and **repairs nothing**: those identities,
together with `TRANSCRIPT_SEGMENT_MODEL` and
`ZOOM_TRANSCRIPT_ARTIFACT`, are **registered**, and no verdict
of theirs is re-decided, no field renamed, no schema corrected. It defines none of the dated ENTITIES and
**rebuilds none of the tables Stage 1 dropped** — the published accuracy percentages, the checkpoint parameter
counts, the measured resource figures and the hosted-API prices are cited only as dated evidence of a
structural claim, typed as dated wherever they appear. **It computes nothing, benchmarks nothing, grades
nothing, and proposes no replacement metric, threshold or acceptance criterion.**

## Derivation

Generated LAST in the concept-to-skill closure for `TRANSCRIPT_ACCURACY_METRIC_LIMIT`, by reading each prior
stage's finalized file and deriving the next — no stage from memory, none skipped:

- Identity → `_identity/TRANSCRIPT_ACCURACY_METRIC_LIMIT.md`
  (the meaning: an aggregate lexical accuracy figure is a uniformly-weighted count of edits over a whole
  recording, so it states a rate and never a location; it carries no semantics, no context and no guaranteed
  relation to what a consumer notices; the errors it averages are not independent; and the tokens it flattens
  are the tokens a meeting's value sits in — so it is correct, it is not a per-unit guarantee, and no care
  downstream can make it into one)
- Goal → `_goal/transcript_accuracy_metric_limit_goal.md`
  (`definesGoal` — stop an aggregate figure from ever functioning as a statement about a particular line:
  inseparably from the figure / with what it was measured over / with the non-localization stated explicitly /
  with the uniformity recorded as adverse)
- Task → `_task/transcript_accuracy_metric_limit_task.md`
  (`requiresTask` — the G1–G9 gate ladder, G1 uniquely one-way because a figure whose subject was misnamed at
  the moment of quoting is qualified correctly and about the wrong object thereafter, and G9 uniquely
  discharged by withholding the constructive half of the node's own finding)
- Knowledge → `_knowledge/transcript_accuracy_metric_limit_knowledge.md`
  (`requiresKnowledge` — K1–K5, K5 underneath: **the figure is not wrong**, which is what makes the misuse
  undetectable rather than merely common)
- Method → `_method/transcript_accuracy_metric_limit_method.md`
  (`appliedThrough` → `developsSkill` — the T1–T9 ordered tests these 9 steps realize)
- Source → `transcription_evidence_semantics_2026_07_27.md`
  **§6 L103-L122**, the **SOLE** admitted span `SP-transcription_evidence_semantics_2026_07_27-07`: WER as the
  field's default metric computed at the lexical level, uniform cost over every token and every edit
  operation, no semantic similarity and no context, no necessary correlation with downstream task
  performance, variation with noise/accent/audio-quality/crosstalk and the literature's *"unable to fully
  characterize a system"*, and the closing sentence — *"'15 % WER' states that roughly one word in seven is
  wrong. It states nothing about **which** word."* Stage 1
  `## HarvestedCandidates`
  row 6 lists **one** source unit against this candidate — the narrowest-sourced member of this roster
- Declared cross-span reads (**cited, not admitted**) → the same document's **§4 L64-L79** (errors *"not
  necessarily independent"*, error rate *"not necessarily uniform across a recording"* — the consequence for
  the average taken, the mechanism left to `TRANSCRIPT_HALLUCINATION_RISK`, **held**) and **§7 L139-L140**
  (Diarization Error Rate *"can be dominated by long speakers … the same blindness as §6, in a different
  metric"* — the shape taken, the subject left to `SPEAKER_ATTRIBUTION_BASIS`, element 5)
- Chain neighbours: `sequencePrevious` = `TRANSCRIPTION_ENGINE_PROFILE`
  (**sealed this run**, so the pointer targets the real identity file; the ForwardBackbone edge `measures`
  inbound — a grade is a grade OF a recorded recognizer) ·
  `sequenceNext` = `SPEAKER_ATTRIBUTION_BASIS`
  (**its identity file does not exist yet**, so the pointer targets the sealed Stage-3 ordering record — and
  the pointer is a **line position, not an edge**: Stage 3 promoted no edge between these two members)
- Chain obligation (`precedes`, **one**):
  `TRANSCRIPT_EVIDENCE_CLAIM`
  (`measures`) — **its identity file does not exist yet**, so the pointer targets the sealed Stage-3 ordering
  record. This is the first member of the roster whose `sequenceNext` and `precedes` name **different**
  members, which Stage 3's own
  `## InterlockCheck`
  uses **this member** to illustrate
- Provenance chain (resolvable): Stage 3 `## CandidateSetForStage4`
  ← Stage 2 `## C1`
  ← Stage 1 `## C0 Roster`

This terminal skill carries `## Derivation` back to the identity and **no outgoing chain edge**.
