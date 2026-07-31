---
name: VOICE_ACTIVITY_DETECTION_STAGE
description: "Record which pre-recognition gate stands between a capture and the recognizer, where it sits between its two losses, and that both losses remain live — because voice activity detection is tuned conservative on purpose (a false positive can cause hallucinations, gibberish or wasted compute, so it fires only when very confident) and the stated cost of that conservatism is real speech: slow to trigger and quick to cut off, clipping word beginnings, clipping endings, and occasionally dropping entire short phrases. The two failure modes trade against each other and there is no setting at which neither occurs; both losses are silent, because a dropped phrase leaves no gap marker and a fabricated one arrives looking like speech. Use after the audio-processing posture is settled and before any recognizer runs — at pipeline configuration, at runtime selection, and at every capture whose gate is not already recorded. Establishes whether a gate is running at all (the ecosystem default ships one integrated, so `we configured none` is not an answer), writes the tuning as a position preferring one loss rather than as a quality, declares both losses live at that position, and refuses in writing to report the loss as a duration, percentage or count, because a short utterance is not a small one. Does NOT describe what non-speech audio produces or how one wrong window affects later ones, does NOT supply or interpret any confidence number, does NOT name the recognizer or bound what an aggregate accuracy figure means, does NOT settle where the audio may go, the capture topology, the legal basis or the carrier format — and does NOT recommend a setting, certify one as safe, tune the gate for a caller, or claim to recover what it removed."
---

# VOICE_ACTIVITY_DETECTION_STAGE

Record which audio ever reaches the recognizer, before anything reads the text as the meeting. Voice
activity detection is the standard preprocessor and its stated purpose is to strip non-speech before it
reaches the model — and then the finding the whole skill turns on, which is the title of the section it
comes from:

> *"Removing the hallucination risk removes real speech."*

The gate installed to remove a failure is the same gate that removes real speech, by the same act. *"The two
failure modes trade against each other and **there is no setting at which neither occurs.**"* This skill
establishes which gate is running, writes where it sits between the two losses, keeps both losses open, and
refuses to settle the tradeoff.

## When to use it (and when NOT to)

- **Use** after the audio-processing posture is settled and before any recognizer runs: at pipeline
  configuration, at runtime selection, and at every capture whose gate is not already recorded. **While the
  gate is in force, not afterwards** — a transcript is the same artifact under every setting, so afterwards
  there is nothing to inspect.
- **Do not use** to describe what non-speech audio produces, what a fabricated segment looks like, or how one
  confident-but-wrong window affects the windows after it. That is `TRANSCRIPT_HALLUCINATION_RISK`, **held at
  ManualReview**
  this run because its name was found to span an error-propagation fragment of strictly broader scope. Stage
  2 fixed the direction: this node *"is upstream of `TRANSCRIPT_HALLUCINATION_RISK` — it is the stage whose
  permissive tuning admits the non-speech audio that fabrication feeds on, and whose conservative tuning
  silently deletes real speech."* **This skill records the gate and the failure its tuning is aimed at. A
  deferral is not an invitation to absorb.**
- **Do not use** to supply or interpret a per-segment number — `TRANSCRIPT_CONFIDENCE_SIGNAL`, **held at
  ManualReview** on a distinctness question against the registered
  `TRANSCRIPT_SEGMENT_MODEL`. This skill does not say whether
  either loss would show up in any instrument.
- **Do not use** to settle where the audio may go. That is
  `AUDIO_PROCESSING_LOCALITY`, **sealed**, the previous
  element of this chain. The gate operates **inside** whichever posture is in force, and its two-sided cost
  is identical under all three.
- **Do not use** to name the recognizer or its settings —
  `TRANSCRIPTION_ENGINE_PROFILE`,
  the next element, whose identity file does not exist yet. **The gate is not one of that profile's
  settings**; folding it in would delete the claim that no setting avoids both losses.
