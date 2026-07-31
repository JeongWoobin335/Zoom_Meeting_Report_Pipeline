---
name: bot_join_and_capture
description: "Capture ONE live meeting through the presence-based BOT arm — during the meeting, against a run somebody already opened. Drive one collection attempt through its policy-gated state machine (refusal distinguished from failure), join the live meeting as a VISIBLE participant bot that clears posture/entitlement/disclosure before building and verifies the raw-data grant actually populated, read known-admissible per-participant raw audio/video/shared-screen across the meeting's lifecycle while writing a live held/missed record, then hand that capture on as ONE normalized, provenance-preserving form. Use at meeting time, after the credential-and-access foundation exists (credential_access_foundation, 통합 스킬 1) and after meeting_open_and_invite (통합 스킬 2a) has opened and invited the run — this composite is ENTERED BY RESUME against that already-open run, possibly days later, by a process sharing no continuity with the one that opened it. It is the during-the-meeting half of the pipeline; it consumes the minted run id and its durable record as INPUT, writes nothing at run grain, mints nothing, and ends at the TRANSCRIPT ARTIFACT's door — no transcript is modeled, no judgment made, no report generated, no consent policy settled. The cloud-recording and RTMS arms are alternative arms and are deliberately NOT bundled here. Runs 3 member skills UNCHANGED as one deterministic single-context orchestration of two sync finalize-then-read edge invocations: collection state machine -> in-meeting bot client -> content collection."
---

# bot_join_and_capture

One reusable interface over the **during-the-meeting** half of the Zoom meeting-AI report pipeline: it
turns an already-opened run plus a live meeting into **collected content that is admissible and
provable**. It runs as one deterministic, single-context orchestration of two synchronous
finalize-then-read handoffs across three member skills, each invoked UNCHANGED.

**This composite is entered by RESUME, and that is its most load-bearing fact.** The run was opened —
possibly days earlier — by the sibling composite `meeting_open_and_invite` (통합 스킬 2a), and this
composite is invoked at meeting time against that already-open run, by a process **sharing no continuity
with the one that opened it**. The state machine proves *"no path reaches a source without passing
policy"* **by in-degree** — arithmetic over every in-edge, not a consent sentence — and its own step 5
names the **resume path** as the single edge that **voids** that proof. So the composite's entry
condition is exactly the guarantee's one named failure mode, and **guarantee 1 exists to repair it**:
reading the machine's **FINALIZED** policy-cleared standing, before the bot client's step 5 admission and
step 6 raw-data grant, is precisely what restores what the resume entry would otherwise void. A partially
enumerated in-degree proves nothing, and **position after member 1 is not satisfaction** — only the direct
read of the finalized report discharges it. Everything downstream inherits the policy gate **only
because** that read happens before the arm runs.

The order is not a preference; it is forced, and each position earns its place:

- **The state machine goes first** because it is the only member that can make the attempt *policy-gated*
  and *terminal-state-explicit*. It is source-neutral by design — no state names a source; the source is
  a **field** of the attempt — which is what lets one machine drive the bot arm without forking it.
- **The bot client is the arm itself**, and it is admitted for what it refuses as much as for what it
  does: stop before building if the posture is unknown; refuse the wrong-class credential; **verify the
  raw-data grant produced non-empty callbacks** rather than infer it from admission, since an admitted bot
  with no grant receives lifecycle events while every modality is silent. It writes what held and what was
  missed **while capture runs**, because the meeting cannot be re-asked.
- **Content collection goes last** because the capture must cross out of the arm's own shape — *a form
  that fits its source always looks correct* — into one normalized form whose provenance records the arm
  it came from, before flattening destroys the evidence.

This is the **during**-the-meeting half; the **before** half — scheduling, minting the run, and inviting
the named people — is the separate composite `meeting_open_and_invite`, with a different clock, a
different failure mode, and a different credential. The **cloud-recording** and **RTMS** arms are
**parallel ALTERNATIVE arms to the bot arm, not steps of it**, and are deliberately not bundled here;
presence has a cost, and this composite is the case where that cost has been decided worth paying. The
composite ends at the **transcript artifact's door**, never at a report.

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

**This skill is a MODULE and these are its parameters.** `/bot_join_and_capture` is already the call —
nothing further is needed to invoke it, and *"이 스킬을 실행해주세요"* is not a parameter. Values may be
supplied in the same line as the call, or left out.

