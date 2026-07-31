---
name: SPEAKER_ATTRIBUTION_BASIS
description: "Settle what a speaker label is grounded in — carry, inseparably from every label, WHICH of two claims it supports and, where a name is bound, the NAMED outside source that bound it — because speaker diarization segments audio into speaker turns and assigns generic labels (speaker_1, speaker_2, SPEAKER_A), answers who spoke when WITHOUT knowing any speaker's identity, and operates language-agnostically on acoustic characteristics rather than linguistic content. Binding a label to a person is a separate act performed with information from outside the audio, and nothing in the diarization output supplies it. Two claims are available and must not be conflated: these turns came from acoustically distinct sources (supported) and this turn was spoken by [named person] (NOT supported). Documented limitations bound three different things: overlapping speech may be detected as one speaker, so the label set is a floor and not a count; reconciliation with ASR timestamps is a named OPEN problem whose disagreements fall exactly where the meeting is most conversational; and Diarization Error Rate can be dominated by long speakers — a bound inherited from TRANSCRIPT_ACCURACY_METRIC_LIMIT, not re-argued here, and no value of it bears on the identity claim at all. Use wherever a speaker label is attached to transcript text, and again wherever such a label is about to be read as an identity. Refuses two substitutions: improving or grading the acoustic partition (a metric of the right thing and evidence about the wrong one) and attaching a confidence to the attribution (a degree where a KIND is required). Does NOT describe the capture topology that is one external source of a binding, does NOT settle the legal basis for running the operation, does NOT state what a line may finally be claimed to show, does NOT name the recognizer or compare recognition modes, does NOT describe the pre-recognition gate or where the audio may go, supplies no confidence number, names no carrier format, proposes no schema change — and performs NO binding: it names no person, issues no roster, and asserts no identity."
---

# SPEAKER_ATTRIBUTION_BASIS

Settle what a speaker label is grounded in. The source section is titled by its own finding — *"Diarization
answers 'who spoke when' with anonymous labels"* — and it fixes the operation in its first sentences:

> *"Speaker diarization segments audio into speaker turns and assigns **generic labels** — `speaker_1`,
> `speaker_2`, `SPEAKER_A`. It answers *who spoke when* **without knowing any speaker's identity**. It
> operates **language-agnostically, on acoustic characteristics rather than linguistic content**."*

> *"**Binding a label to a person is a separate act performed with information from outside the audio.
> Nothing in the diarization output supplies it.**"*

> *"Two distinct claims are therefore available and **must not be conflated**: (1) these turns came from
> acoustically distinct sources — **supported**; (2) this turn was spoken by [named person] — **not**
> supported."*

**The missing information is not in the audio at all.** No improvement to any acoustic system supplies a
name, and every correct name that ever appears came from outside — which turns the question from *can the
system tell?* into **who told it, and is that recorded?** This skill writes the basis into the label's own
record rather than attaching it as a caution. It states a distinction and then stops: what may be asserted
about a line once the distinction is stated is the whole subject of the one member this node precedes.

## When to use it (and when NOT to)

- **Use** wherever a speaker label is attached to transcript text, and **again wherever such a label is about
  to be read as an identity** — in a report, a judgment set, an evidence index, or an audit trail. The
  registered `TRANSCRIPT_SEGMENT_MODEL` carries
  `speaker: { speaker_id, display_name, role }` attached to an utterance — in its own sealed words, *"**who
  said THIS segment.** A diarization attribution."* **A slot that expects a display name and a name that is a
  display name do not collide**, and nothing in that schema records which of the two claims a value asserts.
- **Do not use** to describe the capture topology that is one external source a binding can come from. That
  is `CAPTURE_CHANNEL_ORIGIN`, **held at
  ManualReview**
  this run and **this skill's ONLY stated feeder** — the sealed Stage-2
  `## RelationshipMap`
  records it as *"answer[ing this node] from outside the audio … **related across the acoustic/topological
  seam; neither contains the other**"*, and Stage 3 excluded it from the ordered members because *"far
  endpoint is never an ordered member."* **A capture arrangement is named here as one CATEGORY of external
  source, alongside a roster and a person, and is developed nowhere.**
