---
name: transcribe_captured_audio
description: "Turn ONE completed capture's audio into ONE closed transcript artifact whose provenance and evidentiary ceiling are stated inside it — settle the processing posture as a value, record the pre-recognition gate that fixes which audio the recognizer actually received, bind checkpoint/runtime/settings as one attribution tuple to the text it emitted, bound any aggregate accuracy grade in the same record that carries the figure, designate exactly one emission under a recorded timing mode, cut an utterance grain a claim can point at and be checked against, say for every speaker label which of the two claims it supports, normalize it all into one artifact envelope with a role-fixed identifier and its origin/consent/redaction visible, and compose over that the strongest honest claim a line supports — carrying its own defeater in-band and writing the absent channel bound as an absence where the bound would have stood. Use AFTER capture is finished (bot_join_and_capture, 통합 스킬 2b, hands over the audio) and BEFORE any judgment (통합 스킬 4 reads the bounded artifact from outside). It does not collect, does not join a meeting, does not observe what it was not there for, and does not judge — nothing is called true, nothing is scored, no sufficiency is declared. Runs 9 member skills UNCHANGED, each exactly once, as one deterministic SINGLE-CONTEXT orchestration over a PARTIAL order — 12 sync finalize-then-read edge invocations plus 2 async fan-out/join callers, 3 concurrency lanes, 2 fan-out points, and 2 REAL wait-for-all barriers expressed as slot ledgers (J1 over 2 producers, J2 over 5 and not reducible)."
---

# transcribe_captured_audio

One reusable interface over 통합 스킬 3 of the Zoom meeting-AI report pipeline: it turns **the audio a
finished capture handed over** into **one closed transcript artifact that states what produced its text
and what that text is evidence OF**. It runs as one deterministic, single-context orchestration of **14
generated edge invocation callers** — 12 synchronous finalize-then-read handoffs and 2 asynchronous
fan-out/join callers — across **9 member skills, each invoked UNCHANGED and exactly once**.

**This is the first non-chain composite in this vault, and the seal says so rather than smoothing it
over.** `credential_access_foundation`, `meeting_open_and_invite` and `bot_join_and_capture` were each a
**strictly ordered chain**: largest antichain 1, `parallelGroups` empty, **no async caller generated at
all**, no barrier. This composite is a **PARTIAL ORDER** — largest antichain **3**, **8 of the 36 member
pairs incomparable**, **3 lanes**, **2 fan-outs**, and the **first two REAL wait-for-all barriers** in
this vault. Reading it as a linear chain would be wrong in eight places.

The structure is not a preference; it is read off the members' own dependencies, and each position earns
its place:

- **Locality, then the gate, then the engine** — because a posture that is settled *after* the audio has
  moved is not the posture the audio moved under, and a gate read while still open would attribute text to
  a recognizer whose input set is not yet fixed. `unsettled` and `unknown` are **admitted values**, not
  "not yet decided"; that is why they must be *finalized* before they are read.
- **The artifact envelope runs on its own lane** — it has no producer and its only obligation is to be
  finalized before the grain is cut. It is not late and it is not early; nothing ever ordered it against
  the recognition spine.
- **The accuracy bound opens its own lane at the engine** — a grade is a grade OF a subject, so the
  attribution tuple must be closed before the bound is written, and the bound then travels straight to the
  claim without touching the grain.
- **The grain waits for BOTH the container and the text** — a `segment_id` is a handle only relative to a
  fixed artifact and `source_offsets` is singular, so either alone is insufficient. That is barrier **J1**.
- **The claim waits for ALL FIVE bounds** — four distinct bounds plus the unit they attach to, **none
  substitutable for another**. That is barrier **J2**, terminal, and it is not reducible.

## Write no throwaway script

**RUN `core/` — THIS IS NOT OPTIONAL AND IS NOT WHAT THIS RULE FORBIDS.** Every documented
`python -m core.*` command in this file is to be run exactly as written. `core/` IS the stage's work; it
was authored for it, it holds the refusals this stage is answerable for, and improvising around it is a
different and worse fault than the one below. **Running the commands is required. Writing new ones is
what is forbidden.**

**DO NOT WRITE A SCRIPT TO READ SOMETHING.** Open the file and read it. Where a shell is genuinely
needed — a registry value, an installed font, a process — one line is the whole of it.

Observed across real runs of this pipeline: small scripts were written to pretty-print a transcript,
to pull one timestamp out of a run record, to re-print a render record, to show a closed trail, and to
check an environment variable. **Not one of them was necessary.** Every answer was in a file that could
simply be read, or in a single shell line. They were convenience, and each was deleted afterwards —
which is exactly why the habit survives: it never leaves a trace to notice.

> **THE TEST IS NOT WHETHER THE SCRIPT WAS HARMLESS. IT IS WHY IT WAS WANTED.**
> A script to READ is unnecessary — read the file.
> A script to COUNT, AGGREGATE OR SUMMARISE means work is being done that this stage did not ask for,
> and the stage that produced the thing has already said what it is.