> **THE RULE, and it is the whole reason this list exists: A VALUE SUPPLIED IS NOT ASKED FOR AGAIN.**
> Take it, say which parameter you took it as, and move on. Ask ONLY for what was not supplied. Never
> re-ask for something already given, and never default something that was not.

| parameter | standing | what it is |
|---|---|---|
| the bot's display name | **BLOCKING — and see below** | the name this bot appears under in the participant list |
| the run to resume | **BLOCKING** | the run `meeting_open_and_invite` (통합 스킬 2a) opened. The join URL and passcode are READ from its durable record, never asked for |
| a join URL and passcode directly | alternative | joins without a run record. Then nothing about this capture is bound to a run |
| a capture time limit | optional | ends the capture after so many minutes. Absent, the capture ends when the meeting does |
| the capture directory | optional | where the `.wav` and `result.json` land. Defaults inside this skill's own folder |

### The display name is the one parameter that may NEVER be defaulted

**It is the entire consent basis toward the other participants.** They consent — or object — to what they
can see in the participant list, and that is this string and nothing else. A default here would put a name
of this system's choosing in front of people who never agreed to it.

**So: supplied, it is used as given and not second-guessed. Absent, it is ASKED — and the run does not
proceed until it is answered.** There is no fallback, no "recording bot", no derived name.

## Interface

- **Input**:
  - **The opened run** — the minted run id, its durable resumable per-run record (carrying an attempt
    that is already somewhere), and the meeting reference — from `meeting_open_and_invite` (통합 스킬 2a).
    Entry is by **resume** against that run.
  - **The credential-and-access foundation** established by `credential_access_foundation` (통합 스킬 1),
    supplying the **Meeting SDK key/secret and the signature at call time — runtime-injected, never
    embedded** (not the S2S REST token, which fails the join in a way that mimics a bug). There is no
    credential step inside this composite.
  - **The bot-arm posture** — raw-data / local-recording entitlement plausible, host/account recording
    policy **known**, consent disclosure **arranged**. The arm choice itself is fixed at the composite's
    front door.
  - Environmental: the bound runRoot.
- **Outcome**: one live meeting turned into collected content, admissibly and provably — **one collection
  attempt driven to a terminal state** with the policy/consent gate **provably cleared before any source
  is touched** and refusal distinguished from failure; **a visible participant bot** reading
  known-admissible per-participant raw media across the meeting's lifecycle with a **live held/missed
  record**; and **that media crossed into ONE normalized, provenance-preserving form** — normalized
  content plus meeting reference · source type · collection time · consent reference · downstream artifact
  target, the arm absent from the meaning and present in the record — handed to the **transcript
  artifact, never to a report**. It **writes nothing at run grain and mints nothing**; widening a terminal
  into a run halt happens outside this clock, to the run, by the controller reading the terminal this
  composite returns.

## Members (invoked UNCHANGED, in dependency order)

All three are code-free concept/governance skills, called as-is; none was modified and none was given a
sync or async parameter.

1. [ZOOM_COLLECTION_WORKFLOW_STATE_MACHINE](../ZOOM_COLLECTION_WORKFLOW_STATE_MACHINE/SKILL.md) — the
   type that governs ONE collection attempt: what states exist, which moves are legal, that **no path
   reaches a source without passing the policy state** (proved by in-degree, not by intent, with the
   **resume path** specifically checked), and that a **refusal** and a **failure** are different
   terminals. Source-neutral: the source is a field of the attempt, never a state. It does not perform
   collection, does not hold the attempt's state, and does not generate a report.
