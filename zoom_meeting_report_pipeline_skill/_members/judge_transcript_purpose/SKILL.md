---
name: judge_transcript_purpose
description: "Read ONE sealed transcript artifact and settle what kind of output this material should become — and which sections that kind requires — emitting the judgment as a SEPARATE document that stands ON the transcript without standing ABOVE it. Ask the subject question FIRST and one-way (a record of the body's ACTS, or of what was SAID); put each candidate kind through its OWN gate so a kind can be refused on the material's merits; select one kind from the classifier's six declared purposes or decline by one of four separately named causes, marking any unroutable purpose with a reason that has content; read the required sections as a MENU from the destination's own field set where one exists and from the record standard's prescribed acts where it does not; mark every ungroundable required field BEFORE emission, the only moment the question is answerable; carry the four absences in a form able to say them at three states, not two; pass every assertion through a rule that could have refused it and record each refusal against the clause it failed; and declare the standing — official of nothing, defeater is standing, not accuracy. Use AFTER the transcript artifact is sealed (transcribe_captured_audio, 통합 스킬 3) and BEFORE any report content is written (통합 스킬 5). It does not collect, join, transcribe, compose, fill a schema, review, approve, release or deliver; it does not raise the transcript's ceiling; and it must not summarize a speaker's remarks. Runs 7 member skills UNCHANGED, each exactly once, as one deterministic SINGLE-CONTEXT orchestration over a PARTIAL order — 10 sync finalize-then-read edge invocations plus 2 async callers, 3 concurrency lanes, ONE fan-out, and TWO NESTED wait-for-all barriers expressed as slot ledgers (J1 over 3, J2 over 4 and not narrowable), closing on a barrier-free tail governed by a static designation. This composite has NO core/ and none will be enclosed."
---

# judge_transcript_purpose

One reusable interface over 통합 스킬 4 of the Zoom meeting-AI report pipeline: it takes **the sealed
transcript artifact and its stated evidentiary ceiling** and settles **what kind of output this material
should become, and which sections that kind requires** — emitting that judgment as **one separate document
that travels alongside the transcript** to report composition. It runs as one deterministic, single-context
orchestration of **12 generated edge invocation callers** — 10 synchronous finalize-then-read handoffs and
2 asynchronous callers — across **7 member skills, each invoked UNCHANGED and exactly once**.

**This is a PARTIAL ORDER, not a chain, and the seal says so rather than smoothing it over.** Largest
antichain **3** — `{MEETING_MINUTES_RECORD, EDUCATION_MATERIAL_SCHEMA, DEVELOPMENT_DRAFT_SCHEMA}`, the
**unique** maximum, which here **is** exactly **Kahn level 0** — **3 of the `C(7,2) = 21` member pairs
incomparable**, **3 lanes**, and exactly **`3! = 6` valid linear extensions. Reading it as a linear chain
would be wrong.**

**And it is not a repeat of the vault's first partial order.** `transcribe_captured_audio` had **two**
fan-out points and **every** in-degree-≥2 node of it was join-BEHAVED, so an open ledger covered its whole
length. This composite has **ONE fan-out**, **TWO NESTED barriers**, and a **BARRIER-FREE TAIL** — and it is
the **first composite in this vault in which a join-BEHAVED verdict and a join-SHAPED-ONLY verdict coexist.**

The structure is read off the members' own dependencies, and each position earns its place:

- **Three sources open together, because nothing ever ordered them against each other.** The record
  standard, the education schema and the development schema are each fed only by the boundary transcript.
  That is fan-out **F0**, a fan-out *by absence* — and the composite's **only** one.
- **The decision waits for ALL THREE destinations.** The confirm test *"has to be run against the
  **destination**"*, and there are three. Selecting a purpose against a destination whose own gate had not
  yet fired is a plausible misclassification, indistinguishable from a correct one. That is barrier **J1**.
- **The field walk waits for ALL FOUR payloads.** Three menus plus one decision — the record standard's
  prescribed-acts inventory, the ten-field form, the twelve-field form, and the decision saying **which** of
  them is being walked or that there is none. That is barrier **J2**, and it is not narrowable.
- **The tail has no barrier and gets none.** The container's two producers are **comparable**, so a
  wait-for-both would be **vacuous**. It is governed by a **static designation** instead — and that makes it
  the composite's **least** severable region, not its most.

## Write no throwaway script

**THIS COMPOSITE HAS NO `core/`, AND NONE IS TO BE CREATED.** Its own sealed text says so.
The rule below is therefore not about running anything — there is nothing here to run — but about the
habit of reaching for a script when a file needs reading.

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

## What this stage takes — say it before you start

> **State these to the operator in a few lines BEFORE doing any of the work below, then proceed.** A
> fresh recipient invoking this stage cannot see what it needs from them or where its inputs come
> from; the operator who built the pipeline has it all already and never walks that path. This is the
> *what you must DECIDE and what is BLOCKED* of **Reporting** below, arriving up front instead of
> after a run that produced nothing — **not a licence to narrate.** Saying it reads nothing, changes
> nothing, and decides nothing. **Reporting** also makes the **Takes** and **Produces** lines below a
> required part of every run: the rule lives there, the lines live here.

- **Takes** ONE sealed transcript artifact from `transcribe_captured_audio` (통합 스킬 3), with its stated
  evidentiary ceiling — the
  `.json` artifact, **not** the lossy `.md`. It is the only material this stage reads.
- **Produces** ONE judgment document beside that artifact — the selected kind, the sections that kind
  requires, and every ungroundable field marked **before** emission. `compose_report_content` (통합 스킬 5) reads it next.
- **Needs from you.** Name each item **whether it is in hand or not**, with what depends on it; for
  the ones that are absent, say where the value comes from — the operator may answer in chat, or name
  a file that holds it.
  - **the sealed transcript artifact's path — BLOCKING.** Without it there is nothing to judge.
  - **the decisions this stage may not assume — `needs_user_choice`, and any of the four separately
    named declines.** Each is a BLOCK and each is the operator's to settle; answering it is what
    unblocks the run. Put it to them with everything the choice requires. Optional, in the sense that
    one may never fire — but if one fires, nothing proceeds until it is answered.

