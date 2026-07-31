---
name: format_and_render_report
description: "Apply a presentation form to the filled draft report and render that form to ONE PDF a human can read — without changing what the document says, without losing content the page cannot hold, and MAKING NO STATE CLAIM ON ITS FACE — the state the draft declares is READ AND RECORDED, never stamped, because delivery is held closed by default and so a PDF that reaches anybody has ALREADY been approved: a DRAFT mark could therefore only leave this stage stamped on an approved document, which is a thing that happened, and approval belongs BESIDE the document so that the bytes a reviewer read and the bytes a recipient received are ONE file. The loss question is asked BEFORE or AGAINST the render, because a zero exit code answers did the engine finish and not is everything still there, and a page missing content and a page that had none look identical; Korean lines break only between words or between syllable blocks and NEVER inside one, with the overflow reflex word-break: break-all refused at the only moment it is catchable — the moment the setting is chosen; every layout pressure is routed into exactly three doors — change the form, paginate differently, or report that the content does not fit, the third a COMPLETE outcome — and never into the words, and a received gap is rendered AS a gap; the produced file's position on glyph self-sufficiency (embedded / embedded subset / referenced) is settled from the artifact's own metadata rather than from the preview, as a state and never a fault; and a missing or failed engine yields HTML plus a recorded reason as a COMPLETE result, not a degraded PDF. Use AFTER the report content is composed (compose_report_content, 통합 스킬 5) and BEFORE any review, approval or delivery (approve_and_deliver_report, 통합 스킬 7+8) — producing one PDF file is the whole interface. It does not compose, re-compose or re-select the kind; does not adjudicate the draft state it was handed; does not review, approve, release or deliver; does not enforce the report contract's safety envelope; and it must NOT author — no word changed, no section dropped, no heading reworded. Runs 4 member skills UNCHANGED, each exactly once, as ONE deterministic SINGLE-CONTEXT orchestration with ZERO edges between members: a complete ANTICHAIN of four INDEPENDENT constraints — 0 generated callers, 0 caller steps, 0 sync handoffs, 0 async lanes, 0 barriers, 0 ledgers, 0 conditionals, 0 loops, 24 equally valid orders — because every relation this composite has runs member-to-core and not one runs member-to-member. SCRIPT stage: a core/ execution layer is enclosed after sealing and is NOT a member."
---

# format_and_render_report

One reusable interface over the **양식 적용 · PDF 변환** stage of the Zoom meeting-AI report pipeline: it
turns a filled draft report into **one rendered file that says exactly what it was handed, in a form that
did not damage it, making NO STATE CLAIM ON ITS FACE, with what its own legibility depends on
settled rather than assumed.**

**This composite is not a chain, and the shape is the result rather than an accident of it.** It runs as
one deterministic, single-context orchestration of **four INDEPENDENT constraints** — four member skills
invoked UNCHANGED, each exactly once, **directly by the one owning context, with no caller between any
member and anything else.** There are **0 edges among the members**: all 12 ordered pairs were walked
across six authoring steps and **every one was refused on the members' own text**, including the two
closest calls and both disownment pairs, where a fence saying *that is not mine* was ruled **evidence of a
BOUNDARY, not of a handoff**.

**Why there is real information flow and still no member-to-member edge:** members 1–3 are three
constraints on **one single render act that `core/` performs** — a fan-IN onto a non-member — and member 4
reads the **artifact that act produces** — a fan-OUT from the same non-member. **Every relation this
composite has runs member ↔ `core/`; not one runs member ↔ member.** That is why no step of this skill
hands anything to another step: **there are no steps, only four invocations and one non-member act.**

**Position is not precedence.** The members below are numbered as a **reading index**, following a declared
tie-break and nothing else. **Member 1 is not first because anything requires it first; member 4 is not
last because anything consumes it** — nothing consumes it. Any of the **24** orders discharges every
ordering obligation this composite has, because it has none.

**The failure mode this composite exists for is uniform: a PDF that opens, paginates, and reads well.** An
`overflow: hidden` clip, an unfetched `@page url()`, a failed font embed, and a syllable broken by
`word-break: break-all` each produce a **zero exit code and a page that looks right.** No symptom, no
non-zero exit, no visible marker. And the content most at risk is the content that says what the document
does not know: `unsupported_claims` and `open_questions` sit at the **BACK** of the document, closest to
the page boundary where clipping happens — the same shape as approve_and_deliver_report's *SPLIT OR ATTACH,
NEVER TRUNCATE*, one stage earlier and without the warning.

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

**This skill is a MODULE and these are its parameters.** `/format_and_render_report` is already the call —
nothing further is needed to invoke it, and *"이 스킬을 실행해주세요"* is not a parameter. Values may be
supplied in the same line as the call, or left out.