- **Do not use** to bound what an aggregate accuracy figure can mean or localize —
  `TRANSCRIPT_ACCURACY_METRIC_LIMIT`, element 4. Stage 3 manufactured the direct edge from this node to that
  one and **rejected it on `ChainNecessity`**; the rejection binds this end, so this skill does not reach
  past the recognizer to the metric.
- **Do not use** to describe what the capture topology carried (`CAPTURE_CHANNEL_ORIGIN`, **held**), to
  settle a legal basis (`TRANSCRIPTION_CONSENT_THRESHOLD`, **held**), or to name a carrier format
  (`TRANSCRIPT_HANDOFF_FORMAT`, **held**).
- **Do not use** to choose, to certify or to recommend. **This skill records which gate is in force and what
  it costs at both ends, never which setting is right.**

## Steps (ordered — the scale question first, the stop last)

1. **Scale first: in what unit would this loss be reported, and does that unit carry the consequence?**
   Before the configuration is opened, settle that the only available units — seconds of audio, fraction of
   speech time, count of segments — **do not carry what is at stake**: *"A short utterance is not a small
   one. '아니요' can be the most consequential second of a meeting."* If the work is being asked to tune the
   gate, say here that **the tuning cannot be judged by the size of the loss.** This step is what makes the
   setting a position on a frontier rather than a value on a dial with a best answer.
2. **Establish which gate is in force — including the one nobody chose.** *"`Silero VAD` is the de-facto
   preprocessor in the Whisper ecosystem and is **integrated into faster-whisper**, where silent segments
   longer than two seconds are removed **before the audio reaches the model**."* So *"we did not configure
   one"* is **not an answer**. Three admissible answers — **this named gate**, **no gate, verified**,
   **unknown** — and **`unknown` is written as a value**, never left blank. Expect nothing to prompt the
   question: at **~1.8 MB** and a **30 ms chunk in ~1 ms**, the gate leaves no footprint in latency, memory,
   cost or logs.
3. **Record the tuning as a position between two losses, naming which loss it prefers.** *"Neural VADs
   feeding transcription pipelines are tuned to be **conservative** — a false positive (flagging silence as
   speech) can cause hallucinations, gibberish, or wasted compute, so they fire only when very confident."*
   That direction **prefers losing real speech over admitting non-speech**; write the preference as a
   preference. **Never write the setting as a quality** — *tuned*, *safe*, *sensible defaults* each describe
   one end of a dial as though the other end were not there. The direction is aimed at a real failure whose
   content is **held elsewhere**; the aim is recorded, the failure is not described.
4. **Declare both losses live at that position.** Not *reduced*, not *acceptable*, not *rare* — **live**,
   because *"there is no setting at which neither occurs."* The conservative loss in the corpus's own three
   shapes: **clipping word beginnings, clipping endings, and occasionally dropping entire short phrases** —
   the first two damage a word that still appears, the third removes an utterance that never appears at all.
   *"Aggressive VAD deletes short utterances — '네', '아니요', a name, an objection."* The other direction
   *"admits silence"* and hands the input to the named, held failure. **Both, at the same time, at the
   setting actually running.**
5. **Refuse the sizing, in writing.** State that the loss **cannot be reported as a duration, a percentage, a
   count of segments or a fraction of speech time**, and attach the reason. Write the refusal down: an absent
   number is read as an omission somebody will helpfully fill, and the number supplied is worse than none —
   *a dropped phrase leaves no gap marker*, so any instrument counting drops returns a **zero that means *not
   detectable* while looking exactly like a zero that means *did not happen*.**
6. **Bind the gate record to the capture, in-band, forward of the recognizer.** Write it **where the capture
   is**, so every consumer of the resulting text receives the same statement: **the audio that reached the
   recognizer is already a filtered subset.** Not a runbook, not a deployment note, not a config file read by
   people who already know. **Nothing downstream can recover this:** the artifact contains no position at
   which anything is missing, and *a hallucinated phrase arrives looking like speech.* The moment the gate is
   in force is the only moment the fact exists as information.