## Reporting

> **Tell the operator only what they must DECIDE and what is BLOCKED. Everything else belongs in the
> JUDGMENT DOCUMENT this composite emits.** Do not narrate internal reasoning, do not explain checks that
> passed, do not justify what was not done, and do not volunteer a judgement that belongs to another stage.
> **A verdict nobody asked for is noise, and it buries the one line that mattered.**

**THIS COMPOSITE HAS NO `core/` AND WRITES NO RECORD FILE. The judgment document is its only output, and
none other is to be created.** Do not author a run record, a summary, or a log to hold what this section
tells you not to say — an invented file is not restraint, it is the same narration written somewhere
nobody asked for, and unlike the console it stays on disk. Not saying a thing means not saying it.

- **THE FLOW IS REPORTED — every run, in a few lines, BEFORE the work.** What this stage receives and
  **from which skill**, and what it produces and **which skill reads it next**: two or three lines on what
  comes in, one or two on what goes out. This is **orientation the operator needs in order to act, not
  narration about internal reasoning** — it is not caught by *only what they must DECIDE and what is
  BLOCKED*, and it is not something to classify as neither and drop. It is exactly the **Takes** and
  **Produces** lines of *What this stage takes — say it before you start* above; **say those and stop.**
  Not a licence to recite that section, and no re-admission of anything else this rule excludes.
- **When speaking to the operator, name skills by their SKILL NAME** — `transcribe_captured_audio`,
  `judge_transcript_purpose`, `compose_report_content`, `format_and_render_report`, and so on. **The
  `통합 스킬 N` numbers throughout this file are internal shorthand between the builder and the vault; they
  mean nothing to someone receiving this pipeline** and appear nowhere the person can act on — the thing
  they will actually type is the name. A number may follow a name in parentheses where it genuinely helps
  — `transcribe_captured_audio` (통합 스킬 3) — but **it must never appear alone.**
- **The judgment document IS where this composite speaks.** Every refusal recorded against the clause it
  failed, every unroutable mark with its reason, every ungroundable field named before emission, every open
  question left open — all of it is **written into the document**, which is what 통합 스킬 5 reads. *"The
  only evidence this composite ever ran is the refusals it wrote down"* — **wrote down, not said aloud.**
- **A passed check needs no sentence.** A gate that chose rather than blocked, a ledger that completed, a
  required field that grounded, a route that was not applicable — **none of it is reported to the
  operator**.
- **A DECLINE is reported, and `needs_user_choice` most of all** — the decline is a BLOCK, and that one is
  a decision only the operator can make. Report which of the four separately named causes fired and what
  would unblock it, with everything the choice requires. The reason with content still goes into the
  document.
- **Nothing else is reported.** Not the lanes, not the two barriers, not which caller invoked the consumer,
  not which of the six linear extensions ran, not what this composite declined to invent, and not the
  standing declaration — the document declares its own standing.

## Interface