> **THE RULE, and it is the whole reason this list exists: A VALUE SUPPLIED IS NOT ASKED FOR AGAIN.**
> Take it, say which parameter you took it as, and move on. Ask ONLY for what was not supplied. Never
> re-ask for something already given, and never default something that was not.

| parameter | standing | what it is |
|---|---|---|
| the filled draft's path | **BLOCKING** | what `compose_report_content` (통합 스킬 5) wrote. **Read WHOLE or not at all** — a context that saw a partial draft could not ask the loss question |
| a font family | optional | **tested, never trusted on its name.** A family that cannot draw this document's characters STOPS the render — tofu is baked into the PDF for every reader and nothing downstream repairs it |
| a state label | optional — **and only when the draft declares none** | the state that goes on the face of the document. **It never overrides a state the draft declared**, and absent, no mark is invented |
| a title | optional — **and only when the draft carries none** | never overrides the document's own title |
| the output directory | optional | where the three files land. Defaults inside this skill's own folder |
| overwrite | optional | replaces files already standing under the computed stem. **Without it, a stem already standing STOPS the run** |

**Three parameters here are only fallbacks, and that is the point.** The font, the state and the title are
taken from the document wherever the document has them. **The operator's value fills a hole; it never
overrules the document** — and where the document is silent, nothing is defaulted in its place.

**The output stem is not a parameter.** It is DERIVED from the document's own date and title, because a
human receives this file by email and an internal id tells them nothing.

## Interface

- **Input**:
  - **The filled draft report artifact, WHOLE**, from compose_report_content (통합 스킬 5) — the selected
    kind and its filled sections, every claim bound back to the transcript unit it came from,
    **`unsupported_claims` EXCLUDED from the sections rather than flagged inside them**, **`open_questions`
    that may not be emptied by promotion**, and an explicit **`state: draft`, set and not implied, standing
    as official of nothing**. **A context that saw a truncated draft could not run member 1's discipline at
    all.**
  - **The `state: draft` the draft carries** — a **received fact**, rendered onto the page and **not
    adjudicated**. This stage knows what state it was handed and cannot determine whether that state is
    correct.
  - **The presentation form and the break setting AS THEY ARE ABOUT TO BE CHOSEN** — members 2 and 3 fire
    at the moment of choosing; an invoker that sees only the result has missed both moments.
  - **The render's exit code, together with the fact that it is about to be read as an answer about
    content** — member 1's trigger is *the acceptance, not a suspicion*.
  - **The produced PDF's Document Properties metadata** — member 4's only operand, **produced by `core/`.**
  - **`core/` VALUES supplied by the caller AFTER sealing** — this is a SCRIPT stage. See *Execution
    layer*.
  - Environmental: the bound **runRoot**.
  - **All of these are BOUNDARY or `core/` facts, not edges.** No caller exists for any of them and **a
    caller for any of them would be an invention.**
- **Outcome**: **one rendered artifact, and nothing held open**:
  - **a presentation form applied to the draft and a PDF rendered from it that a human can read** — **or**,
    if the render engine is missing or fails, **HTML plus a recorded reason, which is a COMPLETE result**
    and not a degraded PDF that misrepresents itself;
  - **nothing lost that the page could not hold** — the loss question asked **before or against** the
    render, because the artifact does not encode the difference and **a better output checker is still an
    output checker**;
  - **no Hangul syllable block broken** — two permitted break positions (between words, between syllable
    blocks), one forbidden (inside a block, per **KS X 1026**), the prohibition honoured at both line ends,
    and `word-break: break-all` refused **as the setting is chosen**;
  - **not one word changed** — no section dropped because it will not fit, no heading reworded because it
    wraps, no heading level chosen to balance a page, no gap filled to make the page look finished; every
    layout pressure routed into **change the form · paginate differently · report that the content does not
    fit**, and a received gap **rendered as a gap**;
  - **the produced file's position on glyph self-sufficiency SETTLED and stated, not inferred from the
    preview** — `embedded`, `embedded subset` or `referenced`, read from the artifact's own metadata, as a
    **state and never a fault**, with no position prescribed and none graded;
  - **the received `draft` state visible on the page and not adjudicated** — a state transition implies a
    **RE-RENDER, not an edit**.
  - **What one run does NOT produce:** an approval, a delivery, a re-composition, a re-selected kind, an
    enforced safety envelope, **a consumer for member 4's value**, or **a witness that any of members 1–3
    fired**.

## Members (invoked UNCHANGED — four independent constraints, in NO dependency order)