7. **State the boundary, by owner.** Record that this is a statement about **which audio was admitted** and
   nothing else, naming each withheld question with the party that holds it: what non-speech audio produces
   and how errors propagate (`TRANSCRIPT_HALLUCINATION_RISK`, ManualReview); any per-segment number
   (`TRANSCRIPT_CONFIDENCE_SIGNAL`, ManualReview); the recognizer at its settings
   (`TRANSCRIPTION_ENGINE_PROFILE`, next element — **the gate is not one of its settings**); what an
   aggregate grade can mean (`TRANSCRIPT_ACCURACY_METRIC_LIMIT`, element 4, direct edge rejected on
   `ChainNecessity`); where the audio may go
   (`AUDIO_PROCESSING_LOCALITY`, sealed); the capture
   topology (`CAPTURE_CHANNEL_ORIGIN`, ManualReview); the legal basis
   (`TRANSCRIPTION_CONSENT_THRESHOLD`, ManualReview); the carrier (`TRANSCRIPT_HANDOFF_FORMAT`,
   ManualReview). This step exists because *the gate is tuned to avoid hallucinations* reads as **the
   hallucinations are handled** to a reader who needs them handled.
8. **Stop: record, and decline to settle the tradeoff.** Do not recommend a setting, do not certify one as
   safe or loss-free, do not tune the gate for a caller, do not claim to recover a dropped phrase or to
   detect the other end's failure, do not declare the record complete. Hand forward the gate, its position,
   both live losses, the written refusal to size them, and the boundary; hand each withheld decision to its
   owner **by name**. This is the only step discharged by an omission, and it is a hard one: the tension has
   just been stated in full, the reader now holds every fact needed to want it resolved, and **some setting
   will be running tomorrow regardless.** **Withholding a conclusion the evidence does not support is
   ordinary discipline; withholding a recommendation on a decision that is going to be made anyway looks
   like abdication and is not** — *there is no setting at which neither occurs* forbids the ranking in both
   directions, and a node that supplies a setting has replaced its content with the opposite of its content.

## Worked instance

*Run against this vault's own deployment as it actually stands on **2026-07-27**, using only what this vault
and this run's sealed records contain. Nothing about the deployment is assumed beyond what is recorded.*

- **Step 1 (scale):** the question this pipeline would naturally ask is *what VAD threshold should we use* —
  a question with a settings page, a duration in seconds and a default. The scale question is asked instead:
  **in what unit would the loss be reported?** Seconds. And the corpus says seconds do not carry the
  consequence. There is no table for that, and it is the question this skill answers first.
- **Step 2 (which gate):** the immediately preceding closure in this run measured that **this vault records
  no engine** (`AUDIO_PROCESSING_LOCALITY`, sealed, posture
  `unsettled`). No engine recorded means **no gate recorded either** — so the value written here is
  **`unrecorded`**. And the finding is stated with its teeth in: **`unrecorded` is not `absent`.** Were the
  runtime to turn out to be `faster-whisper`, a gate would be in force at two seconds without anyone having
  chosen it. **The record says `unrecorded`, which is exactly the substitution step 2 exists to refuse.**
- **Step 3 (position):** no position is recorded, because no gate is. What **is** recorded is the direction
  the field's gates lean and what that direction prefers — conservative, firing only when very confident,
  **preferring the loss of real speech over the admission of non-speech**. Recorded as a preference, not as
  a quality, so that whoever later sets a threshold inherits the vocabulary rather than the word *safe*.
- **Step 4 (both losses live):** recorded live, and recorded **without waiting for a setting** — which is
  possible precisely because *there is no setting at which neither occurs.* The claim is true before the
  configuration is known, which makes it the one part of this record that does not depend on the gap in step
  2. Both are written: clipped beginnings, clipped endings and dropped short phrases at one end; admitted
  non-speech handed to the held failure at the other.
- **Step 5 (refuse the sizing):** recorded as refused. No duration, no percentage, no count appears in this
  record, and the reason is attached: any drop counter here would report zero, and **a zero meaning *not
  detectable* is typographically identical to a zero meaning *did not happen*.**