- **Input**:
  - **The sealed transcript artifact and its stated evidentiary ceiling**, handed over by
    `transcribe_captured_audio` (통합 스킬 3), which ends at the
    closed artifact. Read by the **three in-degree-0 members**. **It is a boundary input, not an edge: no
    caller was generated for it, and no caller may reach outside the composite for it.**
  - **`OUTPUT_PURPOSE_CLASSIFICATION`'s declared `ctx_`**, whose producer is not a member — likewise a
    boundary input with no caller.
  - **The credential-and-access foundation** established by
    `credential_access_foundation` (통합 스킬 1) — credentials
    **runtime-injected, never embedded**. There is **no credential step inside this composite**, because
    there is nothing to authenticate.
  - **NO `core/` VALUES.** Nothing is enclosed after sealing. See *Execution layer* below.
  - Environmental: the bound **runRoot**. (Not an argument to the composite's logic.)
- **Outcome**: **ONE judgment document — a separate `.md` standing ON the transcript without standing ABOVE
  it** — travelling alongside the transcript to 통합 스킬 5:
  - the **subject question asked FIRST and treated as one-way** — a record of the body's **acts**, or of
    what was **said**; *"ask this late and the honest outcome is rebuild, not revise"*;
  - **each candidate kind put through its OWN gate**, so a kind can be refused **on the material's merits**
    by the member that owns it — now including `meeting_minutes`;
  - **one kind selected from the six declared purposes — or an honest decline** by one of **four separately
    named** causes, never a flattened boolean, with any unroutable purpose **marked unroutable with a reason
    that has content**;
  - **which sections that kind requires**, read as a **MENU** — from the destination's own field set where
    one exists, and from the record standard's prescribed acts where it does not;
  - **every required field that cannot be grounded marked ungroundable BEFORE emission** — the only moment
    the question is answerable, because *"after emission an invented value and a derived value are the same
    string"*;
  - **a form able to say the four absences**, each distinguishable from the state it would collapse into —
    **three states, not two**;
  - **every assertion passed through a rule that could have refused it**, with **every refusal recorded
    against the clause it failed**;
  - all of it in a **declared container** that types its own contents, marks its open questions open,
    **cannot represent a status nothing has established** (`review_status` is never widened to `approved`),
    and is resolvable *"by reading this file only"*;
  - and a **declared standing — official of nothing**, whose **defeater is standing, not accuracy**, so a
    flawless emission has exactly the standing of a sloppy one.
  - **Nothing is collected. No report content is written. No shape is filled, no `rpt_` minted, no version
    frozen, nothing reviewed, approved, released or delivered. The transcript's ceiling is not raised, and
    no speaker's remarks are summarized.**

## Members (invoked UNCHANGED, exactly once each, in dependency order)

All seven are code-free concept/governance skills, called as-is; none was modified and none was given a
sync or async parameter. Lane is a **dispatch and ordering unit, not a visibility boundary**.

1. [MEETING_MINUTES_RECORD](../MEETING_MINUTES_RECORD/SKILL.md) — *Lane 1, source (in-degree 0), opens
   **F0**; out-degree 2.* The **subject question**, asked **first** and **one-way**: a record of the body's
   **acts**, or of what was **said**. Carries the prescribed-acts inventory, the prohibition list **welded
   to its ground**, and the fixity fact *"no writer can produce approved minutes."* Its middle prohibition —
   *do not summarize a speaker's remarks* — names the act a transcript-fed system performs by default,
   *"fluently and without any visible error"*, and the error is **invisible to quality review**.
2. [EDUCATION_MATERIAL_SCHEMA](../EDUCATION_MATERIAL_SCHEMA/SKILL.md) — *Lane 2, entire lane, source
   (in-degree 0), opens **F0**; out-degree 2.* Its **choose/block gate naming which clause fired**, plus the
   **ten-field menu** and the grounding rule that sends a claim with empty `evidence_unit_ids` to
   `unsupported_claims` — *"not warned"*.
3. [DEVELOPMENT_DRAFT_SCHEMA](../DEVELOPMENT_DRAFT_SCHEMA/SKILL.md) — *Lane 3, entire lane, source
   (in-degree 0), opens **F0**; out-degree 2.* Its gate verdict with the clause that fired, the **twelve-
   field menu**, the **STATED-vs-IMPLIED boundary**, and the `open_questions` routing rule marking in
   advance which fields may honestly stay unresolved.
4. [OUTPUT_PURPOSE_CLASSIFICATION](../OUTPUT_PURPOSE_CLASSIFICATION/SKILL.md) — *Lane 1, **barrier J1**,
   3-slot ledger.* **The decision, and only the decision** — one selected purpose from the **six** with its
   confidence and evidence list and, where its destination is `none`, the **unroutable mark with a
   reason**; or **which of the four separately named declines fired**, including `needs_user_choice`.
5. [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md) — *Lane 1, **barrier
   J2**, 4-slot ledger; out-degree 2.* The **pre-emission ungroundable-field hunt** (step 6), which by its
   own statement **cannot be moved later**; the four-pair **expressive-power** test — *three states, not
   two*; and the standing declaration, ***official of nothing***.
6. [AI_MEETING_JUDGMENT_POLICY](../AI_MEETING_JUDGMENT_POLICY/SKILL.md) — *Lane 1, no barrier; consumer has
   in-degree 1.* The **PASS gate**: every claim must trace to a clause **that could have refused it** —
   *"a clause that could not have refused anything did not pass the claim, it merely accompanied it."*
   Report-versus-determine, and the confidence separation.
7. [AI_MEETING_JUDGMENT_SET_SCHEMA](../AI_MEETING_JUDGMENT_SET_SCHEMA/SKILL.md) — *Lane 1, **JOIN-SHAPED
   ONLY — NO barrier, NO J3**; sink (out-degree 0).* The declared container: `review_status` never widened
   from the emitter's three to the consumer's four (*"a judgment cannot arrive `approved` when nothing has
   approved it — a well-formed lie produced by a schema being helpful"*), `dropped_claims[]` typed to carry
   **the clause**, `evidence_refs` resolving to real units, `inference_level` on its own axis, and
   `policy.policy_version` stamped.

## Body

Deterministic, **one owning context** — `judge_transcript_purpose_partial_order_context`, whose
`contextLifetime` opens at **F0** (the sealed transcript is read) and closes when
`AI_MEETING_JUDGMENT_SET_SCHEMA` has been invoked by the E10 caller and the judgment document is written —
owning **all 12 callers, BOTH join ledgers, AND the barrier-free tail**, with a `contextConcurrencyCeiling`
of **3**. **One context is NOT serialization**: dispatch lives in the step-0 caller *inside* it, so the
permitted width 3 remains available. **Contexts do not create concurrency — incomparability does.** No
conditionals, no loops: each member's own internal gates are that member's procedure, and each of the 7 is
invoked **exactly once**.

**The ordering is a PARTIAL order and the linear extension is not unique.** Kahn ready-set sizes are
`3, 1, 1, 1, 1` — a triple at iteration 1, a singleton at 4 of 5. What is determined is: which 12 callers
run (each once); which members are invoked and how often (**7 of 7, once each**, by an invoker fixed for
five and fixed **by ledger completion** for `OUTPUT_PURPOSE_CLASSIFICATION` and
`TRANSCRIPT_DERIVED_MINUTES_DRAFT`); what each caller does on discharge (**invoke** ·
**fill-and-stop-unless-complete** · **hand-over-and-stop** · **statically-designated-invoke** — there is no
fourth behaviour and no free choice inside a caller); and — because of the two barriers — **the result,
which is schedule-independent since arrival order is never a trigger.** `deterministic: true` is a property
of the orchestration, not of the interleaving.

**3 lanes** (a minimum chain cover, provably minimal by Dilworth): **Lane 1 `record-standard-and-trunk`**
(5 — a genuine directed path `MMR →E1 CLS →E7 TDMD →E8 POL →E10 JSS`, internally totally ordered, the
spine), **Lane 2 `education-form`** (1 — `EDU`), **Lane 3 `development-form`** (1 — `DEV`). **Exactly ONE
fan-out point — F0 at composite entry**, a fan-out **by absence**: three in-degree-0 sources, nothing ever
ordered them against each other. **No second fan-out, and this was CHECKED rather than assumed:** all four
out-degree-≥2 members (`MMR`, `EDU`, `DEV`, `TDMD`) send **both** out-edges into Lane 1, so **no member
opens a lane after entry — every lane that will ever exist already exists at F0.** Lane 1 is the spine, so
it is never an independently dispatched branch; that, plus the single fan-out, is why there are **2 async
callers and only one of them owns a fan-out at all.**

The callers run inside the one context; step numbers are a reading order over **one** linear extension, and
where a step is free to move it says so:

0. [async_edge_fanout_f0_join_j1_invocation_skill](edges/async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md)
   — **F0 + J1.** Dispatches **all three lanes independently** (none consuming another's output) and
   **opens the J1 ledger with all three slots outstanding** — `J1.a` (E1), `J1.b` (E2), `J1.c` (E3). It
   holds the barrier, **fills no slot**, and **registers Lanes 2 and 3 as STILL OPEN after J1.**
1. [async_edge_join_j2_invocation_skill](edges/async_edge_join_j2_invocation_skill/SKILL.md) — **J2, at
   composite ENTRY, concurrently with caller 0.** Opens the J2 ledger with all four slots outstanding —
   `J2.a` (E4), `J2.b` (E5), `J2.c` (E6), `J2.d` (E7) — holds the second barrier, **fills no slot, and owns
   NO fan-out.** That absence is structural: the composite has exactly one fan-out and F0 opens Lanes 2 and
   3 while neither closes at J1, so the precedent's fan-out↔join pairing is unavailable here. **This
   placement is the whole of the nesting** (below).
2. [sync_edge_record_to_classifier_invocation_skill](edges/sync_edge_record_to_classifier_invocation_skill/SKILL.md)
   — E1 `MMR→CLS`, Lane 1 opens. **Invokes `MEETING_MINUTES_RECORD`**, reads its **finalized** subject
   answer as a **merits-based block on `meeting_minutes`** with the prescribed-acts inventory and the two
   named non-derivable elements, **fills `J1.a`, evaluates the whole ledger, and STOPS unless it completes
   it.**
3. [sync_edge_eduschema_to_classifier_invocation_skill](edges/sync_edge_eduschema_to_classifier_invocation_skill/SKILL.md)
   — E2 `EDU→CLS`, cross-lane **L2→L1**. **Invokes `EDUCATION_MATERIAL_SCHEMA`**, reads the finalized gate
   verdict **naming which clause fired** plus the ten-field menu, **fills `J1.b`, then STOPS unless
   complete.** **FREE anywhere from F0 until J1 completes.**
4. [sync_edge_devschema_to_classifier_invocation_skill](edges/sync_edge_devschema_to_classifier_invocation_skill/SKILL.md)
   — E3 `DEV→CLS`, cross-lane **L3→L1**. **Invokes `DEVELOPMENT_DRAFT_SCHEMA`**, reads the finalized gate
   verdict with its clause, the twelve-field menu and the STATED-vs-IMPLIED boundary, **fills `J1.c`, then
   STOPS unless complete.** **FREE anywhere from F0 until J1 completes.**
5. [sync_edge_record_to_draft_invocation_skill](edges/sync_edge_record_to_draft_invocation_skill/SKILL.md)
   — E4 `MMR→TDMD`, **forward skip past `CLS`**. Reads the **finalized record standard** — the inventory as
   the field set the consumer's step 6 walks for the route with no schema destination, the prohibition list
   welded to its ground, the subject answer, the fixity fact — **fills `J2.a`, then STOPS unless complete.**
   **The longest intra-lane persistence obligation here**: the standard must still be **directly readable**
   four positions later, and the intervening classifier provably cannot carry the inventory forward. **FREE
   after caller 2 until J2 completes — and it MAY discharge BEFORE J1 completes.**
6. [sync_edge_eduschema_to_draft_invocation_skill](edges/sync_edge_eduschema_to_draft_invocation_skill/SKILL.md)
   — E5 `EDU→TDMD`, cross-lane. Reads the **finalized ten-field FORM to be walked** plus the
   empty-`evidence_unit_ids` grounding rule, **fills `J2.b`, then STOPS unless complete.** **Lane 2 CLOSES
   HERE, at its second consumption — not at J1.** **FREE after caller 3 until J2, including before J1.**
7. [sync_edge_devschema_to_draft_invocation_skill](edges/sync_edge_devschema_to_draft_invocation_skill/SKILL.md)
   — E6 `DEV→TDMD`, cross-lane. Reads the **finalized twelve-field FORM to be walked** plus the
   `open_questions` routing rule, **fills `J2.c`, then STOPS unless complete.** **Lane 3 CLOSES HERE.**
   **FREE after caller 4 until J2, including before J1.**

> **Callers 5, 6 and 7 are why the two barriers are NESTED rather than sequential.** All three are
> dischargeable from their own source's finalization, and all three may land in an open J2 ledger while J1
> still has slots outstanding.

▸ **BARRIER J1 — wait-for-all over `{E1, E2, E3}`, 3 slots**, held by caller 0.
`OUTPUT_PURPOSE_CLASSIFICATION` may not begin while **any** slot is outstanding. **Whichever of callers 2,
3 or 4 finds the ledger complete invokes it exactly once, passing all three payloads together. The invoker
is NOT fixed in advance.** **This barrier is real in its strongest available form: 0 of 3 producer pairs are
comparable — the producer set IS the unique maximum antichain and exactly Kahn level 0.** No producer's
finalization tells you anything whatsoever about any other's. **Lanes 2 and 3 are consumed here and DO NOT
CLOSE here.**

8. [sync_edge_classifier_to_draft_invocation_skill](edges/sync_edge_classifier_to_draft_invocation_skill/SKILL.md)
   — E7 `CLS→TDMD`. Reads **the finalized decision, and only the decision**, **fills `J2.d`, then STOPS
   unless complete.** *"The classifier finalizes last among J2's four producers, so its caller may be the
   designated invoker"* is **refused inside this caller by name: producer finalization order is not caller
   discharge order.**

▸ **BARRIER J2 — wait-for-all over ALL FOUR `{E4, E5, E6, E7}`, 4 slots**, held by caller 1.
`TRANSCRIPT_DERIVED_MINUTES_DRAFT` may not begin while **any** of the four is outstanding. **Whichever of
callers 5, 6, 7 or 8 finds the ledger complete invokes it exactly once with all four payloads. The invoker
is NOT fixed in advance. Lanes 2 and 3 close here.**

9. [sync_edge_draft_to_policy_invocation_skill](edges/sync_edge_draft_to_policy_invocation_skill/SKILL.md)
   — E8 `TDMD→POL`, **barrier-free**. Reads the **finalized marked section walk** — which sections and
   fields the material requires for the selected kind, **with every required field marked ungroundable
   BEFORE emission** — and **invokes `AI_MEETING_JUDGMENT_POLICY`** directly. **No ledger; the consumer has
   in-degree 1.** The marks are what let *"No evidence ⇒ dropped, or `open_note` + `needs_review`"* fire
   instead of a value being invented — and **with no `core/` there is no read-back after write, so no later
   check can run at all.**
10. [sync_edge_draft_to_judgmentset_invocation_skill](edges/sync_edge_draft_to_judgmentset_invocation_skill/SKILL.md)
    — E9 `TDMD→JSS`, **forward skip past `POL`** — **discharges and STOPS.** Reads the finalized requirement
    on the **CONTAINER'S EXPRESSIVE POWER, not a value**: the four pairs each sayable **and**
    distinguishable at **three states, not two**; the per-entry standing-on requirement at the grain that
    survives *"lifting one entry out of the document and reading it alone"*; the ungroundable field sites to
    be carried marked open; and the standing declaration. **No ledger, no slot, no barrier — and none may be
    created. E9 is NOT a transitive shortcut of `E8 + E10`:** it constrains what the container must be
    **able to represent**, where E8 + E10 supply what it **carries**; routing it through the policy would
    change its category, not its path length. **FREE anywhere from the `TDMD` invocation until caller 11 —
    but it MUST discharge strictly before caller 11 invokes.**
11. [sync_edge_policy_to_judgmentset_invocation_skill](edges/sync_edge_policy_to_judgmentset_invocation_skill/SKILL.md)
    — E10 `POL→JSS`, **the statically designated invoker**. Reads the **finalized surviving judgments** —
    each with one `category` from the nine, `evidence_refs` resolving to real units, the **claim's**
    `confidence` (never a transcription number), `inference_level` on the other axis, a `review_status` from
    the emitter's **three**; `review_items[]` each with the trigger that fired; `dropped_claims[]` each
    recorded **against the clause it failed**; and `policy.policy_version` — then **invokes
    `AI_MEETING_JUDGMENT_SET_SCHEMA`**, passing both payloads together. **Always. Statically designated. No
    ledger, and none may be created.** **The composite ends here.**

**Barrier accounting: J1(3) + J2(4) + barrier-free(3) = 10.** Callers 2/3/4 feed J1; callers 5/6/7/8 feed
J2; callers 9/10/11 sit under **no** barrier. **The arithmetic does not close if a third barrier is added.**

**How a barrier is expressed.** A **ledger with one named slot per inbound edge**, owned by an async caller
that **fills no slot itself**. Each feeding caller (a) discharges its own finalize-then-read, (b) marks
**its own** slot with the payload it read, (c) **evaluates the WHOLE ledger** — any slot outstanding →
**STOP**, and *"do not hand your payload to another branch to carry"*; all discharged → **invoke the
consumer exactly once with all payloads**. **Fill-mark, evaluate and invoke are one indivisible step**, so
exactly one caller observes each transition. **The trigger is ledger completeness, never arrival**, and four
bad inferences are refused **by name** inside all seven join-feeding callers: *"my producer finalized, so
the consumer may start"*; *"I sit later in the sequence file's recorded linear extension, so the others must
be done"* — that extension is **one of exactly six**, and the structure orders none of the three sources
against each other; *"E7 already forces the ordering, so my slot is implied"* — a **payload** inference; and
*"the classifier finalizes last, so its caller may be the designated invoker."* The two ledgers are
**disjoint objects with disjoint writer sets** (`{2,3,4}` and `{5,6,7,8}`; `3 + 4 = 7`, exactly the seven
join-feeding callers, **no caller writes both**) with **identical lane spans** — each touches all three
lanes. `MMR`, `EDU` and `DEV` each feed **both** barriers, but through **two different callers into two
different slots of two different ledgers**; neither creates a shared writer.

**The barriers are NESTED, not sequential — checked, not assumed.** J1 is live `entry → the CLS
invocation`; J2 is live `entry → the TDMD invocation`. `J2.a`, `J2.b` and `J2.c` are fed by the three
in-degree-0 sources, so each becomes dischargeable the moment its own source finalizes — **strictly before
J1 can possibly complete**, since J1 needs all three and J2's first slot needs one. **Three of J2's four
slots may be discharged while J1 is still waiting**, so the natural "cut where the width collapses 3→1"
lands in a **partially discharged ledger**, the exact state barrier step 3 exists to make un-actable-on.
**But the union of the two live intervals does NOT cover the composite:** E8, E9 and E10 are barrier-free.
A seal that opened J2 after J1 would be asserting a sequential reading the structure refutes.

**Concurrency is independent dispatch, never a weakened edge.** All 10 edges stay
`finalize_then_read_before_proceed`, including the **4 cross-lane edges** (E2, E3, E5, E6) and the **2
intra-lane forward skips** (E4, E9). **A cross-lane edge is not a weaker edge** — concurrency lives in the
gaps *between* lanes, never on a handoff. Where a consumer's producers are mutually incomparable the
obligation is **stronger**, not looser: it must have read every one of them. **Four of the ten edges (E4,
E5, E6, E9) are transitively redundant for REACHABILITY** — the reduction is `{E1,E2,E3,E7,E8,E10}` — **and
NOT ONE is payload-redundant**; each has its own guarantee and its own caller, and none is merged into
`E1/E2/E3 + E7` or into `E8 + E10`. The freedom claimed is **exactly the 3 incomparable pairs, no more**;
the other freedoms are **caller-level** (slot-fill order inside an open ledger, and one discharge order
inside an open designation) and **invent no member concurrency.** Concurrency windows: **W0** `F0→J1` width
**3** (`{MMR, EDU, DEV}`, exactly the unique maximum antichain and exactly Kahn level 0) · **W1** `J1→J2`
width 1, with Lanes 2 and 3 finalized but **still owing E5 and E6 to J2** · **W2** `J2→end` width 1.
**Profile `3 → 1 → 1`: all of this composite's parallelism is at the front and none of it is anywhere
else.** **3 is a ceiling, not an observation** — anything in flight together is an antichain, no antichain
here has size 4, so **no caller may ever dispatch a fourth concurrent member.**

**Permitted, not compelled — and the two halves do not travel together.** A fully serial schedule is legal:
all 6 linear extensions respect all 10 edges, and running the three sources one after another violates
nothing since none owes anything to the others. **The barriers are NOT optional even under serial
execution** — J2 especially, because its content is **coverage, not delay**: a serial run still has to hold
four non-substitutable payloads before the walk begins, since ***ran is not was read*** and the classifier
provably never held a menu to forward. **The width is a licence; the ledgers are compelled.**

**Obligations the seal does not flatten:**

- **`J2` stays at FOUR and may not be narrowed to E7 for any reason.** Its **temporal** content **is**
  subsumed — `OUTPUT_PURPOSE_CLASSIFICATION` is a descendant of all three sources, so waiting on E7 alone
  already entails that `MMR`, `EDU` and `DEV` finalized, and **J2 delays execution not one moment beyond
  what E7 already forces.** **Its COVERAGE is not subsumed.** The four payloads are distinct and
  non-substitutable — the prescribed-acts inventory (E4), the ten-field form (E5), the twelve-field form
  (E6), and the decision saying which is being walked or that there is none (E7): **three menus plus one
  decision.** Narrowing it would be a **PAYLOAD inference**, asserting that the classifier hands on a menu
  it never received — and **a node that emits a decision cannot forward a payload it never held**; it held
  each menu only as the thing its confirm test ran **against**. Compose them away and what arrives is a
  purpose name, and the step 6 field walk would have nothing to walk. **A barrier whose content is coverage
  is still a barrier over everything it covers.**
- **Lanes 2 and 3 are consumed TWICE and CLOSE AT J2, NOT AT J1** — at J1 for the gate verdict, at J2 for
  the form. **A lane does not close at its first join.** Modelling it that way silently loses E5 and E6, and
  with them the two menus, which is the one thing E7 provably cannot supply. Because each of those lanes is
  a **single member**, nothing else in the structure makes the second consumption visible.
- **`AI_MEETING_JUDGMENT_SET_SCHEMA` is JOIN-SHAPED ONLY. There is NO barrier and there is NO J3.** Its two
  producers (`TDMD`, `POL`) are **comparable via E8**, so a wait-for-both would be **vacuous, not merely
  redundant** — verified stable under the alternative minimum cover that splits them. This is a
  **substantive** failure of the join clause, unlike the three chain composites where it was merely
  unsatisfiable for want of groups: **three groups exist here, and the clause was asked and failed.** **This
  is the vault's first composite in which join-BEHAVED and join-SHAPED-ONLY coexist.** A later reader is
  blocked from inventing a J3 four ways: the SHAPED-only verdict worked pair by pair; the failure recorded
  as substantive; the arithmetic `3 + 4 + 3 = 10`, which does not close if a third barrier is added; and an
  invocation rule that already answers *"then who invokes?"* without a ledger. **Join-shaped-only means no
  barrier — it does not mean fewer obligations: E9 and E10 remain dependencies, remain ordered, and remain
  full sync finalize-then-read handoffs inside the count of ten, and they may not be reordered or merged.**
- **The barrier-free tail is the LEAST severable region, not the most, and must NOT be read as
  detachable.** Its coordination object is a **static designation** — caller 10 hands over and STOPS,
  caller 11 always invokes — and **a static designation is a WEAKER coordination object than a ledger.** A
  ledger records arrival, so a severed ledger is at least an object two contexts could (badly) share; **a
  static designation records nothing.** Its entire warrant is that E10's caller is *by construction* the
  later of the two, which establishes **availability** — and ***availability is not discharge***, an
  inference this composite refuses ten times over. What caller 11 actually needs before invoking is not
  *"`TDMD` finalized"* but ***"the caller-10 read was performed and the requirement handed over"*** — a
  proposition about a **caller**. Inside one context those are two descriptions of **one execution**; across
  a boundary the second is an unverifiable assertion, **and the repair — a ledger at
  `AI_MEETING_JUDGMENT_SET_SCHEMA` — is the exact object this composite forbids four separate ways.**
  Width 1 after J1 makes a boundary cheap to *schedule* and expensive to *trust*, and **trust is the only
  currency a composite with no `core/` has.** **Callers 9, 10, 11 and the `TDMD` invocation that feeds all
  three are co-owned by compulsion, not convenience.**
- **The refused relations are preserved by the ABSENCE OF CALLERS, not by an addressing wall — and this is
  recorded as a cost, not dressed up.** With one owning context, if `EDUCATION_MATERIAL_SCHEMA` finalizes
  first, its gate verdict and ten-field menu are **addressable** at the moment `DEVELOPMENT_DRAFT_SCHEMA`
  runs its own gate. **It is nonetheless forbidden:** `EDU ↔ DEV` is refused in **both** directions (R7 —
  *parallel siblings*, each naming the other and each saying the relation is not an edge), **no caller
  exists for either direction, and neither ledger has a slot for a sibling's payload.** Nothing may reach
  that verdict because **nothing there is entitled to read it** — *not* because it is out of reach. A schema
  gate that read a sibling's verdict would be running against a **sibling** rather than **against the
  material**, which is the whole content of *"a kind refuses the material on its own merits."*
  **The refused feedback relation `TRANSCRIPT_DERIVED_MINUTES_DRAFT → OUTPUT_PURPOSE_CLASSIFICATION` is
  preserved differently — by ORDER:** at the J1 invocation `TDMD` has not run, so there is nothing to see.
  **One refusal is order-protected, the other entitlement-protected, and only the second carries a cost.**
  The same holds for R12 (`MMR ∥ EDU`, `MMR ∥ DEV`) and every other pair in R1–R13. ***A later reader must
  NOT treat the single owning context, or this seal, as permission to re-open any of them. They are settled
  non-edges, not missing steps.***
- **`meeting_minutes` is routable in the STANDARD sense and NOT in the SCHEMA sense, and both halves are
  load-bearing.** The classifier's **`meeting_minutes → none` destination row STAYS unedited** — both new
  members declare in terms that they are *not a schema* / *not a template, and not a checklist*, so
  rewriting the row would be **inventing a schema for it**, which the classifier forbids. No step here edits
  it, and no step creates a 회의록 form. **What changed:** the kind now has a **merits-based gate** — the
  subject question, since *converting a transcript into minutes is not summarization, it is a change of
  subject* — and the unroutable mark now carries a **reason with content**: the **maker of a main motion**
  and **attendance** are underivable from this pipeline's audio (a **single mixed loopback stream with no
  speaker attribution**), which are **two mandatory field positions fillable only by invention.**
- **Minutes record what was DONE, not what was SAID, and summarizing a speaker's remarks is explicitly
  forbidden.** ***"The forbidden act is the default act"*** — a transcript-fed system that does the obvious
  thing produces the forbidden document, *"fluently and without any visible error"* — and the subject error
  **is invisible to quality review**: a fluent, accurate summary of the discussion is a fully successful
  summary and is **not minutes**. **The most natural thing to do with a transcript is the act the form
  forbids.**
- **Two ordering-of-knowledge constraints are MEMBER-INTERNAL, one-way, and NOT enforced by this
  orchestration**, which provides no substitute and claims none: (1) the **subject question is asked
  FIRST** — *"ask this late and the honest outcome is rebuild, not revise"* — ordered by callers 2 and 5
  making the subject answer a thing that must be finalized and read before any purpose is selected and
  before any field is walked, **not by the context**; (2) the **ungroundable-field hunt must precede
  emission** — *"this step cannot be moved later"* — and with no `core/` **no later check can run at all.**
- **The transcription confidence may never enter `AI_MEETING_JUDGMENT_POLICY`'s band table.** Three fields
  named `confidence` measure three different things and **they do not compose.** A member-level refusal,
  named here because the single context makes the number addressable and nothing else in this composite
  would catch it.
- **Position is not satisfaction, and *ran* is not *was read*.** The two forward skips (E4, E9) make it
  explicit, and in both cases the intervening member provably cannot carry the payload forward on the
  consumer's behalf.
- **No step reaches outside the composite.** The sealed transcript and the classifier's `ctx_` arrive at the
  door as **boundary inputs with no callers**; `AI_MEETING_JUDGMENT_SET_SCHEMA`'s consumer
  (`MEETING_REPORT_SCHEMA`) and `ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL` are **held outside**, dropped by the
  suite, reached by no caller. The duty owed across that boundary — *"node 24 must never have to open node
  21's document"* — is discharged by the member's own procedure. **No caller may raise the transcript's
  ceiling.**
- **The 7 members are called UNCHANGED, exactly once each.** No sync or async parameter was added to any of
  them. Every calling concern — finalize-then-read, barrier waiting, ledger evaluation, lane membership,
  which caller invokes a shared consumer, the tail's designation — lives in a **caller**, never in a member.
  The four multi-out-degree producers (`MMR`, `EDU`, `DEV`, `TDMD`) are each invoked **once** and **read
  twice, for two distinct payloads**; **no caller restarts a producer another caller invoked.**
- **There is no capture step, no join-the-meeting step, no transcription step, no composition step, no
  review/approval/release/delivery step, and no credential step.**

## Execution layer — there is NONE

**This composite has NO `core/`, and none will be enclosed after sealing.** Unlike 통합 스킬 1 / 2a / 2b / 3,
there is **no external call, no credential, no code, no configuration**. Nothing is created, joined, sent,
recorded to a device, or transmitted. **No model is run — the judging is the invoking agent's own reasoning,
and the output is a document it authors.** There are **no `core/` VALUES for the caller to supply after
sealing**: `transcribe_captured_audio` had to name engine family, runtime, checkpoint and VAD thresholds as
post-sealing runtime arguments; here there is nothing to enclose. **Do not add a `core/` folder to this
sealed composite, and do not write a `.py` file into it.**

**What that removes, and where each removed discipline went.** The suite step reassigned every mechanism the
SCRIPT composites carried in code to a specific admitted member, by name. Carried here as verified, not
re-derived:

| mechanism the missing `core/` removed | member that carries it here |
|---|---|
| **PASS gate** | `AI_MEETING_JUDGMENT_POLICY` — every claim must trace to a clause **that could have refused it**; *"a clause that could not have refused anything did not pass the claim, it merely accompanied it"* |
| **preflight-stop** | `OUTPUT_PURPOSE_CLASSIFICATION` — the four separately named declines and `needs_user_choice`: the entitlement to decide *not yet*, before deciding wrongly |
| **a vocabulary in which a dishonest value is unrepresentable** | `AI_MEETING_JUDGMENT_SET_SCHEMA` — `review_status` never widened to `approved`; `dropped_claims[]` typed to carry **the clause**; unresolvable fields carried **marked open, never invented** |
| **read-back-after-write** | `EDUCATION_MATERIAL_SCHEMA` + `DEVELOPMENT_DRAFT_SCHEMA` — the destination test, *"the test has to be run against the **destination**"* |
| **the pre-write check, for the route with no destination to read back against** | `TRANSCRIPT_DERIVED_MINUTES_DRAFT` — step 6's ungroundable-field hunt, *"this step cannot be moved later; after emission an invented value and a derived value are the same string"* |
| **the anti-fabrication rule the observed correction event demands** | `DEVELOPMENT_DRAFT_SCHEMA` (STATED vs IMPLIED) + `AI_MEETING_JUDGMENT_POLICY` (report vs determine; confidence separation) |
| **the second route to *none of these*, per kind** | `EDUCATION_MATERIAL_SCHEMA` + `DEVELOPMENT_DRAFT_SCHEMA` block gates, and `MEETING_MINUTES_RECORD`'s subject question — **now available for `meeting_minutes` too** |
| **the type check no schema can perform: expressive power** | `TRANSCRIPT_DERIVED_MINUTES_DRAFT` — the four pairs, *three states, not two*; *"there is no low-confidence version of 'there is no speaker channel'"* |
| **the subject check quality review cannot see** | `MEETING_MINUTES_RECORD` — acts vs speech, asked **first** and **one-way** |
| **the ceiling on the output's own standing** | `TRANSCRIPT_DERIVED_MINUTES_DRAFT` — *"official of nothing"*; the defeater is **standing, not accuracy** |

**Every one of them governs the MATERIAL. Not one is a caller-level check on a HANDOFF** — which is why the
agent step ruled that this composite cannot afford an unverifiable handoff and must run in one owning
context, and why the barrier-free tail is the least severable region rather than the most.

**And the residual the suite could not mechanize, carried in force rather than smoothed over:** *"The run
where the model produced nothing objectionable and the run where the policy never executed are
byte-identical from the outside."* With no `core/` there is **no program to distinguish them.** **The only
evidence this composite ever ran is the refusals it wrote down** — the drops against their clauses, the
unroutable purposes with their reasons, the ungroundable fields named before emission, the open fields left
open. ***A run in which nothing was refused is not a clean run. It should be read as a failure.***

**What must be preserved if anything is ever attached to this composite:** membership, the edge set, J2's
four slots, the absence of a J3, the absence of an advance-designated invoker at J1 and J2, the static
designation at E10, and every refused relation. Credentials, where a later stage needs them, are drawn from
`credential_access_foundation` (통합 스킬 1) at call time and are **runtime-injected, never embedded**.

## Boundary

- **Begins AFTER the transcript artifact is sealed.** `transcribe_captured_audio`
  (통합 스킬 3) ends at the closed transcript artifact **with its stated evidentiary ceiling** and hands it
  over. This composite **does not collect, does not join a meeting, does not transcribe, and does not re-read
  a source.**
- **Ends BEFORE any report content is written.** Composition belongs to 통합 스킬 5. **No shape is filled, no
  `rpt_` minted, no version frozen, nothing reviewed, approved, released or delivered.**
- **It does not compose the report and does not fill a schema.** Reading a menu is not filling it: both
  schema members end at *"27 fills the chosen shape; **this fixes it**."*
- **It does not raise the transcript's ceiling.** No transcript text is corrected; no recognizer confidence
  becomes a claim's warrant — *"they do not compose"*; nothing is asserted to have been **said**.
- **It must not summarize a speaker's remarks.** That is the act the record standard forbids and the most
  natural thing to do with a transcript.
- **It confers no standing.** *"Official of nothing."* **The defeater is standing, not accuracy**, so a
  flawless emission has exactly the standing of a sloppy one.

## Reported, not repaired

*Upstream observations carried forward rather than silently dropped. Neither changes any derived result, and
neither is repaired here — correcting an upstream entity file is a separate act. Both are carried in this
file, for a later reader; neither is narrated to the operator at run time. **This composite has NO
core/ and writes no record of its own — it emits the judgment document and nothing else. Do NOT
create a record, a log or a summary file to hold what is not to be said; not saying a thing means
not saying it.**

1. The **agent** entity's ownership listing groups the four cross-lane sync callers under lane headings,
   while its own *deliberately NOT scoped* section states that ***"6 of the 12 callers have no home lane"***
   — the four cross-lane sync callers plus the two async callers that straddle by definition. Both are true
   of different things: the headings are a reading convenience, the statement is about assignability. **This
   seal follows the statement** — no caller is assigned to a lane, and lane membership is named only to
   locate a dispatch, a reconvergence or a lane closure. The arithmetic is consistent either way
   (`4 + 2 = 6`).
2. **Three different numberings of the same ten sync callers exist upstream** — the invocation entity in
   **edge order** (E1…E10), the agent entity **by lane**, the workflow entity in a reading order chosen to
   make the ledger nesting visible. This seal's numbering follows the workflow's. **No upstream numbering is
   contradicted; none is binding; the binding content is the dependency relation, the two ledgers, and the
   tail's designation.**

## Links

- identity -> COMPOSITE
- producedBy -> composite_sealing_skill
- usesSkill -> composite_sealing_skill
- compositeEntity -> judge_transcript_purpose_composite.md
- workflow -> judge_transcript_purpose_workflow.md
- members ->
  [MEETING_MINUTES_RECORD](../MEETING_MINUTES_RECORD/SKILL.md),
  [EDUCATION_MATERIAL_SCHEMA](../EDUCATION_MATERIAL_SCHEMA/SKILL.md),
  [DEVELOPMENT_DRAFT_SCHEMA](../DEVELOPMENT_DRAFT_SCHEMA/SKILL.md),
  [OUTPUT_PURPOSE_CLASSIFICATION](../OUTPUT_PURPOSE_CLASSIFICATION/SKILL.md),
  [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md),
  [AI_MEETING_JUDGMENT_POLICY](../AI_MEETING_JUDGMENT_POLICY/SKILL.md),
  [AI_MEETING_JUDGMENT_SET_SCHEMA](../AI_MEETING_JUDGMENT_SET_SCHEMA/SKILL.md)
- edges ->
  [async_edge_fanout_f0_join_j1_invocation_skill](edges/async_edge_fanout_f0_join_j1_invocation_skill/SKILL.md),
  [async_edge_join_j2_invocation_skill](edges/async_edge_join_j2_invocation_skill/SKILL.md),
  [sync_edge_record_to_classifier_invocation_skill](edges/sync_edge_record_to_classifier_invocation_skill/SKILL.md),
  [sync_edge_eduschema_to_classifier_invocation_skill](edges/sync_edge_eduschema_to_classifier_invocation_skill/SKILL.md),
  [sync_edge_devschema_to_classifier_invocation_skill](edges/sync_edge_devschema_to_classifier_invocation_skill/SKILL.md),
  [sync_edge_record_to_draft_invocation_skill](edges/sync_edge_record_to_draft_invocation_skill/SKILL.md),
  [sync_edge_eduschema_to_draft_invocation_skill](edges/sync_edge_eduschema_to_draft_invocation_skill/SKILL.md),
  [sync_edge_devschema_to_draft_invocation_skill](edges/sync_edge_devschema_to_draft_invocation_skill/SKILL.md),
  [sync_edge_classifier_to_draft_invocation_skill](edges/sync_edge_classifier_to_draft_invocation_skill/SKILL.md),
  [sync_edge_draft_to_policy_invocation_skill](edges/sync_edge_draft_to_policy_invocation_skill/SKILL.md),
  [sync_edge_draft_to_judgmentset_invocation_skill](edges/sync_edge_draft_to_judgmentset_invocation_skill/SKILL.md),
  [sync_edge_policy_to_judgmentset_invocation_skill](edges/sync_edge_policy_to_judgmentset_invocation_skill/SKILL.md)
- nextSkill: none
- nextInput: none

_Provenance links (identity/producedBy/usesSkill) are written as PLAIN TEXT, not Markdown links, per the
vault convention — they would otherwise dangle out of the package at deploy time. Member and edge-caller
links are in-package Markdown links that resolve within the sealed composite._