All four are code-free concept/governance skills, called as-is; none was modified and none was given a sync
or async parameter. **Each is invoked directly by the one owning context, exactly once, at the moment its
own use-clause names. None waits on any other — a wait with no operand is not a wait.**

1. [SILENT_RENDER_LOSS](../SILENT_RENDER_LOSS/SKILL.md) — refuses the inference *finished, therefore
   complete*. **Use at the moment an exit code is about to be read as an answer about content**, and before
   any transformation's output is accepted as carrying the content that went into it. It sites the loss
   question **before or against** the render and rules the output out as a location by **category error,
   not weak check** — *a page that is missing content and a page that had none look identical.* Its
   positional finding lands exactly on the draft's `unsupported_claims` and `open_questions`. **It stops at
   the siting and specifies no procedure; it emits no value, and its evidence is a negative.**
2. [KOREAN_TEXT_LINE_BREAKING](../KOREAN_TEXT_LINE_BREAKING/SKILL.md) — **use before a form is applied to
   any Hangul-bearing content**, and again **at the moment an overflow is about to be fixed by a break
   setting**, which is the only moment the substitution is catchable. It refuses `word-break: break-all`
   because that is exactly the setting that breaks inside a Hangul syllable, which **KS X 1026** exists to
   prevent — *the overflow was a layout problem; the fix damaged the text* — and refuses `auto-phrase` as a
   one-engine answer, this stage deploying that engine. The trigger is **standing, not occasional**,
   because the corpus supplies no Hangul column measure. **It stops at the identification: it removes an
   option rather than producing a value.**
3. [RENDER_AUTHORSHIP_BOUNDARY](../RENDER_AUTHORSHIP_BOUNDARY/SKILL.md) — **use at every point a form is
   applied to content the stage did not write**, and again **at the moment a layout problem is about to be
   answered, before the answer is chosen.** It routes every layout pressure into a **closed set of three
   doors** — change the form, paginate differently, or **report that the content does not fit**, the third
   a **COMPLETE, permitted outcome and not a fallback** — and supplies the render-the-gap rule in the
   addition direction: *a renderer that receives content with a gap in it renders the gap.* **It is the
   member that makes the others safe to invoke:** members 1, 2 and 4 all **stop**, and a stage holding
   identified problems with no authorised remedy **edits the words**. It emits **a norm and three doors, no
   values.**
4. [FONT_EMBEDDING_STATE](../FONT_EMBEDDING_STATE/SKILL.md) — **use to settle which of three positions the
   produced file occupies on ONE self-sufficiency property, from the artifact's own Document Properties
   metadata.** *Read, not diagnosed.* It refuses a pass/fail reading of the axis (*`referenced` is a
   request, not a defect; subsetting is a SUCCESS mode whose cost is whose typeface the file carries*) and
   refuses the preview as an answer (*the preview looked fine is a claim about a rendering; it is not an
   answer to this question* — and a referenced file renders perfectly **on the machine that produced it**).
   **It prescribes nothing and binds no stage.** It **emits a real value — and nothing consumes it.** It
   **must NOT be read** as a detection, a coverage check, or a claim that anything was lost.

**Not a member, and referenced here in plain text only so that nothing pulls it into this package:**
`MEETING_REPORT_SCHEMA` is a **boundary condition this composite is subject to**, not a member it runs. Its
enforcement act is **rejection** of report items — a content act member 3 denies this stage the standing to
perform — and its own boundary excludes *"a rendered report"* by name. **This composite is explicitly
forbidden to enforce its envelope.** See *Carried unrepaired*, F4.

## Body

Deterministic, **ONE owning context** (`format_and_render_report_antichain_context`, of **neither sync nor
async kind**), owning **all four member invocations, the zero callers there are to own, and the whole span
from the boundary arrival of 통합 스킬 5's draft to the recording of member 4's settlement.**
`contexts: 1` · `callersOwned: 0` · `memberInvocationsOwned: 4` · `handoffGuaranteesRequired: 0`.

**The whole of the orchestration:** open the one context at the composite boundary when the draft arrives;
invoke each of the four members directly, exactly once, unchanged, at the moment its own use-clause names;
close the context when member 4's settlement has been recorded, **before anything is reviewed, approved,
released or delivered.** It is short because the structure is empty, not because anything was omitted.

**The context must ALREADY BE OPEN before any presentation form is applied** — member 3 fires *at every
point a form is applied* and member 2 *before a form is applied to any Hangul-bearing content*, so **a
context that opened at the render would have missed two members' first moments.** It **CLOSES** when the
produced file's position has been settled and **recorded durably**; nothing is held open for the review and
delivery stage. **A `DRAFT → APPROVED` transition forces a RE-RENDER — a second whole entry at the boundary
on the approval stage's clock, opening a FRESH INSTANCE of this context. It is not a loop and not a
back-edge.**