**And a script is never the fix for a gap.** If something genuinely needs doing that no command here
does, that is a finding about this pipeline and it is REPORTED — not quietly patched by a program
written on the spot and thrown away. A gap covered by hand once is a gap nobody knows about the next
time, because the next run has no memory of the hand that covered it.

**Never write into a skill folder.** Nothing this stage does creates a `.py` anywhere under
`_skill/` or under a deployed package — not a helper, not a patch, not a temporary file.

## Parameters

**This skill is a MODULE and these are its parameters.** `/transcribe_captured_audio` is already the call —
nothing further is needed to invoke it, and *"이 스킬을 실행해주세요"* is not a parameter. Values may be
supplied in the same line as the call, or left out.

> **THE RULE, and it is the whole reason this list exists: A VALUE SUPPLIED IS NOT ASKED FOR AGAIN.**
> Take it, say which parameter you took it as, and move on. Ask ONLY for what was not supplied. Never
> re-ask for something already given, and never default something that was not.

| parameter | standing | what it is |
|---|---|---|
| the recognizer checkpoint | **BLOCKING — never assumed** | which checkpoint recognizes this audio. It is bound into the artifact as part of the attribution tuple, so a different checkpoint is a different claim about the same sound |
| the meeting language | **BLOCKING — never assumed** | the language of the meeting. **Omitting it selects automatic detection, which is a CHOICE and not an absence** — so it is chosen out loud, not fallen into |
| the capture to transcribe | **BLOCKING** | the capture run id `bot_join_and_capture` (통합 스킬 2b) wrote. The `.wav` and the named capture gaps are READ from it |
| an audio file path directly | alternative | transcribes a `.wav` with no capture run behind it. Then no capture gaps travel with it |
| the output directory | optional | where the sealed artifact lands. Defaults inside this skill's own folder |
| recognizer tuning — device, voice-activity gating, previous-text conditioning | optional | each changes what the recognizer received or produced, so **each is recorded in the artifact** rather than applied invisibly |

**No credential is a parameter here.** The recognizer runs inside this process on a public checkpoint and
**the audio never leaves this machine.** Nothing in this list is a secret, and nothing here needs one.

**The two blocking parameters are asked FRESH every run.** Not carried from the last run, not inferred from
the audio, not defaulted — because both are bound into the sealed artifact as the basis of every claim it
makes, and a guess there is a false attribution.

## Reporting

> **Tell the operator only what they must DECIDE and what is BLOCKED. Everything else is already IN THE
> SEALED ARTIFACT this composite emits.** Do not narrate internal reasoning, do not explain checks that
> passed, do not justify what was not done, and do not volunteer a judgement that belongs to another stage.
> **A verdict nobody asked for is noise, and it buries the one line that mattered.**

**ONE CARVE-OUT, AND IT IS REPORTED EVERY RUN, BEFORE THE WORK: THE FLOW.** What this stage
**receives and from which skill**, what it **produces**, and **which skill reads it next** — two or
three lines in, one or two out. `core/preflight.py` already prints exactly those lines under *WHAT
THIS STAGE RECEIVES, AND FROM WHERE* and *WHAT THIS STAGE PRODUCES, AND WHO READS IT NEXT*; pass
them on. **It is orientation the operator needs in order to act, not narration about internal
reasoning** — it is neither a DECISION nor a BLOCK, and it is reported anyway. **It is not a licence
to recite the rest of the preflight.**

**NAME SKILLS BY THEIR SKILL NAME when speaking to the operator** — `bot_join_and_capture`,
`transcribe_captured_audio`, `judge_transcript_purpose`. **The `통합 스킬 N` numbers throughout this
file are internal shorthand between the builder and the vault; they mean nothing to someone
receiving this pipeline.** They appear nowhere the operator can act on, and the thing the operator
will actually type is the name. A number may follow a name in parentheses where it genuinely helps —
`judge_transcript_purpose (통합 스킬 4)` — but **a number must never appear alone**.

**The artifact IS the record — no separate one is written and none is to be created.** Every fact this
composite settles is recorded inside it at the moment it exists as information; that is the whole point of
the two barriers. **Do not author a summary file, a log or a run-record document to hold what this section
tells you not to say.** An invented file is not restraint — it is the same narration written somewhere
nobody asked for, and unlike the console it stays on disk. Not saying a thing means not saying it.

- **A passed check needs no sentence.** A posture that settled, a gate that closed, a ledger that
  completed, a bound written where it belongs — the sealed artifact carries all of it, and **none of it is
  reported to the operator**.
- **The absences are WRITTEN, not announced.** `unknown` as a value, speaker attribution recorded ABSENT,
  the withheld channel bound written as an absence per step 8 — each is recorded exactly as it is now.
  Saying them again to the operator adds nothing the artifact does not already carry.
- **What this composite may not say at all is what the material IS.** *"This sounds like a one-person
  narration rather than a meeting"* is a **judgment**; it belongs to 통합 스킬 4, which reads the bounded
  artifact from outside. **Nothing is judged here — not to the operator, and not into the artifact.**
- **A BLOCK is reported** — absent audio, an unavailable checkpoint, a runtime that will not load: one line
  naming what is blocked and what would unblock it.