2. [ZOOM_MEETING_BOT_CLIENT](../ZOOM_MEETING_BOT_CLIENT/SKILL.md) — the arm: join as a **visible
   participant** and read raw per-participant media from inside. Clears posture/entitlement/**disclosure
   first**, refuses the wrong-class credential, and **verifies the raw-data grant produced non-empty
   callbacks**. Reads media across the meeting's lifecycle, treating reconnects and partials as gaps to
   record, and writes the held/missed record **live**. Its own terminus is step 10: hand off as a SOURCE
   ARM; do not generate reports, model transcripts, or settle consent policy.
3. [ZOOM_MEETING_CONTENT_COLLECTION](../ZOOM_MEETING_CONTENT_COLLECTION/SKILL.md) — the crossing:
   establish the destination's demand backwards, commit the one form and its **five provenance slots**
   while still **arm-blind**, record `source type` *before* flattening destroys the evidence, prove the
   flattening from both sides (the arm must not leak into the meaning; it must not vanish from the
   record), and hand the result to the **transcript artifact** rather than directly generating reports.

## Body

Deterministic, single owning context (`bot_join_and_capture_chain_context`, whose `contextLifetime` is
**the whole meeting, by design** — it opens at the resume entry and closes when the captured content is
handed on, which is exactly this composite's own clock); two ordered sync finalize-then-read edge
invocations; no branches, no conditionals, no loops, no async fan-out, no wait-for-all join. Each step
calls a generated edge invocation skill that invokes the producer UNCHANGED, finalizes and reads its
output, and only then lets the consumer proceed. The topology is a **pure linear chain with no chord**:

1. [sync_edge_statemachine_to_botclient_invocation_skill](edges/sync_edge_statemachine_to_botclient_invocation_skill/SKILL.md)
   — 1 → 2 (chain, adjacent). **The single invocation point of member 1.** Payload: (a) the policy-cleared
   standing to touch a source, proved **by in-degree** with the resume path specifically checked; (b) the
   attempt's `source` **FIELD** carrying this run's arm value; (c) the refusal-≠-failure terminal
   vocabulary. It reads member 1's **FINALIZED** HOLDS-or-named-break report and only then **invokes
   member 2**, so that read lands **before** member 2's step 5 admission and step 6 raw-data grant — the
   first moves in this composite that touch a source. **Member 2's long-lived invocation begins here.**
2. [sync_edge_botclient_to_collection_invocation_skill](edges/sync_edge_botclient_to_collection_invocation_skill/SKILL.md)
   — 2 → 3 (chain, adjacent). **Continues the SAME single invocation of member 2 — it does not restart
   it.** It reads member 2's **FINALIZED step-10 SOURCE ARM hand-off** — capture ended, held/missed record
   closed, consent reference written, media normalized per participant — filling **4 of the consumer's 5**
   provenance slots, and only then **invokes member 3**.

Obligations the orchestration must not flatten: **guarantee 1 is the sole load-bearer of the policy gate
for the whole composite**, and it is discharged by the direct read of a FINALIZED output, never by
sequence position. **Guarantee 2's payload is LIVE-ACCUMULATED**, so *finalized* means **step 10 and
nothing earlier** — not at first frames, not when the arm is identifiable, not when the meeting is merely
under way; a mid-flight read would admit a **partial arm** the consumer has no state for (its step 4
admits once, no incremental path), and the damage would be **silent and unrepairable** because the
consumer's step 6 flatten destroys the evidence — provenance built on a not-yet-closed held/missed record
would falsely assert that nothing was missed. No streaming contract exists to relax it. The boundary
between the two callers falls **inside member 2's live invocation**, not at a file handoff, so the
live-accumulated payload **never crosses a context boundary** and no cross-context retention obligation is
created. Member 3's arm-blind Phase I does **not** begin early; edge 2's step-4 attachment point is an
**intra-member** fact, never a scheduling licence and never a fork. Members 1, 2 and 3 are each invoked
exactly once. Async is skipped as a **verified structural fact** — the total order leaves no antichain of
size > 1, so no parallel group; max in-degree is 1, so no wait-for-all join and the question has no
subject. The `statemachine -> collection` chord was tested and **rejected** on three independent grounds:
it is a settled non-edge, not a missing step.

## Execution layer

Runtime code lives in `core/` — added to this sealed composite folder by the caller AFTERWARD — and is
COMPLETE: it builds the Web Meeting SDK join config from the Meeting SDK signature, puts a visible
participant bot into the live meeting, records the meeting audio **from both the output loopback and the
local microphone, mixed into one wav**, detects meeting end, and lands the capture. It REUSES
`credential_access_foundation` (통합 스킬 1) for the Meeting SDK signature when that
skill is present, falling back to a self-contained copy when it is not; no secret is embedded — all are
runtime-injected. This `core/` code **IS present** and is exactly what runs at invocation; the three
member skills remain deliberately code-free concept/governance skills.

The runtime runs a **preflight**: if `ZOOM_MEETING_SDK_KEY` / `ZOOM_MEETING_SDK_SECRET` are missing it
**STOPS with a clear "missing X" message rather than proceeding**, and joins nothing. Note the credential
class specifically — **a Server-to-Server OAuth / REST token does NOT authenticate a join**; the OAuth
credentials belong to `meeting_open_and_invite` (통합 스킬 2a), not here.

### Files

```
bot_join_and_capture/
├── SKILL.md
├── requirements.txt          # stdlib for the join page; playwright + PyAudioWPatch for the session runner
└── core/
    ├── __init__.py
    ├── preflight.py          # RUN THIS FIRST: what this stage needs, present or absent —
    │                         #   including BOTH audio sides, probed before the meeting
    ├── creds.py              # custody: Meeting SDK key/secret ONLY (env at call time)
    ├── bot_join.py           # Web Meeting SDK join config + self-contained browser join page
    ├── capture.py            # capture plan (output loopback + microphone; no container) for 통합 스킬 3
    ├── session.py            # BACKGROUND session runner — the real capture deliverable
    │                         #   (mixes loopback + mic into ONE wav; names either side's absence)
    └── run.py                # write the join page + capture plan, with a RUNTIME PREFLIGHT-STOP
```

### Usage

**Run the preflight FIRST — before the join page, and before the session runner.** It prints, in
one pass, what this stage receives and from whom, what it produces and who reads it next, and EVERY
required input present or absent, each with what it is and what breaks without it. The absent ones
additionally say how to supply them — the operator can give a value in chat or name a file that
holds it, and each row names the flag or environment variable that carries it. It **reports only**:
it joins nothing, records nothing, writes no join page and stores no credential, and it never
prints a secret value.

```bash
python -m core.preflight                                    # nothing supplied yet: the full ask
python -m core.preflight --resume <run id> --name "<bot name>"   # entered by resume, the normal way
python -m core.preflight --join "<url>" --passcode <pc> --name "<bot name>"
```

Two things it does that matter at this stage specifically:

- **It probes BOTH audio sides** — the output loopback (everyone else) and the microphone (the
  operator's own voice) — and reports the device, rate and level of each. A run whose microphone
  silently failed and a run where the operator said nothing produce identical audio, so a missing
  mic is invisible afterwards. This is the moment it is still fixable.
- **It does NOT answer the display-name question for you.** That row is marked `MUST ASK` and stays
  absent until `--name` carries the operator's own answer; `$BOT_DISPLAY_NAME` is not an answer.
  The requirement below is unchanged.

Exit code `0` means every blocking item is present; `2` means at least one is absent and the last
lines name which. On the two audio rows, "blocking" means blocking a COMPLETE recording — the
session runner refuses only when NEITHER side opens, and otherwise records what it has and names
the gap in `result.json`.

Secrets are injected at run time, never embedded:

```bash
export ZOOM_MEETING_SDK_KEY=...  ZOOM_MEETING_SDK_SECRET=...   # bot join (Meeting SDK app)
export MEETING_CAPTURE_DIR=...                                 # where the .wav + result.json land
```

```bash
# write the join page for an existing meeting (creates nothing):
python -m core.run --join "https://us06web.zoom.us/j/86882727305?pwd=..." --passcode 1dYHfw --name "이름"
```

**Before joining, the invoking agent MUST ASK the user what display name the bot should appear as in the
participant list — do not silently use the default.** Pass the answer via `--name "이름"` (or persist a
default with `setx BOT_DISPLAY_NAME "이름"`). Only fall back to `report_bot` if the user explicitly
declines to choose.

### Background session runner (recommended — produces the real audio deliverable)

`core.run` only WRITES the join page; keeping the bot in and recording is then manual. The
**background session runner** does the whole capture as one self-contained task — no tab babysitting:

```bash
pip install -r requirements.txt  &&  playwright install chromium   # once, on this machine
python -m core.session --check              # deps + creds + BOTH audio sides (loopback AND mic)
# launch in the BACKGROUND (meeting-end = task completion):
python -m core.session --join "<url>" --passcode <pc> --name "<bot name>"
```

It joins via a Playwright-driven browser, auto-accepts the recording-consent prompt (the operator
consents by launching it — notify other participants), records the meeting audio from **BOTH sides —
WASAPI output loopback (the remote participants) MIXED with the default input device (the operator's own
voice, which is never played back locally and so never reaches the loopback)** — detects meeting end, then
writes `<MEETING_CAPTURE_DIR>/<number>/meeting_audio.wav` +
`result.json` and exits. Launch it ONCE as a background task (`run_in_background`) and **wait for its
completion notification — do NOT poll it with extra tasks**; meeting-end = process exit = you are
notified, then you read `result.json` and hand the `.wav` to the transcription stage (통합 스킬 3). Either
audio side may be absent: the capture continues on whichever opened and `result.json` carries the named
gap (`microphone_absent`, `loopback_absent`, `*_silent`, …) plus the devices, rates and per-source levels
actually mixed — that record, not a message, is where a missing local voice is stated. This
is a SCRIPT stage, so its worker is a deterministic background PROCESS (not an LLM agent); the
orchestrator only dispatches it and awaits completion. Run HEADED (default) — headless Chromium audio
may not reach the system loopback. Requires the `requirements.txt` extras.

**Entry condition.** This composite is entered by RESUME against a run opened earlier — possibly days
earlier — by `meeting_open_and_invite` (통합 스킬 2a). It creates nothing, schedules nothing, invites
nobody, and writes nothing at run grain.

## Reporting

**Tell the operator only what they must DECIDE and what is BLOCKED. Everything else goes to the run
record.** Do not narrate internal reasoning, do not explain checks that passed, do not justify what was
not done, and do not speculate about the material's nature. A verdict nobody asked for is noise, and it
buries the one line that mattered.

**TWO CARVE-OUTS. The rule above does not suppress either of them.**

- **THE FLOW IS REPORTED — every run, in a few lines, BEFORE the work.** What this stage receives and
  from which skill (two or three lines), what it produces and which skill reads it next (one or two).
  `core/preflight.py` prints exactly those lines under *WHAT THIS STAGE RECEIVES, AND FROM WHERE* and
  *WHAT THIS STAGE PRODUCES, AND WHO READS IT NEXT* — **pass them on.** They are neither a decision nor
  a block, and they are **not** narration about internal reasoning: they are the **orientation the
  operator needs in order to act**, and an operator who cannot see that this stage resumes from
  `meeting_open_and_invite`'s record and hands its wav to `transcribe_captured_audio` cannot judge what
  any later line means. Keep it short — this is not a licence to recite the rest of the preflight.
- **NAME SKILLS BY THEIR SKILL NAME when speaking to the operator** — `bot_join_and_capture`,
  `meeting_open_and_invite`, `transcribe_captured_audio`, `credential_access_foundation`, … That name is
  the thing they will actually type. **The `통합 스킬 N` numbers throughout this file are internal
  shorthand between the builder and the vault; they mean nothing to someone receiving this pipeline**,
  and they appear nowhere the person can act on. A number may follow a name in parentheses where it
  genuinely helps — `bot_join_and_capture (통합 스킬 2b)` — but **a bare number must never appear
  alone**: "통합 2b" names nothing.

Concretely, for this composite:

- **DECIDE** — the bot's display name (ask before joining), and any choice the operator must make because
  the run cannot continue without it.
- **BLOCKED** — the preflight STOP on a missing/wrong-class Meeting SDK credential; a join that failed or
  timed out; a capture with no audio source at all. Say what is blocked and stop.
- **Run record** — everything else: the terminal state reached, the held/missed record, which devices were
  mixed at which rates, per-source levels, and every named capture gap (`microphone_absent`,
  `loopback_absent`, `*_silent`, `mix_clipped`, …). These are written to `result.json` beside the `.wav`
  and read by the transcription stage; they are not narrated. A gap in the record is not a caveat to
  recite — it is a fact the next stage consumes.

## Links

- identity -> COMPOSITE
- producedBy -> composite_sealing_skill
- usesSkill -> composite_sealing_skill
- compositeEntity -> bot_join_and_capture_composite.md
- workflow -> bot_join_and_capture_workflow.md
- members ->
  [ZOOM_COLLECTION_WORKFLOW_STATE_MACHINE](../ZOOM_COLLECTION_WORKFLOW_STATE_MACHINE/SKILL.md),
  [ZOOM_MEETING_BOT_CLIENT](../ZOOM_MEETING_BOT_CLIENT/SKILL.md),
  [ZOOM_MEETING_CONTENT_COLLECTION](../ZOOM_MEETING_CONTENT_COLLECTION/SKILL.md)
- edges ->
  [sync_edge_statemachine_to_botclient_invocation_skill](edges/sync_edge_statemachine_to_botclient_invocation_skill/SKILL.md),
  [sync_edge_botclient_to_collection_invocation_skill](edges/sync_edge_botclient_to_collection_invocation_skill/SKILL.md)
- nextSkill: none
- nextInput: none

_Provenance links (identity/producedBy/usesSkill) are written as PLAIN TEXT, not Markdown links, per the
vault convention — they would otherwise dangle out of the package at deploy time. Member and edge-caller
links are in-package Markdown links that resolve within the sealed composite._