**`deterministic: true`, and the claim rests on MUTUAL NON-OBSERVATION rather than on a unique
linearization.** 24 orders is a large schedule freedom and the naive reading is that freedom is
nondeterminism. It is not: a permutation can change an outcome only if some member's result depends on
whether another has already run, and **no member here reads any other's output.** What is determined:
which members run · **exactly once each** (no loop, no retry, no per-item iteration) · **UNCHANGED**, with
no wrapper, no added precondition, no injected wait and no sync/async parameter · **by whom** — the one
context, fixed in advance, with no arrival-order trigger · on operands fixed by each member's own
use-clause · and the outcome. **The 24 linearizations are 24 spellings of one run.**

**A concurrency FLOOR of 2 is COMPELLED, and it is a capacity and nothing else.** Member 2's second moment
(*an overflow about to be fixed by a break setting*) and member 3's second moment (*a layout problem about
to be answered, before the answer is chosen*) are **the same instant**, and both members state their step
**cannot be moved later** — so a holder that holds one and not the other lets the other **miss its only
moment**. Expressed as: **the context must be able to hold at least two members at one instant.** It is
**NOT** a barrier · **NOT** a join · **NOT** a lane or lane boundary · **NOT** a fan-out point · **NOT** a
parallel group · **NOT** an edge · **NOT** a forced adjacency in any order · **NOT** a phase. **It forbids
a partition and creates no structure**, and **simultaneity is not parallelism.** The ceiling of **4** is
**permitted, not warranted**: *width 4 restates the emptiness of the edge relation and is not a finding
that four acts may run at once.*

**Obligations this orchestration must not flatten:**

- **A temporal fact exists and it is NOT a dependency.** Members 1–3's moments lie at or before the render;
  member 4's lies after it; the two sides are separated by **`core/`'s act**. It is used for **exactly one
  thing — to fix where the context opens and closes**, which is a statement about **one object's span.**
  It is **NOT** an edge · **NOT** an ordering constraint · **NOT** a precedence relation · **NOT** a
  barrier · **NOT** a lane boundary · **NOT** a fan-in or fan-out point · **NOT** a phase · **NOT** a
  sequence · **NOT** a reason to schedule member 4 last. **It removes 0 of the 24 orders** — were it a
  constraint the count would be `3! = 6` — and **all six orders placing member 4 first remain equally
  valid.**
- **One holder is not one authority.** The context **must not** read the empty caller set, the zero edges
  or the width of 4 as licence to reorder the members into a pipeline; **must not convert member 3's three
  doors into an edit** — it holds **no authorship standing whatsoever**, and this composite fails precisely
  by a holder that, seeing two identified problems and no authorised remedy, edits the text; **must not**
  read member 4's marker as a detection, a coverage check or a loss claim; **must not** treat *no member
  reported a problem* as evidence of a clean run; **must not** supply the missing reader for member 4's
  value; **must not** enforce, or pretend to enforce, the report contract's safety envelope; and
  **ONE OWNING CONTEXT IS NOT ONE DURABLE STORE.**
- **The five real boundary crossings get no step and no caller, each having a non-member at one end:** the
  sealed draft arriving from 통합 스킬 5 · members 1–3 → `core/`'s render act · `core/`'s produced PDF →
  member 4 · the rendered PDF crossing outward to 통합 스킬 7+8 on a later clock · the re-render. **A
  caller written for any of them would install as an edge the exact thing twelve walked pairs established
  does not exist.**
- **The refused pairs stay refused.** Neither this seal nor the single owning context is permission to
  reopen one. **Edge-freeness is not independence, and a non-edge is not a boundary.**

## Execution layer — a SCRIPT stage; `core/` is enclosed AFTER sealing

**This composite HAS a `core/`, and the caller encloses it after sealing, outside the `SKILL.md` closure** —
as for credential_access_foundation, meeting_open_and_invite, bot_join_and_capture and
transcribe_captured_audio, and unlike judge_transcript_purpose and compose_report_content. **`core/` is NOT
a member.** It holds no position, no operand slot and no guarantee, and it is the endpoint of no edge and
no caller. **The four member skills stay code-free concept/governance skills.**

**`core/` is the one thing in this composite that ACTS.** The members supply the discipline; `core/`
supplies the act. Its runtime shape — **constrain · render · read what was rendered** — is a property of
**`core/`'s own procedure**, not a phase structure over the members, because **phase 2 belongs to a
non-member.** **No mode, sync, async or workflow file constrains that procedure, and none authorises it.**