- **Step 6 (bind in-band):** the gate record is written as a property of the capture rather than of the
  deployment, because there will be nothing later to read it off. **This step is where the instance turns:**
  had a conservative gate already dropped an objection from an earlier capture in this vault, **this record
  would be identical**, and no inspection of any transcript in it would show the difference.
- **Step 7 (boundary, by owner):** recorded — what non-speech audio produces is
  `TRANSCRIPT_HALLUCINATION_RISK`'s, **held at ManualReview this run**, so **no part of it may be inferred
  from this record**; the per-segment instruments are `TRANSCRIPT_CONFIDENCE_SIGNAL`'s, **held**; the
  recognizer is the next element's, unwritten; the aggregate grade is element 4's, reached only through the
  recognizer. Also recorded, and carefully: **this system's capture is a single mixed system-output loopback
  stream with no separate microphone channel.** That is a **deployment fact about this one system** — not a
  claim about what the corpus says and not a general property of captures — and what such a topology costs is
  `CAPTURE_CHANNEL_ORIGIN`'s, **held at ManualReview**, and is not derived here. Speaker diarization is
  **deferred by the operator, not excluded**; the deferral changes nothing in this record and weakens no part
  of it.
- **Step 8 (stop):** the record does **not** name a threshold, does **not** recommend the conservative end
  (or the other), does **not** certify any configuration as safe, does **not** claim to recover anything the
  gate removed, and does **not** say the transcript is complete. Each withheld decision is named with its
  owner.

**Outcome:** this system's pre-recognition gate is **`unrecorded` as of 2026-07-27, and `unrecorded` is not
`absent`** — the default case in this ecosystem is a gate at two seconds that nobody selected; **both losses
are recorded live independently of any setting**, which is the one claim this record can make at full
strength today; and **the sizing is refused in writing** rather than left as a gap for a number. **And it
matches what this run already found:** Stage 1 admitted this candidate because *"nothing in the registry
occupies pre-recognition audio conditioning"*, Stage 2 kept it whole because *"cutting the two failure modes
apart deletes the claim that no setting avoids both"*, and Stage 3 placed it second because *"the gate
decides which audio ever reaches the recognizer; its outcome is literally the recognizer's input… its two
losses are silent, so the order must fix the gate before anything downstream claims completeness."* The gap
is measured, not theoretical — and this file is the first thing in the vault that can hold the answer.

## Boundary

This skill records **which audio is admitted to recognition and what that admission costs at both ends**, and
**stops at the record**. It does **not** describe what non-speech audio produces, what a fabricated segment
looks like, or how one confident-but-wrong window affects later windows — that is
`TRANSCRIPT_HALLUCINATION_RISK`, **held at ManualReview** this run, whose span is a **different span** (§2
and §4 of the companion semantics document) and which Stage 2 fixed as **downstream of** this node; this
skill records that the tuning is aimed at that failure and **cites the failure without absorbing it**. It
does **not** supply, interpret or evaluate any per-segment number (`TRANSCRIPT_CONFIDENCE_SIGNAL`, **held**,
against the registered `TRANSCRIPT_SEGMENT_MODEL`). It does
**not** settle where the audio may go or what obligations that carries —
`AUDIO_PROCESSING_LOCALITY`, **sealed**, the posture this
gate runs inside. It does **not** name the recognizer at its settings —
`TRANSCRIPTION_ENGINE_PROFILE`,
the next element, not yet authored — and **the gate is not one of that profile's settings.** It does **not**
bound what an aggregate accuracy figure can mean (`TRANSCRIPT_ACCURACY_METRIC_LIMIT`, reached only through
the recognizer, because Stage 3 rejected the direct edge on `ChainNecessity` and that rejection binds this
end). It does **not** describe the capture topology or what a single mixed stream destroys
(`CAPTURE_CHANNEL_ORIGIN`, **held**), does **not** settle any legal basis
(`TRANSCRIPTION_CONSENT_THRESHOLD`, **held**), and names **no** carrier or format
(`TRANSCRIPT_HANDOFF_FORMAT`, **held**). It **reports** — compare-only, in the direction Stage 1 and Stage 2
recorded it — that no registered identity occupies pre-recognition audio conditioning and that a
conservative-end loss is not representable as a coverage gap, and **repairs nothing**:
`ZOOM_TRANSCRIPT_ARTIFACT`,
`TRANSCRIPT_SEGMENT_MODEL`,
`ZOOM_MEETING_CONTENT_COLLECTION` and
`MEETING_MODALITY_COVERAGE_MAP` are **registered**, and
no verdict of theirs is re-decided, no field renamed, no schema corrected. It defines none of the dated
ENTITIES: `Silero VAD`, its ~1.8 MB size and ~1 ms per 30 ms chunk, the two-second threshold, the
`faster-whisper` integration, the word "neural", the labels conservative/aggressive/permissive, or the
specific Korean tokens. **It tunes nothing, certifies nothing, recovers nothing, detects nothing and
recommends no setting.**

