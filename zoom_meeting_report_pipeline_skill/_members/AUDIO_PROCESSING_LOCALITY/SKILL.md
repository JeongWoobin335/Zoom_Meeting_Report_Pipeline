---
name: AUDIO_PROCESSING_LOCALITY
description: "Settle whether meeting audio leaves the machine that recorded it, and write the answer where the capture carries it — because the engine choice fixes a destination, and the three destinations are three different postures, not three prices: a local runtime keeps audio and transcript on the machine, a hosted API transmits the audio to a third party and creates a data processing relationship whose agreement must be signed BEFORE any file is transferred, and the Zoom cloud transcript adds no new processor because the recording was already Zoom's by construction but requires a setting enabled before the meeting. Use before any stage acts on captured meeting audio — at engine selection, at pipeline configuration, and at every capture whose posture is not already recorded. Asks the destination question before the comparison question, names the posture in force or writes `unsettled` rather than defaulting to local, attaches each posture's obligations in the tense that binds them, records the Zoom path's plan entitlement and API scope as two independent gates, and binds the posture to the capture because no transcript carries a trace of where its audio was. Does NOT settle what legal basis the created relationship requires, does NOT fix the retention or access class of the audio, does NOT describe the capture topology, the pre-recognition gate or the recognizer, and does NOT sign, consent, transfer, block or recommend — it settles which posture is in force and hands every action to the party that owns it, by name."
---

# AUDIO_PROCESSING_LOCALITY

Settle where the audio may go, before anything acts on it. The engine choice determines whether meeting
audio leaves the machine that recorded it, and there are three destinations — and then the sentence the
whole skill turns on:

> *"These are three different postures, not three prices."*

That is a category correction, and the corpus places it exactly where the substitution happens: the section
before it is a price and latency table whose own last line does not compare anything but points away from
itself — *"A hosted API means the audio leaves the machine that recorded it. See §4."* The table people read
to choose is not the table that decides the thing that matters. This skill asks the destination question
first, writes the answer down where the capture carries it, and refuses to act on it.

## When to use it (and when NOT to)

- **Use** before any stage acts on captured meeting audio: at engine selection, at pipeline configuration,
  and at every capture whose posture is not already recorded. **At the choice, not afterwards** — a hosted
  transcript and a local transcript are the same artifact, so afterwards there is nothing to inspect.
- **Do not use** to settle what the created relationship legally requires. That is
  `TRANSCRIPTION_CONSENT_THRESHOLD`, **held at
  ManualReview**
  this run because its own boundary must be fixed against `ZOOM_SECURITY_CONSENT_POLICY`, which is itself
  unsettled. Stage 2 fixed the direction: that node *"is triggered by … `AUDIO_PROCESSING_LOCALITY` (hosted
  posture → DPA). It is the legal consequence of two technical facts."* **This skill states the technical
  fact. A deferral is not an invitation to absorb.**
- **Do not use** to gate what audio reaches the recognizer. That is
  `VOICE_ACTIVITY_DETECTION_STAGE`,
  the next element of this chain, whose identity file does not exist yet. This skill settles the posture that
  gate will operate **inside**, and describes nothing of the gate.
- **Do not use** to name the recognizer or its settings — `TRANSCRIPTION_ENGINE_PROFILE`, element 3. Stage 3
  manufactured the direct edge from this node to that one and **rejected it on `ChainNecessity`**; the
  rejection binds this end, so this skill does not reach past the gate to the hub.
- **Do not use** to describe what the capture topology carried, or what a single mixed stream destroys.
  `CAPTURE_CHANNEL_ORIGIN` is **held at ManualReview**. Where audio was captured *from* and where it is
  subsequently *sent* are different questions.
- **Do not use** to fix retention or access class — `ZOOM_SECURITY_CONSENT_POLICY`, an **unregistered
  ManualReview carry-over**. Stage 2's distinctness finding is four words: *a deployment posture is not a
  policy.*
- **Do not use** to choose, to enforce or to recommend. **This skill settles which posture is in force,
  never which posture is right.**

## Steps (ordered — the counterparty question first, the stop last)