**No new dependency is added by this stage.** Chromium via Playwright is already required by
bot_join_and_capture (통합 스킬 2b) in its own `requirements.txt`, and was verified present on this machine
on 2026-07-28. Anyone who can run 2b can run this.

| `core/` holds | its standing |
|---|---|
| **the presentation form itself** | **a LOCAL INVENTION, and it is written as one** — no member IS the form, and members 2, 3 and 4 each fence it out by name |
| **the render engine** — Chromium via Playwright | a dated runtime setting; the decision framework lives in the input documents and can change without changing any identity |
| **the font choice** | a dated runtime setting. **Whether the chosen font covers the document's characters is NOT a setting** — that obligation sits inside member 1, and it is a different question from member 4's self-sufficiency axis |
| **the page mechanics** — `headerTemplate` / `footerTemplate`, since `counter(page)` and CSS-declared headers/footers are unusable in headless Chromium | **covered by no member** |
| **the recorded reason accompanying an HTML-only result when the engine is missing or fails** | **covered by no member**; HTML-plus-a-recorded-reason is a **COMPLETE** result |
| **the durable write of member 4's settled position** | **one owning context is not one durable store** |

### the coverage gap — documented local conventions with NO identity behind them

**`PRESENTATION_FORM`, `DOCUMENT_STATUS_MARK`, `INTERMEDIATE_RENDER_ARTIFACT`, `PAGE_FURNITURE`,
`RENDER_OUTPUT_IDENTITY`, `CONTENT_STRUCTURE_PRECONDITION`, `RENDERED_ARTIFACT_PROFILE` and
`RENDER_ENGINE_SELECTION_BASIS` — eight render-domain concepts — WERE NEVER MINTED.** A full identity cycle
was re-run against three targeted documents specifically to clear them and **MEASURED 0 of 4 new candidates
settling**; the recorded cause is **a scoring layer that does not exist, not a corpus shortage.** The
operator decided to proceed with the four members available.

**These eight live in `core/` as DOCUMENTED LOCAL CONVENTIONS WITH NO IDENTITY BEHIND THEM.** They are
**not documented practice, not a settled convention, not a standard and not a deferred member** — they are
conventions this deployment writes down for itself, and **nothing in the vault vouches for any of them.** A
reader who finds `core/` naming a presentation form or a document status mark **must not conclude that an
identity defines either.**

## Reporting

**Tell the operator only what they must DECIDE and what is BLOCKED. Everything else goes to the
run record.** Do not narrate internal reasoning, do not explain checks that passed, do not justify
what was not done. A verdict nobody asked for is noise, and it buries the one line that mattered.

**ONE CARVE-OUT, AND IT IS REPORTED EVERY RUN, BEFORE THE WORK: THE FLOW.** What this stage
**receives and from which skill**, what it **produces**, and **which skill reads it next** — two or
three lines in, one or two out. `core/preflight.py` already prints exactly those lines under *WHAT
THIS STAGE RECEIVES, AND FROM WHERE* and *WHAT THIS STAGE PRODUCES, AND WHO READS IT NEXT*; pass
them on. **It is orientation the operator needs in order to act, not narration about internal
reasoning** — it is neither a DECISION nor a BLOCK, and it is reported anyway. **It is not a licence
to recite the rest of the preflight.**

**NAME SKILLS BY THEIR SKILL NAME when speaking to the operator** — `compose_report_content`,
`format_and_render_report`, `approve_and_deliver_report`. **The `통합 스킬 N` numbers throughout this
file are internal shorthand between the builder and the vault; they mean nothing to someone
receiving this pipeline.** They appear nowhere the operator can act on, and the thing the operator
will actually type is the name. A number may follow a name in parentheses where it genuinely helps —
`compose_report_content (통합 스킬 5)` — but **a number must never appear alone**.

This is the vault-wide convention and `core/run.py` follows it: a successful render prints the file
that landed, where it landed, and where its record is — and nothing else. Everything a run learned
— the form, the font selection and how it was measured, the break setting, the unit counts, the
settled self-sufficiency position — is written to the run record, which is where evidence belongs
and where it survives the terminal scrollback. **The console gets the decisions; the record gets the
evidence.** What still prints, because each is a decision or a block: a part the draft did not
carry · a draft that declares no state · a chosen family that is a VARIABLE font · a before-render
finding · a unit present in the draft and absent from the laid-out page · a loss check that
structurally could not see · an engine that produced no PDF · any of the four stops below.

## Usage

**RUN THE COMMANDS BELOW. Do not write a script, and do not read `core/run.py` and improvise an
invocation from it** — everything the runtime does is reachable from the commands below, and they were
executed end to end on 2026-07-29 before this section was written.