## Derivation

Generated LAST in the concept-to-skill closure for `VOICE_ACTIVITY_DETECTION_STAGE`, by reading each prior
stage's finalized file and deriving the next — no stage from memory, none skipped:

- Identity → `_identity/VOICE_ACTIVITY_DETECTION_STAGE.md`
  (the meaning: the gate that removes the fabrication risk removes real speech by the same act, so every
  setting is a choice of which loss to take rather than how much — and because both losses are silent and
  consequence does not scale with duration, the choice can never be settled by evidence)
- Goal → `_goal/voice_activity_detection_stage_goal.md`
  (`definesGoal` — make the gate an explicit, recorded property of the capture: explicit because the default
  is invisible / a position not a quality / both losses live / carried with the capture)
- Task → `_task/voice_activity_detection_stage_task.md`
  (`requiresTask` — the G1–G7 gate ladder, G1 uniquely one-way and G7 uniquely discharged by withholding a
  recommendation on a decision that will be made anyway)
- Knowledge → `_knowledge/voice_activity_detection_stage_knowledge.md`
  (`requiresKnowledge` — K1–K5, K5 underneath: a short utterance is not a small one, which is what makes the
  tradeoff undecidable rather than merely lossy)
- Method → `_method/voice_activity_detection_stage_method.md`
  (`appliedThrough` → `developsSkill` — the T1–T8 ordered tests these 8 steps realize)
- Source → `transcription_evidence_semantics_2026_07_27.md`
  (evidence-semantics material, **L80-L102** the admitted span `SP-transcription_evidence_semantics_2026_07_27-06`:
  §5 *Removing the hallucination risk removes real speech* — the conservative tuning and its reason, the
  three shapes of the cost, *"there is no setting at which neither occurs"*, both losses silent, and
  *"a short utterance is not a small one"*)
- Source (secondary, **co-harvested at Stage 1**, `## HarvestedCandidates` row 5) →
  `transcription_engine_reference_2026_07_27.md`
  **§5 L129-L142**, `SP-transcription_engine_reference_2026_07_27-10`: `Silero VAD` integrated into
  `faster-whisper`, silent segments longer than two seconds removed before the audio reaches the model,
  ~1.8 MB, a 30 ms chunk in ~1 ms, and the stated design purpose
- Chain neighbours: `sequencePrevious` = `AUDIO_PROCESSING_LOCALITY`
  (**sealed this run**, so the pointer targets the real identity file; the ForwardBackbone edge `governs`
  inbound — the gate operates inside the settled posture) ·
  `sequenceNext` = `TRANSCRIPTION_ENGINE_PROFILE`
  (the ForwardBackbone edge `produces` outbound; **its identity file does not exist yet**, so the pointer
  targets the sealed Stage-3 ordering record — a real, heading-exact anchor rather than a dangling file link)
- Provenance chain (resolvable): Stage 3 `## CandidateSetForStage4`
  ← Stage 2 `## C1`
  ← Stage 1 `## C0 Roster`

This terminal skill carries `## Derivation` back to the identity and **no outgoing chain edge**.