1. **Counterparty first: who else will have this audio?** Settle that the question is about **a pair, not a
   value** — the answer names a party: nobody, a new third party, or the party that already holds the
   recording. If an engine is being picked, say here that **a counterparty is being picked at the same
   keystroke**. A posture is not a property of this system; it is a property of a relationship, which is why
   obligations attach to it and why a configuration line cannot carry it.
2. **Ask the destination question of the engine choice, and only that.** *Does the audio leave the machine
   that recorded it?* Not the price, not the latency, not the word-error rate. **Asked second, the
   destination becomes a consequence of a decision already made**, and every later step then faithfully
   records the posture the procurement choice happened to imply.
3. **Name the posture, or write `unsettled`.**
   - **local runtime** — *"audio and transcript stay on the machine. Cost is hardware and time."*
   - **hosted API** — *"audio is transmitted to a third party."*
   - **Zoom cloud transcript** — *"the audio was already with Zoom by construction — the recording is
     theirs."*

   Where the destination is not known, **write `unsettled` as a value.** Do not leave the field blank and do
   not fill it with the local posture because nothing was seen leaving: **local is the only answer with an
   empty obligation set, so a blank is not neutral — it is the free answer wearing no label.**
4. **Attach the obligations in their own tense.** The hosted posture creates a **data processing
   relationship** whose agreement must be signed ***before any file is transferred***, plus an impact
   assessment and ongoing governance. The Zoom-cloud posture requires its setting on ***before the meeting is
   recorded***, and *"it is not generated retroactively."* Write the deadline **with** the obligation. An
   obligation without its tense is a backlog item; with its tense it is a gate — and **a gate passed without
   being satisfied stays passed.**
5. **Where the Zoom path is in play, record the second gate as a second gate.** *"Cloud recording is a plan
   entitlement. On an account without it, this path does not exist regardless of API scope — a scope grant
   and a plan entitlement are different gates."* Two gates, neither inferred from the other. And hold *no new
   processor* at its actual width: it is a claim that **the party count did not increase**, true for the
   stated reason — **not** a claim that the processing is permitted or that nothing is owed.
6. **Bind the posture to the capture, in-band.** Write it **where the capture is**, not in a deployment
   note, a runbook, an environment variable or a memory of how things were set up — all of which are read by
   people who already know the answer. **Nothing downstream can recover this:** every runtime calls the same
   checkpoints, *"word-error rate is essentially identical across them"*, and no transcript format has a
   field for where the audio was. The moment of choice is the only moment the fact exists as information.
7. **State the boundary, by owner.** Record that this is a **deployment posture, not a legal
   determination**. Name each withheld question with the party that holds it: the legal basis
   (`TRANSCRIPTION_CONSENT_THRESHOLD`, ManualReview, itself unsettled), retention and access
   (`ZOOM_SECURITY_CONSENT_POLICY`, unregistered carry-over), the capture topology
   (`CAPTURE_CHANNEL_ORIGIN`, ManualReview), the gate and the recognizer that follow. This step exists
   because *no new processor* and *the agreement is signed* both read as **permission** to a reader who needs
   permission.
8. **Stop: settle, and decline to enforce.** Do not obtain a consent, do not sign or refuse an agreement, do
   not execute or block the transfer, do not choose the engine, do not recommend a posture. Hand forward the
   posture, its obligations with their deadlines, its second gate, and its boundary; hand each withheld
   action to its owner **by name**. This is the only step discharged by an omission, and it is an
   uncomfortable one for a **head**: nothing has happened yet, the actions are cheap and still available,
   and the transfer has not occurred. **Withholding a conclusion at the tail of a chain is discipline about
   something already past; withholding an action at the head is standing next to the thing while it is still
   preventable and writing it down instead.**

## Worked instance

*Run against this vault's own deployment as it actually stands on **2026-07-27**, using only what this
vault and this run's sealed records contain. Nothing about the deployment is assumed beyond what is
recorded.*

- **Step 1 (counterparty):** the question asked of this pipeline is *which transcription engine should it
  use* — a question with a price table, a latency column and a Korean word-error-rate figure attached. The
  counterparty question is asked instead: **who else would have the meeting audio?** It has no table, and it
  is the one this skill answers.