```text
_skill/format_and_render_report/
  SKILL.md
  requirements.txt
  core/
    __init__.py        # deliberately empty of imports — `python -m core.run` double-loads otherwise
    artifact.py        # read 통합 스킬 5's draft WHOLE, or stop. No partial-read path exists.
                       # A part it did not read gets NO KEY — an absent part is not an empty one
    naming.py          # what the produced files are CALLED — the document's date and title, not
                       # an internal artifact id
    form.py            # the presentation form — A LOCAL CONVENTION; no identity vouches for it
    fonts.py           # can the engine DRAW these characters — asked before anything is drawn
    breaking.py        # the line-break setting, settled at the moment it is chosen
    pressure.py        # the three doors; every other act raises
    losscheck.py       # the loss question, BEFORE and AGAINST the render — never of the output
    render.py          # build the HTML (an ARTIFACT), then render the PDF
    embedding.py       # read the produced file's self-sufficiency position. A STATE, never a fault
    record.py          # the durable write the composite CLOSES on
    preflight.py       # what this stage needs, present or absent, before it needs it
    run.py             # the three commands below
```

**0 — START HERE ON A MACHINE THAT HAS NOTHING SET UP.** One command, one pass, everything this
stage needs. It runs with or without a draft, because a surface that refuses to describe what it
needs until you already have the main thing it needs is the failure it was added to remove.

```bash
python -m core.run --preflight
python -m core.run --preflight --artifact report.json
```

It says **what this stage receives and from where** — the filled draft compose_report_content
(통합 스킬 5) wrote — and **what it produces and who reads it next** — the three same-stem files
approve_and_deliver_report (통합 스킬 7+8) attaches. Then it names **every required input, present
or absent**: the draft, a font that can actually DRAW this document's characters, playwright,
chromium, and `REPORT_RENDER_DIR`. **How to supply it** is added only for the absent ones — it is
dead weight once you have the value.

It also names **the fields the draft must carry BY NAME** — `title`, `datetime`, `participants`,
`summary`, `sections`, `state` — and says what each one costs when absent. **`sections` is the
blocking one:** a draft arriving as one flat blob makes the loss check *structurally blind*, and
it produces no cover block and a file name falling back to an artifact id. Nothing is defaulted
and nothing is filled — an absent field is reported absent.

Font coverage is measured with the **same probe** command 1 uses, in the engine that would draw.
**It measures and reports:** nothing is rendered, no file is written and no directory is created,
and every stop below still runs at the moment of the real render.

**One-time setup — only if 통합 스킬 2b has not already been set up on this machine.** This stage adds
no new dependency; it is the same engine 2b already requires.

```bash
pip install playwright && playwright install chromium
```

**Runtime values — injected, never embedded.** `REPORT_RENDER_DIR` is where the `.html`, the `.pdf` and
the run record land. Its default is `<cwd>/_renders`, which follows the **current working directory** —
so the same command run from two places writes to two places, and the record this composite CLOSES on
is the one that moves. Setting the variable pins it to one directory.

```bash
export REPORT_RENDER_DIR=/absolute/path/where/renders/should/land
```

**1 — see which installed fonts can draw this document. Renders nothing.**

```bash
python -m core.run --probe --artifact report.json
```

Each candidate family gets one line: whether every character has a glyph, and — because both are
decisions the reader is here to make — whether the family is **NOT INSTALLED** (a substitute would
draw) or is a **VARIABLE FONT**. *A variable font matters:* Chromium's print path cannot subset one
as a CID font and emits **Type3 glyph procedures** instead — the text still draws everywhere, the
file is several times larger, and it carries no typeface identity. Prefer a **static** family unless
that is what you want. **A tofu box is the only thing here that stops a render.**

**2 — apply the form and render one PDF.** `--font`, `--title` and `--state` are optional; a named
font is **tested, never trusted on its name**. `--title` is used **only if the artifact carries no
title of its own**, and `--state` **only if the draft declares no state** — neither overrides the
document, and nothing is defaulted in their absence.

```bash
python -m core.run --render --artifact report.json --font "Malgun Gothic"
```

**Re-render after the state changes.** A rendered file does not follow the state it describes, so a
`draft → approved` transition is a **RE-RENDER, not an edit** — a second whole entry at this
composite's boundary, on 통합 스킬 7+8's clock.

```bash
python -m core.run --render --artifact report.json --state approved
```