- **Do not use** to settle what running the operation costs legally. That is
  `TRANSCRIPTION_CONSENT_THRESHOLD`, **held**, which the same sealed section records as *"the legal
  consequence of two technical facts"*, this being one of them. **This skill states the technical fact and
  settles no legal basis, no consent requirement and no data-protection obligation.**
- **Do not use** to state what a line of transcript may finally be said to show. That is
  `TRANSCRIPT_EVIDENCE_CLAIM`,
  element 7, **this skill's only outbound obligation**, whose identity file does not exist yet. Stage 3 named
  the contribution exactly: this distinction *"**IS the distance the claim states from 'X said Y'**"* — and
  **hard-rejected the inverse**, because *"the distinction does not quantify over the claim."* **This skill
  supplies the distinction. It does not state the claim.**
- **Do not use** to re-derive what an aggregate grade can be read to mean. That is
  `TRANSCRIPT_ACCURACY_METRIC_LIMIT`, **sealed**,
  element 4 — and this skill's `sequencePrevious` **by line position only**, since Stage 3 promoted no edge
  between them and this node's `follows` is `none`. The corpus's remark that Diarization Error Rate *"can be
  dominated by long speakers … **the same blindness as §6, in a different metric**"* is **cited here and
  re-argued nowhere.** 4-DIAG swept the pair: *"Same genus, different content … neither derives the other,
  and bucket co-membership licenses nothing."*
- **Do not use** to name the recognizer that produced the words, or to treat this as an engine capability.
  That is `TRANSCRIPTION_ENGINE_PROFILE`, **sealed**,
  element 3 — and 4-DIAG's **P4** settled the tempting case: *"diarization ships alongside recognition, so
  absorption is tempting … **SAB is not an engine capability.**"*