- **Step 2 (destination):** the corpus's local runtimes keep audio and transcript on the machine; a hosted
  API transmits; the Zoom path applies only to audio that was already Zoom's. The question put to this
  system is which of those the configured engine implements. **This vault records no engine.**
- **Step 3 (name it):** the posture for this system is written **`unsettled`** — as a value, in the field.
  This is the finding, and it is not a placeholder. Stage 1 measured the same absence from the other
  direction when it admitted this candidate against the frozen 37-identity registry: *"No registered
  identity states whether meeting audio leaves the recording machine."* **Thirty-seven sealed identities and
  no posture among them.** The record says `unsettled` rather than `local`, which is exactly the substitution
  step 3 exists to refuse.
- **Step 4 (obligations in tense):** none are attached yet, and the reason is recorded rather than left as a
  blank: obligations are per-posture, and there is no posture. What **is** recorded is the deadline
  structure that will apply the moment one is chosen — an agreement in force *before any file is
  transferred*, a setting on *before the meeting is recorded*. **Both deadlines are still in the future for
  this system, which is the only condition under which they can be met**, and that is worth writing down
  while it is true.
- **Step 5 (the second gate):** the Zoom path is architecturally present in this vault —
  `ZOOM_CLOUD_RECORDING` is a **registered, sealed** identity. Its
  presence in the registry is a fact about the model, **not** about the account: whether the plan entitlement
  exists is recorded nowhere, and per the corpus it is a **different gate from API scope**. Recorded as two
  gates, both **unknown**, neither inferred from the other.
- **Step 6 (bind in-band):** the posture is written as a property of the capture rather than of the
  deployment, because there will be nothing later to read it off. This step is where the instance turns:
  **had a hosted engine already run, this record would be identical**, and no inspection of the transcript
  would tell the difference.
- **Step 7 (boundary, by owner):** recorded — the legal basis for any hosted transfer is
  `TRANSCRIPTION_CONSENT_THRESHOLD`'s, **held at ManualReview this run and itself unsettled**, so **no part
  of it may be inferred from this record**; retention and access are `ZOOM_SECURITY_CONSENT_POLICY`'s, an
  unregistered carry-over. Also recorded, and carefully: **this system's capture is a single mixed
  system-output loopback stream with no separate microphone channel.** That is a **deployment fact about
  this one system** — not a claim about what the corpus says and not a general property of captures — and
  what such a topology costs is `CAPTURE_CHANNEL_ORIGIN`'s, **held at ManualReview**, and is not derived
  here. Speaker diarization is **deferred by the operator, not excluded**; the deferral changes nothing in
  this record and weakens no part of it.
- **Step 8 (stop):** the record does **not** recommend a local runtime (that would be the ranking *not three
  prices* forbids), does **not** obtain or draft any consent, does **not** sign or decline any agreement,
  does **not** block any future transfer, and does **not** pick an engine. Each withheld action is named with
  its owner.

**Outcome:** this system's audio-processing posture is **`unsettled` as of 2026-07-27**, recorded as a value
rather than defaulted to the free one; both Zoom-path gates are **unknown and recorded separately**; the two
preconditions that would bind are **still ahead of the acts they govern**, which is stated while it remains
true. **And it matches what this run already found:** Stage 1 admitted this candidate precisely because no
registered identity answered the question, and Stage 3 made it the head of the backbone because *"whether
the audio leaves the machine that recorded it is settled before any stage acts on that audio."* The gap is
measured, not theoretical — and this file is the first thing in the vault that can hold the answer.

## Boundary