- **The QUESTIONS this composite must ASK are not narration and they stay** — **which checkpoint** and
  **which language** (omitting the language means auto-detect, which is a choice and not the absence of
  one). Ask them; do not explain them.
- **Nothing else is reported.** Not the lanes, not the fan-outs, not which caller filled which slot, not
  the linear extension that happened to be taken.

## Interface

- **Input**:
  - **The completed capture's audio**, handed over by `bot_join_and_capture` (통합 스킬 2b), which ends
    *"at the TRANSCRIPT ARTIFACT's door"*. This composite is entered **after capture is finished**.
  - **The credential-and-access foundation** established by `credential_access_foundation` (통합 스킬 1) —
    credentials **runtime-injected, never embedded**. There is **no credential step inside this composite**.
  - **`core/` VALUES supplied by the invoking caller AFTER sealing** — engine family, runtime, checkpoint,
    VAD thresholds, and whether a diarizer is run. **They are not members, not edges, not workflow steps,
    not context boundaries.** Every member records what ran; no member recommends what should.
  - Environmental: the bound **runRoot**. (Not an argument to the composite's logic.)
- **Outcome**: **one closed transcript artifact whose provenance and evidentiary ceiling are stated inside
  it**, every fact recorded at the only moment it exists as information —
  - a **processing posture** settled as a **value**, in-band with the capture, its obligations written
    while their deadlines are still in the future;
  - a **pre-recognition gate** recorded as a position between two live losses, `unknown` **written as a
    value** rather than left as a silence — fixing *which audio the recognizer actually received*;
  - an **engine attribution**: checkpoint, runtime and settings as **ONE tuple** bound to the text emitted;
  - a **bound on any aggregate grade** of that engine, in the same record that carries the figure;
  - a **timing mode** and exactly one **designated** emission, the batch branch recorded as an *answered*
    question rather than an unasked one;
  - an **utterance grain** cut so a claim can point at one piece of it and be checked;
  - for **every** speaker label, **which of the two claims it supports** — a KIND, never a degree;
  - a **normalized artifact** with one role-fixed identifier and its origin, consent linkage and redaction
    representation visible;
  - and over all of it, the **strongest honest claim** a line supports — of a fixed form, carrying its own
    defeater in-band, with the **absent channel bound written as an absence where the bound would have
    stood**.
  - **Nothing is collected. Nothing is judged.** No line is called true, none is scored, none is ruled
    quotable, no sufficiency is declared. The bounded artifact goes to 통합 스킬 4 and the composite stops.

## Members (invoked UNCHANGED, exactly once each, in dependency order)

All nine are code-free concept/governance skills, called as-is; none was modified and none was given a
sync or async parameter. Lane is a **dispatch and ordering unit, not a visibility boundary**.

1. [AUDIO_PROCESSING_LOCALITY](../AUDIO_PROCESSING_LOCALITY/SKILL.md) — *Lane 1, source (in-degree 0).*
   Settle the processing posture as one of its admitted **values**, in-band with the capture, and write the
   obligations that posture carries while their deadlines are still in the future.
2. [ZOOM_TRANSCRIPT_ARTIFACT](../ZOOM_TRANSCRIPT_ARTIFACT/SKILL.md) — *Lane 2, entire lane, source
   (in-degree 0).* The envelope: a role-fixed identifier, the recorded origin, the consent linkage and
   redaction representation, and the empty `"segments": []` slot the grain later fills. **Its only ordering
   obligation is to finalize before the grain is cut.**
3. [VOICE_ACTIVITY_DETECTION_STAGE](../VOICE_ACTIVITY_DETECTION_STAGE/SKILL.md) — *Lane 1.* The
   pre-recognition gate, recorded as a position between two live losses, operating *inside* whichever
   posture is in force, with `unknown` written as a value.
4. [TRANSCRIPTION_ENGINE_PROFILE](../TRANSCRIPTION_ENGINE_PROFILE/SKILL.md) — *Lane 1, fan-out **F1**
   (out-degree 3).* Checkpoint, runtime and settings as **one attribution tuple**, bound to the text it
   emitted.
5. [TRANSCRIPT_ACCURACY_METRIC_LIMIT](../TRANSCRIPT_ACCURACY_METRIC_LIMIT/SKILL.md) — *Lane 3, entire
   lane.* The bound on any aggregate figure, written into the same record that carries the figure. Against
   an unfinished producer, `unrecorded` and `not-yet-recorded` are indistinguishable and it would emit a
   false `ungradeable`.
6. [TRANSCRIPTION_TIMING_MODE](../TRANSCRIPTION_TIMING_MODE/SKILL.md) — *Lane 1, out-degree 2, feeds
   **both** barriers through two different callers into two different ledgers.* The mode, and exactly one
   **designated** emission — the single text that IS the record.
7. [TRANSCRIPT_SEGMENT_MODEL](../TRANSCRIPT_SEGMENT_MODEL/SKILL.md) — *Lane 1, **barrier J1**, 2-slot
   ledger, out-degree 2.* The per-utterance grain: a stable `segment_id` relative to a fixed artifact, a
   singular `source_offsets`, `start_ms`/`end_ms`, and `speaker: { speaker_id, display_name, role }`.
8. [SPEAKER_ATTRIBUTION_BASIS](../SPEAKER_ATTRIBUTION_BASIS/SKILL.md) — *Lane 1.* For **every** label in a
   **closed** label set, which of the two claims it supports — acoustic-only vs. externally bound, with the
   `[source]` requirement. A KIND, never a degree. Its floor is a **count**, which is why its producer must
   be finalized before it is read.
9. [TRANSCRIPT_EVIDENCE_CLAIM](../TRANSCRIPT_EVIDENCE_CLAIM/SKILL.md) — *Lane 1, **barrier J2**, 5-slot
   ledger, sink (out-degree 0).* The strongest honest claim a line supports, of a fixed form, carrying its
   own defeater in-band; its step 3 is *"Gather the bounds in force BY NAME. Compute none of them,"* and
   its step 8 writes **the absence where the withheld channel bound would have stood**.

## Body

Deterministic, **one owning context** — `transcribe_captured_audio_partial_order_context`, whose
`contextLifetime` opens at **F0** (composite entry) and closes when `TRANSCRIPT_EVIDENCE_CLAIM` is invoked
at the terminal barrier **J2** — owning **all 14 callers and both join ledgers**, with a
`contextConcurrencyCeiling` of **3**. **One context is NOT serialization**: dispatch lives in the two async
callers *inside* it, so the permitted width 3 remains available. **Contexts do not create concurrency —
incomparability does.** No conditionals, no loops: each member's own internal branching is that member's
procedure, and each of the 9 is invoked **exactly once**.

**The ordering is a PARTIAL order and the linear extension is not unique.** What is determined is: which
14 callers run (each once), which members are invoked and how often (9 of 9, once each), what each caller
does on discharge, and — because of the two barriers — **the result, which is schedule-independent since
arrival order is never a trigger**. `deterministic: true` is a property of the orchestration, not of the
interleaving.

**3 lanes** (a minimum chain cover, provably minimal by Dilworth): **Lane 1 `recognition-and-grain`** (7 —
a genuine directed path `APL → VAD → TEP → TTM → TSM → SAB → TEC`, internally totally ordered, the spine),
**Lane 2 `artifact-envelope`** (1 — `ZTA`), **Lane 3 `accuracy-bound`** (1 — `TAML`). **2 fan-outs**:
**F0** at composite entry, a fan-out **by absence** (two in-degree-0 sources; nothing ever ordered them
against each other); **F1** at `TRANSCRIPTION_ENGINE_PROFILE`, a fan-out **by divergence** — out-degree 3,
but **out-degree 3 is not fan-out width 3: F1 opens exactly ONE new lane**, and its third out-edge runs
straight to the terminal barrier. Lane 1 is the spine — both fan-outs dispatch *from* it and both joins
reconverge *into* it — so it is never an independently dispatched branch and has **no dispatch caller of
its own**; that is why there are **2 async callers, not 3**.

The callers run inside the one context; step numbers are a reading order over **one** linear extension,
and where a step is free to move it says so:

0. [async_edge_fanout_f0_join_j1_invocation_skill](edges/async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md)
   — **F0 + J1.** Dispatches Lane 1 (caller 1) and Lane 2 (caller 2) **independently**, and **opens the J1
   ledger with both slots outstanding**. It holds the barrier and **fills no slot**.
1. [sync_edge_locality_to_vad_invocation_skill](edges/sync_edge_locality_to_vad_invocation_skill/SKILL.md)
   — E1 `APL→VAD`, Lane 1 entry. **Invokes `APL`**, reads its finalized posture value, **invokes `VAD`**.
2. [sync_edge_artifact_to_segmentmodel_invocation_skill](edges/sync_edge_artifact_to_segmentmodel_invocation_skill/SKILL.md)
   — E9 `ZTA→TSM`, cross-lane L2→L1. **Invokes `ZTA`**, reads the finalized envelope, **fills `J1.a`, then
   STOPS unless the ledger is complete.** **FREE anywhere from entry until J1 completes** — that its
   producer sits at position 2 and its co-producer at position 6 of one arbitrary linearization is
   **refused by name** as a licence to invoke on arrival.
3. [sync_edge_vad_to_engineprofile_invocation_skill](edges/sync_edge_vad_to_engineprofile_invocation_skill/SKILL.md)
   — E2 `VAD→TEP`. Reads the finalized gate record and its outcome — the recognizer's **actual admitted
   input** — and **invokes `TEP`**.
4. [async_edge_fanout_f1_join_j2_invocation_skill](edges/async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md)
   — **F1 + J2.** On `TEP`'s finalized tuple, opens Lane 3 (caller 5) and continues Lane 1 (caller 6)
   **independently**, registers the engine bound (caller 7, which opens no branch), and **opens the J2
   ledger with all five slots outstanding**. Holds the terminal barrier and **fills no slot**. This is the
   composite's **widest moment** — `{ZTA, TAML, TTM}`, exactly the unique maximum antichain.
5. [sync_edge_engineprofile_to_metriclimit_invocation_skill](edges/sync_edge_engineprofile_to_metriclimit_invocation_skill/SKILL.md)
   — E3 `TEP→TAML`, cross-lane L1→L3, the fan-out edge. Reads the tuple as *the subject a grade is a grade
   OF* and **invokes `TAML`** directly — **no ledger; its consumer has in-degree 1.**
6. [sync_edge_engineprofile_to_timingmode_invocation_skill](edges/sync_edge_engineprofile_to_timingmode_invocation_skill/SKILL.md)
   — E4 `TEP→TTM`. Reads the **same** finalized tuple as *the recognizer whose emissions the designation
   ranges over* and **invokes `TTM`**. A distinct guarantee from caller 5's, not a duplicate.
7. [sync_edge_engineprofile_to_evidenceclaim_invocation_skill](edges/sync_edge_engineprofile_to_evidenceclaim_invocation_skill/SKILL.md)
   — E5 `TEP→TEC`, forward skip. Reads the *engine E at settings S* bound **BY NAME**, **fills `J2.a`, then
   STOPS unless complete.** **The longest persistence obligation in the composite** — the bound must still
   be directly readable four members later. **FREE from F1 until J2 completes.**
8. [sync_edge_metriclimit_to_evidenceclaim_invocation_skill](edges/sync_edge_metriclimit_to_evidenceclaim_invocation_skill/SKILL.md)
   — E6 `TAML→TEC`, cross-lane L3→L1. Reads the finalized bound BY NAME, **fills `J2.b`, then STOPS unless
   complete.** Lane 3 closes here. **FREE after caller 5 until J2 completes.**
9. [sync_edge_timingmode_to_segmentmodel_invocation_skill](edges/sync_edge_timingmode_to_segmentmodel_invocation_skill/SKILL.md)
   — E10 `TTM→TSM`. Reads the finalized designated emission, **fills `J1.b`, then STOPS unless complete.**
   **Adjacency to the consumer is refused by name as a licence.**
10. [sync_edge_timingmode_to_evidenceclaim_invocation_skill](edges/sync_edge_timingmode_to_evidenceclaim_invocation_skill/SKILL.md)
    — E8 `TTM→TEC`, forward skip. Reads mode and designation BY NAME, **fills `J2.d`, then STOPS unless
    complete.** Under the batch branch the payload is **degenerate but not absent** — an *answered*
    question, which an unfinalized read could not tell from an unasked one. **FREE after caller 6 until J2.**

▸ **BARRIER J1 — wait-for-all over `{ZTA, TTM}`, 2 slots**, held by caller 0. Whichever of callers 2 or 9
finds the ledger complete **invokes `TRANSCRIPT_SEGMENT_MODEL` exactly once with both payloads**. **Lane 2
closes here.**

11. [sync_edge_segmentmodel_to_speakerbasis_invocation_skill](edges/sync_edge_segmentmodel_to_speakerbasis_invocation_skill/SKILL.md)
    — E11 `TSM→SAB`. Reads the finalized per-utterance unit and **invokes `SAB`**. Finalized because the
    consumer's floor is a **count** over a set that must be closed.
12. [sync_edge_segmentmodel_to_evidenceclaim_invocation_skill](edges/sync_edge_segmentmodel_to_evidenceclaim_invocation_skill/SKILL.md)
    — E12 `TSM→TEC`, forward skip. Reads the finalized citable unit — the single edge that puts anything
    **positive** in the claim's form — **fills `J2.e`, then STOPS unless complete.** **FREE after J1.**
13. [sync_edge_speakerbasis_to_evidenceclaim_invocation_skill](edges/sync_edge_speakerbasis_to_evidenceclaim_invocation_skill/SKILL.md)
    — E7 `SAB→TEC`. Reads the acoustic-only / externally-bound distinction and the `[source]` requirement BY
    NAME, **fills `J2.c`, then STOPS unless complete.** **Position 8 of 9 and adjacency are BOTH refused as
    licences.**

▸ **BARRIER J2 — wait-for-all over ALL FIVE `{TEP, TAML, SAB, TTM, TSM}`, 5 slots**, held by caller 4,
**terminal**. Whichever of callers 7, 8, 10, 12 or 13 finds the ledger complete **invokes
`TRANSCRIPT_EVIDENCE_CLAIM` exactly once with all five payloads**. The composite ends here.

**How a barrier is expressed.** A **ledger with one named slot per inbound edge**, owned by the
fan-out/join caller, which **fills no slot itself**. Each feeding caller (a) discharges its own
finalize-then-read, (b) marks **its own** slot with the payload it read, (c) **evaluates the WHOLE
ledger** — any slot outstanding → **STOP**; all discharged → **invoke the consumer exactly once with all
payloads**. **Fill-mark, evaluate and invoke are one indivisible step**, so exactly one caller observes the
transition. **The trigger is ledger completeness, never arrival**, and three bad inferences are refused by
name inside all seven join-feeding callers: *"my producer finalized, so the consumer may start"*; *"I am
adjacent to the consumer, so I am the last arrival"*; *"I sit later in the linear extension, so the others
must be done."* **The invoker is NOT fixed in advance at either barrier** — `meeting_open_and_invite`'s
static advance-designation was sound there only because its producers were mutually comparable, and it is
**not** re-introduced here. The two ledgers are **disjoint objects with disjoint writer sets**
(`{2, 9}` and `{7, 8, 10, 12, 13}`; `2 + 5 = 7`, exactly the seven join-feeding callers, **no caller writes
both**) and they are **NESTED** — F1 falls strictly before J1, so **there is no moment at which no ledger
is open**.

**Concurrency is independent dispatch, never a weakened edge.** All 12 edges stay
`finalize_then_read_before_proceed`, including the 3 cross-lane edges (E3, E6, E9) and the 3 intra-lane
forward skips (E5, E8, E12). **An edge crossing two independent lanes is not a weaker edge** — concurrency
lives in the gaps *between* lanes, never on a handoff. E3 and E6 are the instructive pair: both cross a
lane boundary, yet E3's caller invokes directly and E6's stops at a ledger. **Crossing a lane is not what
creates a barrier; a consumer with incomparable producers is.** The freedom claimed is **exactly the 8
incomparable pairs, no more**; the concurrency windows are widths **2, 3, 2, 1** and the ceiling of **3**
is a ceiling, not an observation.

**Permitted, not compelled — and the two halves do not travel together.** A fully serial schedule is legal
and violates nothing. **The barriers are NOT optional even under serial execution**, because the claim's
step 3 gathers the bounds **BY NAME** and ***ran is not read***. **The width is a licence; the ledgers are
compelled.**

**Obligations the seal does not flatten:**

- **`J2` stays at FIVE and may not be reduced.** Four of its five producers lie on Lane 1 and are ordered
  among themselves, so waiting for `SAB` implies the other three **ran** — ***ran is not read***. Dropping
  E5, E8 or E12 as "implied" would **substitute an inference about payload for an actual read**, which
  `TRANSCRIPT_EVIDENCE_CLAIM`'s own procedure forbids. Four distinct bounds plus the unit the claim attaches
  to, **none substitutable for another**.
- **The refused edge `TAML → TSM` and the four refused inverses (`SAB→TSM`, `TSM→ZTA`, `TSM→TTM`,
  `APL→TEP`) are preserved by the ABSENCE OF CALLERS, not by an addressing wall.** With one owning context,
  `TAML`'s bound is **addressable** at the moment `TSM` is invoked if `TAML` happened to run early. **It is
  nonetheless forbidden**: no caller exists for it, and J1 has exactly two slots, neither of them `TAML`'s.
  Nothing may reach that bound because **nothing there is entitled to read it** — *not* because it is out of
  reach. **A later reader must NOT treat the single context as permission to re-open any of them**, nor any
  of the other tested-and-rejected pairs. They are **settled non-edges, not missing steps.**
- **Five feeders/consumers named by members are NON-members**, held in ManualReview and given no caller:
  `CAPTURE_CHANNEL_ORIGIN` (the only feeder of `SPEAKER_ATTRIBUTION_BASIS`, and the claim's channel bound),
  `TRANSCRIPT_HANDOFF_FORMAT` (the only consumer of `TRANSCRIPTION_TIMING_MODE`),
  `TRANSCRIPT_HALLUCINATION_RISK`, `TRANSCRIPTION_CONSENT_THRESHOLD`, `TRANSCRIPT_CONFIDENCE_SIGNAL`. Those
  relations **leave** the composite, and **no step may reach outside it to fill the claim's absent channel
  bound.** **The composite is nonetheless self-sufficient in its own outputs** — all four in-composite
  bounds have in-composite producers, and the withheld one is handled by that member's own step 8, *"write
  the absence where the bound would have stood."* **This composite does not close that gap and must not be
  read as owing it.**
- **Position is not satisfaction, and *ran* is not *read*.** The three forward skips make it explicit:
  being ordered after a producer is not the same as having read its finalized output, and the intervening
  members do not carry the payload forward on the consumer's behalf.
- **The 9 members are called UNCHANGED.** No sync or async parameter was added to any of them. Every
  calling concern — finalize-then-read, barrier waiting, lane membership, which caller invokes a shared
  consumer — lives in a **caller**, never in a member. The three multi-out-degree producers (`TEP` 3,
  `TTM` 2, `TSM` 2) are each invoked once and read by several callers; **no caller restarts a producer
  another caller invoked.**
- **There is no credential step, no collection step, no join-the-meeting step, and no judgment step.**

## Reported, not repaired

Two upstream observations carried forward rather than silently dropped. **Neither changes any derived
result, and neither is repaired here — correcting an upstream entity file is a separate act.** **They are
carried in this file and in the emitted artifact, for a later reader — they are not narrated to the
operator at run time. **No separate record file is written by this composite and none is to be created.**

1. The **mode** entity's Lane 2 sentence says *"Incomparable with **five** Lane 1 members"* and then names
   only **four** (`APL`, `VAD`, `TEP`, `TTM`). The **async** entity's phrasing is the correct one — *four*
   Group 1 members plus Group 3's `TAML` = **five of the eight** incomparable pairs. **The total of 5 pairs
   is right everywhere; only that one sentence miscounts.**
2. The **agent** entity's ownership listing files the three cross-lane sync callers under lane headings
   (E3/E6 under Lane 3, E9 under Lane 2), while its own *deliberately NOT scoped* argument states those
   callers *"have no home lane at all."* Both are true of different things — the headings are a reading
   convenience, the argument is about assignability. **This seal follows the argument**: no caller is
   assigned to a lane, and lane membership is named only to locate a dispatch or a reconvergence.

## Execution layer

Runtime code lives in `core/` — added to this sealed composite folder by the caller **AFTERWARD**, exactly
as for `credential_access_foundation`, `meeting_open_and_invite` and `bot_join_and_capture`. The nine
member skills remain deliberately code-free concept/governance skills. **`core/` holds VALUES, not
identities**: nothing below is a member, an edge, a workflow step, or a context boundary, and nothing below
may be written into a member's identity.

**Decisions already made, to be enclosed against:**

- **Engine family fixed to Whisper; runtime fixed to `faster-whisper`.** One install.
- **Checkpoint default `large-v3`**, already present in the local HuggingFace cache, so **the default path
  downloads nothing**. **The invoking agent ASKS which checkpoint rather than assuming.** The checkpoint is
  a **runtime argument**: switching it is a lazy download and **never a reinstall**.
- **VAD thresholds** are runtime arguments too. `VOICE_ACTIVITY_DETECTION_STAGE` records the gate and its
  outcome; it does not recommend a threshold.
- **Speaker diarization is DEFERRED, not excluded.** `SPEAKER_ATTRIBUTION_BASIS` is a **full member**, its
  obligations hold, and it is invoked UNCHANGED. What is deferred is **running a diarizer**. With
  diarization off, the honest record is that **speaker attribution is ABSENT** — *not* that it is
  unnecessary, and *not* that a single label covers everyone. A deferral is a project-schedule fact about
  `core/`, never a statement about what the identity contains.
- **This operator's capture is a single mixed loopback stream with no separate microphone channel**, so
  **channel origin does not exist in their recordings** and no downstream processing recovers it. This is a
  `core/`-and-run-record fact about **one recorder** — **never an identity claim**, and never a reason to
  narrow `CAPTURE_CHANNEL_ORIGIN`, which is a non-member here in any case. The claim's channel bound is
  therefore written as an **absence**, per `TRANSCRIPT_EVIDENCE_CLAIM`'s own step 8.

### Usage

**RUN THE COMMANDS BELOW. Do not write a script, and do not read `core/run.py` and improvise an
invocation from it.** This block was missing from the sealed file for one deployment cycle, and the
observed consequence is that an invoking agent with no documented command reads the code and invents
its own call.

```text
_skill/transcribe_captured_audio/
  SKILL.md
  requirements.txt
  core/
    __init__.py   posture.py   gate.py       engine.py    timing.py
    segments.py   speaker.py   claim.py      artifact.py  preflight.py   run.py
```

**START HERE ON A MACHINE THAT HAS NOTHING SET UP.** One command, one pass, everything this
stage needs — not one stop per missing thing:

```bash
python -m core.run --preflight
python -m core.run --preflight --audio "<path>\meeting_audio.wav" --source-run <capture run id>
```

It says **what this stage receives and from where**, **what it produces and who reads it next**,
and then names **every required input, present or absent** — what each one is, whether it BLOCKS
or is optional, and what breaks without it. A row that only speaks up when it is missing leaves a
reader unable to see why the values they already have matter, or which absent one to chase first.
**How to supply it** is added only for the ones that are absent: the operator gives the value in
chat, or names a file that holds it, and the flag beside the row carries it. It also reports which
checkpoints are already cached on this machine and which would download on first use.

**It measures and reports.** Nothing is transcribed, no model is loaded and no file is written —
`core/run.py`'s own preflight-stop still runs at the top of a real transcription and is the thing
entitled to refuse. **And it does not answer the two questions**: which checkpoint and which
language appear as inputs that WILL BE ASKED, with the flag that carries each answer, and this
surface supplies neither.

One-time setup — one non-stdlib dependency, and the default checkpoint is already cached:

```bash
pip install faster-whisper
```

**ASK THE OPERATOR WHICH CHECKPOINT AND WHICH LANGUAGE BEFORE TRANSCRIBING.** Neither is assumed.
To show what is available and what a switch costs:

```bash
python -m core.run --list-checkpoints
```

Transcribe one capture:

```bash
python -m core.run --audio "<path>\meeting_audio.wav" --language ko --source-run <2b run id>
```

- `--checkpoint` defaults to `large-v3`, which is already in the local cache, so the default path
  downloads nothing. Another checkpoint is a lazy download, never a reinstall.
- `--language` omitted means auto-detect; supply the ISO code when the operator has fixed it.
- `--device` defaults to `auto`.
- `--source-run` binds the artifact to the capture run 통합 스킬 2b opened.
- `--out-dir` defaults to `<skill>/_transcripts` — the artifact and its caption view land beside
  the skill that wrote them. `--out-dir <path>` puts them somewhere else if you want them
  somewhere else.

**Two flags exist and are DEFAULTS-OFF for a reason. Do not set them to make a run "work":**

- `--no-vad` feeds the recognizer the silence the gate would have removed. On silence the model
  produces fluent invented text, and **both default confidence filters pass it** — measured on this
  machine: 33 s of silence yielded a confident, entirely fabricated line.
- `--condition-on-previous-text` lets one window's output steer the next, so a single hallucination
  propagates forward through the rest of the transcript.

Outputs land in the out-dir: `<artifact_id>.json` — **what 통합 스킬 4 reads** — and
`<artifact_id>.md`, a lossy human-readable view that drops the profile, the gate record and the
confidence signals. **Hand the `.json` forward, never the `.md`.**

**What `core/` must be enclosed to preserve:** it supplies the values a run needs and records what
actually ran; it does **not** decide membership, does not add or remove an edge, does not narrow J2 below
five slots, does not designate a barrier invoker in advance, and does not reach any of the refused edges.
Credentials are drawn from `credential_access_foundation` (통합 스킬 1) at call time and are
**runtime-injected, never embedded**. The input `.wav` and its run record come from
`bot_join_and_capture` (통합 스킬 2b); the closed artifact goes to 통합 스킬 4.

## Links

- identity -> COMPOSITE
- producedBy -> composite_sealing_skill
- usesSkill -> composite_sealing_skill
- compositeEntity -> transcribe_captured_audio_composite.md
- workflow -> transcribe_captured_audio_workflow.md
- members ->
  [AUDIO_PROCESSING_LOCALITY](../AUDIO_PROCESSING_LOCALITY/SKILL.md),
  [ZOOM_TRANSCRIPT_ARTIFACT](../ZOOM_TRANSCRIPT_ARTIFACT/SKILL.md),
  [VOICE_ACTIVITY_DETECTION_STAGE](../VOICE_ACTIVITY_DETECTION_STAGE/SKILL.md),
  [TRANSCRIPTION_ENGINE_PROFILE](../TRANSCRIPTION_ENGINE_PROFILE/SKILL.md),
  [TRANSCRIPT_ACCURACY_METRIC_LIMIT](../TRANSCRIPT_ACCURACY_METRIC_LIMIT/SKILL.md),
  [TRANSCRIPTION_TIMING_MODE](../TRANSCRIPTION_TIMING_MODE/SKILL.md),
  [TRANSCRIPT_SEGMENT_MODEL](../TRANSCRIPT_SEGMENT_MODEL/SKILL.md),
  [SPEAKER_ATTRIBUTION_BASIS](../SPEAKER_ATTRIBUTION_BASIS/SKILL.md),
  [TRANSCRIPT_EVIDENCE_CLAIM](../TRANSCRIPT_EVIDENCE_CLAIM/SKILL.md)
- edges ->
  [async_edge_fanout_f0_join_j1_invocation_skill](edges/async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md),
  [sync_edge_locality_to_vad_invocation_skill](edges/sync_edge_locality_to_vad_invocation_skill/SKILL.md),
  [sync_edge_artifact_to_segmentmodel_invocation_skill](edges/sync_edge_artifact_to_segmentmodel_invocation_skill/SKILL.md),
  [sync_edge_vad_to_engineprofile_invocation_skill](edges/sync_edge_vad_to_engineprofile_invocation_skill/SKILL.md),
  [async_edge_fanout_f1_join_j2_invocation_skill](edges/async_edge_fanout_f1_join_j2_invocation_skill/SKILL.md),
  [sync_edge_engineprofile_to_metriclimit_invocation_skill](edges/sync_edge_engineprofile_to_metriclimit_invocation_skill/SKILL.md),
  [sync_edge_engineprofile_to_timingmode_invocation_skill](edges/sync_edge_engineprofile_to_timingmode_invocation_skill/SKILL.md),
  [sync_edge_engineprofile_to_evidenceclaim_invocation_skill](edges/sync_edge_engineprofile_to_evidenceclaim_invocation_skill/SKILL.md),
  [sync_edge_metriclimit_to_evidenceclaim_invocation_skill](edges/sync_edge_metriclimit_to_evidenceclaim_invocation_skill/SKILL.md),
  [sync_edge_timingmode_to_segmentmodel_invocation_skill](edges/sync_edge_timingmode_to_segmentmodel_invocation_skill/SKILL.md),
  [sync_edge_timingmode_to_evidenceclaim_invocation_skill](edges/sync_edge_timingmode_to_evidenceclaim_invocation_skill/SKILL.md),
  [sync_edge_segmentmodel_to_speakerbasis_invocation_skill](edges/sync_edge_segmentmodel_to_speakerbasis_invocation_skill/SKILL.md),
  [sync_edge_segmentmodel_to_evidenceclaim_invocation_skill](edges/sync_edge_segmentmodel_to_evidenceclaim_invocation_skill/SKILL.md),
  [sync_edge_speakerbasis_to_evidenceclaim_invocation_skill](edges/sync_edge_speakerbasis_to_evidenceclaim_invocation_skill/SKILL.md)
- nextSkill: none
- nextInput: none

_Provenance links (identity/producedBy/usesSkill) are written as PLAIN TEXT, not Markdown links, per the
vault convention — they would otherwise dangle out of the package at deploy time. Member and edge-caller
links are in-package Markdown links that resolve within the sealed composite._