**A STEM ALREADY STANDING IS NOT OVERWRITTEN — and the re-render above is exactly when that
happens.** The stem comes from the document's own date and title, so a `draft → approved`
re-render lands on the same three files, and the draft PDF is **the evidence of what the reviewer
was shown**. The run **STOPS**, names the files standing there, and writes nothing. Choose by name:
`--out <another directory>` to keep both, or `--overwrite` to replace them.

```bash
python -m core.run --render --artifact report.json --state approved --out _renders/approved
```

**Where things land**, all under `REPORT_RENDER_DIR` (or `--out`), and **all three share one stem**:
`<stem>.html` · `<stem>.pdf` · `<stem>_render_record.json`. **The stem is the document's own
date/time and its human title** — `2026_07_29_00_14_하네스와_루프_엔지니어링.pdf` — because a human
receives this file by email and an internal artifact id tells them nothing. It falls back to the
render time when the artifact carries no meeting date, to `--title` when it carries no title, and —
last resort only — to the artifact id. Hangul survives; only characters the filesystem rejects are
removed. **The record is where member 4's settled position is written durably, and the composite
CLOSES on that write** — one owning context is not one durable store.

**The settled position, and a fourth value the member does not define.** FONT_EMBEDDING_STATE names
three: `embedded` · `embedded_subset` · `referenced`. A file whose glyphs are **Type3 drawing
procedures** is in none of them — it carries its outlines and draws anywhere, so it is not
`referenced`, and it carries no font program and no typeface name, so it is not either embedded
position. `core/` therefore records **`type3_glyph_procedures`**, and **`mixed`** when one file holds
more than one kind at once, which a Chromium-produced PDF routinely does. **Both are `core/`-LOCAL
EXTENSIONS of the member's axis, in the same voice and under the same rule — a STATE, never a fault;
nothing in the vault vouches for them**, and they sit beside the eight never-minted concepts above.
They exist because reporting a Type3 file as `embedded_subset` — which this core did, on the one
delivered file — is a **false statement about the artifact**.

**What stops a run, and each stop is one of the four members':**

| stop | why it is before the render, not after |
|---|---|
| the draft cannot be read WHOLE | a context that saw a truncated draft could not ask the loss question at all |
| a character has **no glyph** under any probed stack | tofu is baked into the PDF for every reader and nothing downstream can repair it. Coverage is measured by **drawing** each character and comparing its bitmap against code points that have a glyph in no font — widths cannot be used, because a CJK font's tofu box has the same full-width advance as a real Hangul syllable |
| a refused break setting was requested (`break-all` / `auto-phrase` / `break-word`) | it raises rather than being silently replaced — a caller who asked and got something else would conclude the setting does not matter |
| an act outside the three doors was attempted | `shorten_text`, `drop_section`, `reword_heading`, `fill_gap`, `summarize`, `truncate` all raise |

**What is NOT a stop:** the render engine missing or failing. That yields **the HTML plus a recorded
reason, and exits 0** — a COMPLETE result. It is never repaired by a degraded path, because an artifact
that presents itself as the thing asked for while being made differently from every other one is worse
than an absent one.

**What one run does not FILL, and this is visible on the page.** A part the artifact does not carry
gets **no heading, no placeholder and no line explaining its absence** — it gets nothing, and the run
record names it under `parts_absent_from_draft`. A part the artifact carries **empty** is a different
fact and is still said, because 통합 스킬 5 counted and counted zero. **THE PAGE CARRIES NO STATUS MARK
— whatever the draft declares.** The declared state is read and written to the run record; it is not
stamped, and its absence from the page is **SETTLED, NOT MISSING**. *A reviewer reads THIS PDF in order
to decide, so the page telling them it is undecided adds nothing; and because delivery is closed by
default, the only way a `DRAFT` mark leaves here is stamped on a document that was in fact approved —
which happened. The mark did not prevent a wrong reading; it became one.* `--state` puts a label on the
page and is the ONLY thing that does — **an operator OVERRIDING this position for one render, never a
repair, and a draft declaring a state is NOT a reason to pass it.** Approval is recorded **beside** the
document — the approval record written before delivery, and the reviewer named in the message body — so
that **the bytes reviewed and the bytes delivered are ONE file**; a document re-rendered to carry its own
decision is no longer the document that was decided on. *An absent part rendered as an empty one is how a delivered PDF came to tell its reader that
a document holding six unsupported claims and three open questions knew of no gaps.*

**What one run does not produce:** an approval, a delivery, an enforced safety envelope, a consumer for
member 4's value, or **any evidence that this discipline ran**. A run in which the loss question found
nothing and a run in which it was never asked produce the same PDF. The evidence is the **record** — what
was refused, what was routed through a door, and what was settled and left unconsumed — and not the file.

## Carried unrepaired — and neither this skill's emptiness nor its seal is an answer to any of it