This skill settles **where the audio may go and when that is fixed**, and **stops at the settlement**. It
does **not** settle the legal basis the hosted posture's relationship requires, nor what consent must be
obtained, from whom, or in what form — that is `TRANSCRIPTION_CONSENT_THRESHOLD`, **held at ManualReview**
this run, whose span is a **different span** (§8 of the companion semantics document) and which Stage 2
recorded as *the legal consequence of two technical facts*; this skill supplies one technical fact and
**cites the consequence without absorbing it**. It does **not** describe the pre-recognition gate, its
tuning or its two silent losses — `VOICE_ACTIVITY_DETECTION_STAGE`,
the next element, not yet authored. It does **not** name the recognizer at its settings —
`TRANSCRIPTION_ENGINE_PROFILE`, reached only through the gate, because Stage 3 rejected the direct edge on
`ChainNecessity` and that rejection binds this end. It does **not** describe the capture topology or what a
single mixed stream destroys (`CAPTURE_CHANNEL_ORIGIN`, **held**), and it does **not** fix retention or
access class (`ZOOM_SECURITY_CONSENT_POLICY`, **unregistered ManualReview carry-over**). It carries none of
`TRANSCRIPT_HALLUCINATION_RISK`, `TRANSCRIPT_CONFIDENCE_SIGNAL` or `TRANSCRIPT_HANDOFF_FORMAT`, all **held
at ManualReview** this run and named here only as held elsewhere. It **reports** — compare-only, in the
direction Stage 1 and Stage 2 recorded it — that no registered identity states whether meeting audio leaves
the recording machine, and **repairs nothing**: `ZOOM_CLOUD_RECORDING`,
`ZOOM_MEETING_CONTENT_COLLECTION` and
`ZOOM_TRANSCRIPT_ARTIFACT` are **registered**, and no verdict
of theirs is re-decided, no field renamed, no schema corrected. It defines none of the dated ENTITIES: the
named runtimes and checkpoints, the hosted providers and their prices (**dropped at Stage 1** as dated
values), the resource benchmarks, the names of the legal instruments, Zoom's settings layout and its dated
reorganization, or the transcript format. **It transfers nothing, signs nothing, consents to nothing, blocks
nothing and recommends nothing.**

## Derivation

Generated LAST in the concept-to-skill closure for `AUDIO_PROCESSING_LOCALITY`, by reading each prior
stage's finalized file and deriving the next — no stage from memory, none skipped:

- Identity → `_identity/AUDIO_PROCESSING_LOCALITY.md`
  (the meaning: where the audio goes is a standing with a party, not a value on a scale — so the engine
  choice is a relationship decision made at a moment, and two of its three answers carry obligations that
  bind before the first byte moves)
- Goal → `_goal/audio_processing_locality_goal.md`
  (`definesGoal` — make the posture a recorded fact of the capture: recorded not implied, before the first
  act, with `unsettled` representable)
- Task → `_task/audio_processing_locality_task.md`
  (`requiresTask` — the G1–G7 gate ladder, G1 uniquely one-way and G7 uniquely discharged by withholding
  enforcement while enforcement is still possible)
- Knowledge → `_knowledge/audio_processing_locality_knowledge.md`
  (`requiresKnowledge` — K1–K5, K5 underneath: where the audio goes is a relationship with a party, and a
  relationship is not a setting)
- Method → `_method/audio_processing_locality_method.md`
  (`appliedThrough` → `developsSkill` — the T1–T8 ordered tests these 8 steps realize)
- Source → `transcription_engine_reference_2026_07_27.md`
  (functional/standards material, **L113-L128** the admitted span `SP-transcription_engine_reference_2026_07_27-09`:
  §4 *Where the audio goes* — the three postures, the DPA-before-transfer requirement, and *"three different
  postures, not three prices"*; §2's redirect line and §3's entitlement-vs-scope sentence read as the same
  document's own context)
- Chain neighbours: `sequencePrevious` = **none** — in-degree 0, the head of the backbone and one of the
  chain's two sources; the explicit sentinel Stage 3 sealed, never a bare name ·
  `sequenceNext` = `VOICE_ACTIVITY_DETECTION_STAGE`
  (the ForwardBackbone edge `governs` outbound; **its identity file does not exist yet**, so the pointer
  targets the sealed Stage-3 ordering record — a real, heading-exact anchor rather than a dangling file link)
- Provenance chain (resolvable): Stage 3 `## CandidateSetForStage4`
  ← Stage 2 `## C1`
  ← Stage 1 `## C0 Roster`

This terminal skill carries `## Derivation` back to the identity and **no outgoing chain edge**.