- **Do not use** to compare batch and streaming or to choose which emission is the record
  (`TRANSCRIPTION_TIMING_MODE`,
  element 6, not yet authored, this skill's `sequenceNext` **by line position only** — 4-DIAG's P20: *"What
  grounds a label and which emission is the record are unrelated"*), to describe the pre-recognition gate
  (`VOICE_ACTIVITY_DETECTION_STAGE`, **sealed**, element
  2 — *"SAB applies unchanged to audio that passed any gate"*), to settle where the audio may go or what a
  provider charges (`AUDIO_PROCESSING_LOCALITY`, **sealed**,
  element 1 — 4-DIAG's P9 found no grounded predicate), to describe what non-speech audio produces
  (`TRANSCRIPT_HALLUCINATION_RISK`, **held**), to supply or interpret any per-segment number
  (`TRANSCRIPT_CONFIDENCE_SIGNAL`, **held**), to name a carrier as correct (`TRANSCRIPT_HANDOFF_FORMAT`,
  **held**), or to settle a policy boundary or a Zoom capability (`ZOOM_SECURITY_CONSENT_POLICY`,
  `ZOOM_AI_SERVICES`, **held**).
- **Do not use** to run, select, configure or grade diarization. This skill picks no provider, sets no DER
  target, defines no overlap policy, and **does not say whether or when the operation should be run.**
- **And do not use it to perform a binding.** It names no person, issues no roster, and asserts no identity.
  **The one operation whose structure this skill states is the one operation this skill may not carry out.**

## Steps (ordered — the not-in-the-audio question first, the stop last)

1. **Not in the audio: is the missing thing under-measured, or absent from the input?** Before any label is
   recorded and before any qualification is drafted, settle that the operation answers *who spoke when*
   *"without knowing any speaker's identity"* and that *"nothing in the diarization output supplies"* the
   binding — so **the gap is not a measurement shortfall; it is an absence in the material the operation
   reads.** Settle the consequence both ways: **no improvement to any acoustic system supplies a name**, and
   **every correct name that ever appears came from outside.** If the work is being asked to improve or grade
   the attribution, **say here that accuracy is not the axis on which a name arrives.** This step is what
   makes the record a provenance fact rather than a quality caution.
2. **Fix what the operation answers, before writing any label.** State the question answered (*who spoke
   when*), the vocabulary (**generic labels** — `speaker_1`, `speaker_2`, `SPEAKER_A`), and the material
   (*"acoustic characteristics rather than linguistic content"*, hence **language-agnostic**). **Never
   introduce the output as "the speaker identification":** that names it as answering a question it does not
   answer, and every later qualification then correctly qualifies the wrong operation, with no later step
   re-opening it.
3. **Record the label as anonymous BY CONSTRUCTION.** The anonymity follows from **what read the audio**, not
   from how the value is spelled. A label renamed to something person-shaped, or reused across meetings, is
   still an acoustic label. **Never record the anonymity as a default that better configuration would fill
   in** — that is the reading under which somebody later "enables names," and there is nothing to enable.
4. **Attach ONE of the two claims to every label.** *"(1) these turns came from acoustically distinct
   sources — **supported**; (2) this turn was spoken by [named person] — **not** supported."* Record, per
   label, **acoustic-only** or **externally bound**. **This is a KIND and never a degree.** A confidence in
   that slot commits the record to the view that the two claims differ in strength; they differ in what they
   are about, and **no amount of certainty about claim 1 is any evidence for claim 2.**
5. **Where a name is bound, name the OUTSIDE source — in the label's own record.** Because the binding is
   *"a separate **act** performed with information from outside the audio"*, it has a moment, and the source
   is capturable **then and only then**; an hour later the value is in the field and the agent is gone. Write
   it into the record that carries the label, never as a note beside it: **the label travels and the note
   does not.** Use the corpus's own honest form: *"These turns were acoustically distinguished from the
   others; the binding of this label to a person came from outside the audio, **from [source]**."* Name
   sources as categories — a roster, a calendar, a person who recognized a voice, **a capture arrangement** —
   and develop none of them.
6. **Record the label set as a FLOOR.** *"**Overlapping speech**: when two people speak simultaneously the
   system may detect only one."* So the number of labels is a lower bound on the number of distinct sources,
   not a count — **and the shortfall is silent**, because a speaker the system did not detect leaves no
   marker where they would have been. **A record that treats the label set as the participant set has read a
   floor as a total.** Record the limitation; **do not attempt to resolve the overlap.**
7. **Record the ASR-reconciliation seam as the OPEN problem the corpus calls it.** *"**Reconciliation with
   ASR timestamps is a named open problem** — ASR models struggle with overlapped speech and short
   backchannels, **precisely where diarization is strongest**, so the two outputs disagree **exactly where
   the meeting is most conversational**."* Record three things and no more: that a label-plus-line pairing is
   a **composition of two systems**; that it is **open**, so a plan depending on closing it has an unbounded
   precondition; and that the disagreement is **located** — where people interrupt, agree and object, which
   is **where a meeting's decisions are actually negotiated**. **Do not close it, and do not offer a
   heuristic that reads as closing it.**
8. **Inherit the aggregate-grade bound; add only the fact that is this node's.** *"**Diarization Error Rate
   can be dominated by long speakers**, obscuring errors on brief but important ones — the same blindness as
   §6, in a different metric."* **Cite
   `TRANSCRIPT_ACCURACY_METRIC_LIMIT`**, sealed, as the
   owner of what an aggregate grade can be read to mean, and **re-derive none of it.** Then record what this
   step adds: **no value of that metric bears on claim 2 at all.** A metric of the acoustic partition is a
   metric of the right thing and **evidence about the wrong one** — a perfect grade certifies claim 1 and is
   silent on claim 2. **That is why grading is not the repair.**
9. **State the boundary by owner, then stop: state the distinction and name nobody.** Name each withheld
   question with the party that holds it — the capture topology (`CAPTURE_CHANNEL_ORIGIN`, **held**, this
   skill's only stated feeder); the legal consequence (`TRANSCRIPTION_CONSENT_THRESHOLD`, **held**); what a
   line may finally show (`TRANSCRIPT_EVIDENCE_CLAIM`, element 7, this skill's only outbound obligation);
   what an aggregate grade can mean
   (`TRANSCRIPT_ACCURACY_METRIC_LIMIT`, sealed,
   element 4); the recognizer
   (`TRANSCRIPTION_ENGINE_PROFILE`, sealed, element 3);
   which emission is the record (`TRANSCRIPTION_TIMING_MODE`, element 6); which audio reached any model
   (`VOICE_ACTIVITY_DETECTION_STAGE`, sealed, element
   2); where the audio may go (`AUDIO_PROCESSING_LOCALITY`,
   sealed, element 1); the fabrication behaviour (`TRANSCRIPT_HALLUCINATION_RISK`, held); any confidence
   number (`TRANSCRIPT_CONFIDENCE_SIGNAL`, held); the carrier (`TRANSCRIPT_HANDOFF_FORMAT`, held); the policy
   boundary and Zoom's capability surface (`ZOOM_SECURITY_CONSENT_POLICY`, `ZOOM_AI_SERVICES`, held). Then
   **stop**: do not state what any line may be claimed to show, do not select a provider or configure a
   model, do not set a DER target or an overlap policy, do not propose a schema change to any registered
   identity, and do not convert the basis into a confidence by any route. **This is the only step discharged
   by an omission, and it is the hardest one in this chain so far: the act this skill describes — binding a
   label to a person with information from outside the audio — is an act it may not perform.** In a small
   meeting everybody present knows who is who; the file will read as incomplete until it says so; **and
   saying so IS the binding.**

## Worked instance

*Run against this vault's own deployment as it actually stands on **2026-07-27**, using only what this vault
and this run's sealed records contain. Nothing about the deployment is assumed beyond what is recorded.*

- **Step 1 (not in the audio):** the question this pipeline would naturally ask is *how good will our speaker
  attribution be* — a question with a metric, a benchmark and a provider comparison behind it. The
  not-in-the-audio question is asked instead: **is the missing thing under-measured, or absent?** Absent.
  Every provider in the corpus's own table — AssemblyAI (**included**), Deepgram Nova-3 (**add-on**), Google
  Chirp / Chirp 3 (**included**), Azure / AWS (**varies**), dated **July 2026** and quoted as dated — would
  return the same kind of object: generic labels, no identities. **The purchasable difference is throughput
  and price, not identity**, and which provider and what it costs is
  `AUDIO_PROCESSING_LOCALITY`'s, **sealed**, and is not
  decided here.
- **Step 2–3 (fix the operation, anonymity by construction):** recorded structurally. The corpus's own
  engine reference records, *"as a fact rather than an inference"*, that a transcription model and a separate
  diarization model are **two resident models** competing for one consumer GPU's VRAM, *"commonly load[ed]
  and release[d] in phases."* **That is the deployment shape of the same separation this skill states
  evidentially — a second model, separately loaded** — and it is quoted for that reason only. The VRAM
  figures, the GPU and the phasing tactic are
  `TRANSCRIPTION_ENGINE_PROFILE`'s, **sealed**, which
  already records the fact from its own side and is not restated here.
- **Step 4 (attach one of the two claims):** and here the instance turns. **The vault holds a slot for a
  bound name and no slot for its basis.** The registered
  `TRANSCRIPT_SEGMENT_MODEL` carries
  `speaker: { speaker_id, display_name, role }` on an utterance — *"who said THIS segment. A diarization
  attribution"* — and **no companion field records which of the two claims a value asserts.** `display_name`
  accepts `SPEAKER_A` and accepts a person's name with equal success. **This is reported and repaired
  nowhere**: no field is renamed, no basis field is proposed, and that identity's verdict is untouched. It is
  the measured hazard, and it is measured against a registered file that **declined this ground from its own
  side** — *"Not diarization the process, nor its quality… This identity carries the result of attribution,
  not the grading of the machinery that produced it"* — which is exactly what Stage 1 admitted this candidate
  on.
- **Step 5 (name the outside source):** recorded as the shape any future label must take — value, basis, and
  where a name is bound, the named source — so that whoever writes the first label inherits the basis rather
  than a string. **The categories are named and none is developed.** In particular: a capture arrangement can
  supply a binding, and **what a capture topology carries is `CAPTURE_CHANNEL_ORIGIN`'s, held at ManualReview
  and this skill's only stated feeder** — cited by name, described nowhere, and **not absorbed** on the
  ground that it is currently unassigned.
- **Step 6–7 (floor, and the open seam):** recorded as stated. The seam's location matters for this vault
  specifically and is recorded as an observation rather than a plan: the disagreement is worst *"exactly
  where the meeting is most conversational"*, and this vault's downstream consumers — the registered report
  schema, the judgment set, the evidence index — are built to carry **decisions**, which is what gets
  negotiated in exactly those stretches. **The seam is recorded as OPEN. No heuristic is offered.**
- **Step 8 (inherit the grade bound):** the DER remark is cited and **not re-argued**; element 4, sealed,
  owns what an aggregate grade can be read to mean and stated the same recurrence from its own side as
  **shape**. What this step records is this node's own: **a perfect DER would certify that the turns came
  from acoustically distinct sources and would say nothing at all about who they were.**
- **Step 9 (boundary, then stop):** recorded — the capture topology and the legal consequence are held
  candidates'; the claim is element 7's; the aggregate bound is element 4's, sealed; the recognizer, the
  gate and the posture are the three other sealed predecessors'; the emission choice is element 6's; and the
  fabrication behaviour, the confidence instruments, the carrier and Zoom's capability surface all belong to
  candidates **held at ManualReview this run.** Also recorded: **the operator has DEFERRED building speaker
  diarization — deferred, not excluded.** Stage 1, Stage 2, Stage 3 and all six 4-DIAG artifacts each recorded
  the deferral being given **no weight**, and Stage 3 said so of this member by name: *"it did not demote,
  tail-sort, or exclude this candidate, and it appears in no conjunct of any edge test."* **It is a reason
  for nothing above.** Not one step is softened, narrowed or marked provisional on its account. And **no
  person is named anywhere in this instance**, which is step 9 discharged rather than described.

**Outcome:** **the basis is `unrecordable-as-schematized`** — there is a slot for a bound name and no slot for
what grounds it — the fifth consecutive measured absence in this run's chain (posture `unsettled`, gate
`unrecorded`, profile `unrecorded`, grade `ungradeable-as-recorded`, basis `unrecordable-as-schematized`) and
**the first that is PROSPECTIVE rather than retrospective.** The four before it are about things that
happened and were not recorded, or that could not have been. This one is about a thing that has not happened
yet and, as the vault's registered schema stands, **could not be recorded when it does** — the field that
would hold a name exists and the field that would hold its basis does not. **That makes it the only absence
in the chain with a deadline**: the first speaker label ever written into this vault will either carry its
basis or will not, and there is no later point at which the question can be asked of it, because
`SPEAKER_A` and a person's name are the same shape of thing in the same slot. **And it matches what this run
already found:** Stage 1 admitted this candidate because the registered segment model *"explicitly declined
this ground"*; Stage 2 kept it whole because *"the candidate IS the distinction"* and cutting it apart
deletes it; Stage 3 placed it fifth as a ForwardBackbone **source** whose only stated feeder is held, and
hard-rejected the inverse edge because *"the distinction does not quantify over the claim."* The gap is
measured, not theoretical — and it is the first one in this chain that is still ahead of the vault rather
than behind it.

## Boundary

This skill states **what grounds a speaker label**, and **stops at the distinction**. It does **not** describe
the capture topology that is one external source of a binding — that is `CAPTURE_CHANNEL_ORIGIN`, **held at
ManualReview**
and **this skill's only stated feeder**, excluded from the ordered members by Stage 3's MembershipInvariant.
**No microphone channel, no system-output or loopback channel, no one-known-person-versus-remote-participants
distinction, no single-mixed-stream destruction claim and no statement about who decides whether channel
origin survives appears here**; a capture arrangement is named as one category of source and developed
nowhere. It does **not** settle the legal consequence of performing the operation
(`TRANSCRIPTION_CONSENT_THRESHOLD`, **held** — *"the legal consequence of two technical facts"*): **no GDPR
article, no special-category threshold, no opt-in requirement, no DPA and no DPIA appears here.** It does
**not** state what a line may finally be said to show —
`TRANSCRIPT_EVIDENCE_CLAIM`,
element 7, not yet authored, **this skill's only outbound obligation** — so no per-line assertion, no
hypothesis formulation, no interval-and-channel composition and no statement of the distance from *"X said
Y"* appears anywhere. It does **not** re-derive what an aggregate grade can be read to mean
(`TRANSCRIPT_ACCURACY_METRIC_LIMIT`, **sealed**,
element 4, this skill's `sequencePrevious` **by line position only** — the DER remark is cited, and no
uniform-cost, rate-versus-location or measurement-scope argument appears here); does **not** name or
re-derive the recognizer
(`TRANSCRIPTION_ENGINE_PROFILE`, **sealed**, element 3 —
*"SAB is not an engine capability"*, and the two-resident-models fact is that file's); does **not** compare
recognition modes or choose which emission is the record
(`TRANSCRIPTION_TIMING_MODE`,
element 6, not yet authored, this skill's `sequenceNext` **by line position only**); does **not** describe the
pre-recognition gate or its two-sided cost
(`VOICE_ACTIVITY_DETECTION_STAGE`, **sealed**, element
2); and does **not** settle where the audio may go or what a provider charges
(`AUDIO_PROCESSING_LOCALITY`, **sealed**, element 1). It does
**not** describe what non-speech audio produces (`TRANSCRIPT_HALLUCINATION_RISK`, **held**), supply or
interpret any per-segment or per-label number (`TRANSCRIPT_CONFIDENCE_SIGNAL`, **held**, against the
registered `TRANSCRIPT_SEGMENT_MODEL`), name any carrier or
format capability (`TRANSCRIPT_HANDOFF_FORMAT`, **held**), or settle any policy boundary or Zoom capability
(`ZOOM_SECURITY_CONSENT_POLICY`, `ZOOM_AI_SERVICES`, **held**). It **reports** — compare-only, in the
direction Stage 1 and Stage 2 recorded it — that the registered
`TRANSCRIPT_SEGMENT_MODEL` carries a `display_name` on an
utterance with no companion field for what grounds it, and that
`MULTIMEDIA_EVIDENCE_UNIT_MODEL` answers citability
where `AI_MEETING_JUDGMENT_POLICY` answers truth and a
label's basis answers neither — and **repairs nothing**: those identities, together with
`ZOOM_TRANSCRIPT_ARTIFACT`,
`ZOOM_MEETING_CONTENT_COLLECTION` and
`MEETING_MODALITY_COVERAGE_MAP`, are **registered**, and
no verdict of theirs is re-decided, no field renamed, no basis field proposed, no schema corrected. It defines
none of the dated ENTITIES and **rebuilds none of the tables Stage 1 dropped** — the hosted-API prices and
their diarization columns, the checkpoint parameter counts, the measured resource figures and the published
accuracy percentages are cited only as dated evidence of a structural claim, typed as dated wherever they
appear. **It runs, selects, configures and grades nothing**, sets no DER target and no overlap policy, and
**does not say whether or when diarization should be run.** And it **performs no binding: it names no person,
issues no roster, and asserts no identity.**

## Derivation

Generated LAST in the concept-to-skill closure for `SPEAKER_ATTRIBUTION_BASIS`, by reading each prior stage's
finalized file and deriving the next — no stage from memory, none skipped:

- Identity → `_identity/SPEAKER_ATTRIBUTION_BASIS.md`
  (the meaning: an acoustic partition answers *who spoke when* with labels that are anonymous by
  construction, because the operation reads acoustic characteristics rather than linguistic content and knows
  no speaker's identity; binding one of them to a person is a separate act performed with information from
  outside the audio, which nothing in the output supplies; so an acoustic claim and an identity claim are two
  claims, the second requires a named external source, and the basis of a label is part of the label)
- Goal → `_goal/speaker_attribution_basis_goal.md`
  (`definesGoal` — keep the two claims apart so no record asserts the identity claim on acoustic evidence:
  inseparably from the label / as a KIND, not a degree / with the source of any binding named / with the
  label set treated as a floor)
- Task → `_task/speaker_attribution_basis_task.md`
  (`requiresTask` — the G1–G9 gate ladder, G1 uniquely one-way because an output introduced as *"the speaker
  identification"* is qualified correctly and about the wrong operation thereafter, and G9 uniquely
  discharged by withholding the act the node exists to describe)
- Knowledge → `_knowledge/speaker_attribution_basis_knowledge.md`
  (`requiresKnowledge` — K1–K5, K5 underneath: **the missing information is not in the audio at all**, which
  makes the gap irreparable by improvement rather than merely large)
- Method → `_method/speaker_attribution_basis_method.md`
  (`appliedThrough` → `developsSkill` — the T1–T9 ordered tests these 9 steps realize)
- Source → `transcription_evidence_semantics_2026_07_27.md`
  **§7 L123-L148**, the **SOLE** admitted span `SP-transcription_evidence_semantics_2026_07_27-08`:
  diarization segmenting audio into speaker turns with generic labels, answering *who spoke when* without
  knowing any speaker's identity, operating language-agnostically on acoustic characteristics rather than
  linguistic content; *"binding a label to a person is a separate act performed with information from outside
  the audio. Nothing in the diarization output supplies it"*; the three documented limitations (overlapping
  speech, the named open ASR-reconciliation problem, DER's long-speaker dominance); and the two claims that
  *"must not be conflated."* Stage 1
  `## HarvestedCandidates`
  row 7 lists **one** source unit against this candidate
- Declared cross-span reads (**cited, not admitted**) → the same document's **§10 L203-L207** (the honest
  written form of a speaker label — *"these turns were acoustically distinguished from the others; the
  binding of this label to a person came from outside the audio, from [source]"* — the label half taken, the
  per-line claim left to `TRANSCRIPT_EVIDENCE_CLAIM`, element 7) and
  `transcription_engine_reference_2026_07_27.md`
  **§1 L39-L42** and **§2 L75-L91** (the two-resident-models fact and the dated per-provider diarization
  arrangements — the separation's deployment shape and a dated entity, the profile left to
  `TRANSCRIPTION_ENGINE_PROFILE` and the posture and price
  to `AUDIO_PROCESSING_LOCALITY`, both **sealed**)
- Chain neighbours — **both are LINE POSITIONS, neither is an edge**, because this member is a ForwardBackbone
  **source** with `follows -> none`: `sequencePrevious` =
  `TRANSCRIPT_ACCURACY_METRIC_LIMIT` (**sealed this
  run**, so the pointer targets the real identity file) ·
  `sequenceNext` = `TRANSCRIPTION_TIMING_MODE`
  (**its identity file does not exist yet**, so the pointer targets the sealed Stage-3 ordering record)
- Chain obligation (`precedes`, **one**):
  `TRANSCRIPT_EVIDENCE_CLAIM`
  (`defines`) — **its identity file does not exist yet**, so the pointer targets the sealed Stage-3 ordering
  record. This is the first member of the roster whose `sequencePrevious`, `sequenceNext` and `precedes` name
  **three different** members and whose `follows` is `none`, which Stage 3's own
  `## InterlockCheck`
  licenses: *"neighbours are line positions, `precedes`/`follows` are backbone edges"*
- Held feeder (**cited by name, never absorbed**): `CAPTURE_CHANNEL_ORIGIN`, this node's only stated feeder
  in the sealed Stage-2
  `## RelationshipMap`,
  a `## ManualReviewSet`
  record excluded from the ordered members — which is **why** this node is a backbone source
- Provenance chain (resolvable): Stage 3 `## CandidateSetForStage4`
  ← Stage 2 `## C1`
  ← Stage 1 `## C0 Roster`

This terminal skill carries `## Derivation` back to the identity and **no outgoing chain edge**.