1. **A produced value with NO CONSUMER.** Member 4 settles the file's position and **nothing reads it**:
   ***"the readable marker has no reader."*** Unrepaired at every one of the five authoring steps that saw
   it, and unrepaired here. A reader would be a consumer, a consumer would be an edge, and **the member's
   own step 7 forbids inventing one.** Member 3's three doors are not that consequence — they are indexed
   to **layout pressure**, and a settled state is not one. **The operator's question stands open: does
   `core/` record the state and stop, or does the consequence belong to the review-and-delivery stage
   alongside item 2?** Member 4's moment is the only one of the eight that **does not expire at this
   composite's close**, so a downstream consumer is consistent with everything found — and it belongs to a
   different composite's context.
2. **The safety envelope is UNOWNED between composition and dispatch.** The PDF is this pipeline's **first
   externally-deliverable bytes**, and **no member of this composite reads the report contract's envelope**
   (restricted evidence not externally deliverable · no raw tokens, download URLs or unredacted restricted
   content · `strong_inference` coupling to `needs_review`). **This composite is explicitly forbidden to
   enforce it** — that would be a content act member 3 denies this stage the standing to perform. **The
   operator should confirm approve_and_deliver_report (통합 스킬 7+8) enforces it at its dispatch gate.**
3. **The coverage gap: 4 of 9 stated constraints covered, 5 UNCOVERED** — page furniture and Chromium's
   print path · the `DRAFT` mark, the re-render rule and who may set it · byte-vs-document identity ·
   HTML-as-complete-result on engine failure · PDF/A, PDF/UA and tagging. **No member closes any of them**,
   and the eight never-minted concepts sit in `core/` as **documented local conventions with no identity
   behind them.** *(Byte equality is not document identity: `CreationDate`, `ModDate` and the trailer `ID`
   are drawn from the clock. PDF/UA requires the content be TAGGED, which is a constraint on the source
   document, upstream of rendering.)*
4. **The residual honesty limit.** **A run in which none of members 1–3 fired is indistinguishable from a
   run in which all three did.** Their whole discipline is visible only as what was declined — an inference
   not drawn from an exit code, a `word-break: break-all` not chosen, a heading not reworded, a gap
   rendered as a gap — and **nothing in this composite makes a member's firing observable.** Member 4 is
   the sole exception, and it is the one nothing consumes. **A run that produced a PDF and named nothing is
   not thereby a good run, and no member of this composite can tell the difference.**
5. **An UNSTRUCTURED draft makes the loss question unanswerable, and `core/` can only say so.** A
   markdown or plain-text draft has no parts this stage may identify without guessing what the
   document's parts are — 통합 스킬 5's act, not this one's — so it is held as ONE text unit and the
   against-the-render comparison runs with a single blob on its left-hand side. **It then detects only
   the loss of the whole document**, while reporting `1 checked, 0 absent`, which reads exactly like a
   clean run. `core/` now **announces that blindness** on the console and in the record rather than
   reporting a pass — but announcing it is the whole remedy available here. **The repair is upstream:
   hand this stage the structured draft.**

## Links

- identity -> COMPOSITE
- producedBy -> composite_sealing_skill
- usesSkill -> composite_sealing_skill
- compositeEntity -> _entity/_composite/format_and_render_report_composite.md
- workflow -> _entity/_workflow/format_and_render_report_workflow.md
- members ->
  [SILENT_RENDER_LOSS](../SILENT_RENDER_LOSS/SKILL.md),
  [KOREAN_TEXT_LINE_BREAKING](../KOREAN_TEXT_LINE_BREAKING/SKILL.md),
  [RENDER_AUTHORSHIP_BOUNDARY](../RENDER_AUTHORSHIP_BOUNDARY/SKILL.md),
  [FONT_EMBEDDING_STATE](../FONT_EMBEDDING_STATE/SKILL.md)
- edges -> **NONE — 0.** `|E| = 0`, therefore 0 generated edge invocation callers, therefore **no `edges/`
  directory exists under this folder and none is to be created.** There is **no caller reference to write
  here and none was invented to fill the line.**
- nextSkill: none
- nextInput: none

_Provenance links (`identity` / `producedBy` / `usesSkill`), every cross-composite reference, every
non-member skill name and every `_entity/` reference are written as **PLAIN TEXT, never Markdown links** —
they would otherwise dangle, or drag whole sibling composites and unlandeable authoring machinery, out of
the package at deploy time. **No authoring-machinery path appears anywhere in this file, in a link or
otherwise.** The only Markdown links in this file are its **four member skills**, each resolving
in-package; **there are no sibling-caller links, because there are no callers.**_
