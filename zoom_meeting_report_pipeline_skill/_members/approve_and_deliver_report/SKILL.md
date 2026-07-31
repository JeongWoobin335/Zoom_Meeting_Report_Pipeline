---
name: approve_and_deliver_report
description: "Put the formatted draft report in front of an IDENTIFIED human reviewer together with its evidence links, its unsupported_claims and its open_questions, take exactly ONE explicit approve / reject / edit decision, and then get ONLY what was approved to each named ADDRESS EXACTLY ONCE — and close the run's continuity record. Delivery is held CLOSED by default and opened only on an explicit approval, with no path from draft to any channel that bypasses the gate and a preflight-stop that refuses dispatch entry when no approval record is READABLE; the approval record is written BEFORE the outcome is routed; each destination is reached once under a PERSISTED idempotent send key with its own queued/sent/failed state; credentials are resolved at send time and held nowhere; each message is shaped to its channel's native form — SPLIT or ATTACHED, NEVER TRUNCATED; a missing optional channel credential is written as a NAMED GAP and never blocks the run; and one audit trail resolves all seven questions, witnesses that delivery followed review AND delivery control, names every break as exactly one gap category, and CLOSES. Use AFTER the report artifact exists and has been formatted (통합 스킬 6) — it is the pipeline's LAST stage. It does not compose, re-compose, format or re-format; it does not re-elicit the recipient set; it does not own the run's live control state; it does not learn of post-hoc delivery failures; and it hands nothing forward. Runs 4 member skills UNCHANGED, each exactly once, as one deterministic SINGLE-CONTEXT orchestration over a TOTAL order — 6 sync finalize-then-read edge invocations, ZERO async callers, ZERO barriers and ZERO ledgers, with one member's whole invocation ENCLOSED inside another's still-open span and a TERMINATION order that INVERTS the start order. This is a SCRIPT stage: core/ is enclosed after sealing."
---

# approve_and_deliver_report

One reusable interface over 통합 스킬 7+8 of the Zoom meeting-AI report pipeline — **the pipeline's last
stage**. It takes **the formatted `draft` report artifact, whole**, holds delivery closed until an
**identified human** decides on the record, releases **only what was approved** to each named **address
exactly once**, and then **closes the run's continuity record**, which terminates the pipeline backbone. It
runs as one deterministic, single-context orchestration of **6 generated sync edge invocation callers**,
every one `finalize_then_read_before_proceed`, across **4 member skills, each invoked UNCHANGED and exactly
once**.

**This is a TOTAL ORDER with ZERO barriers and ZERO ledgers — and it is still not an ordinary chain.**
`HUMAN_REVIEW_APPROVAL_GATE → MEETING_OUTPUT_DELIVERY_DISPATCH → OUTBOUND_CHANNEL_ADAPTER →
ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL`: **exactly 1 linearization**, **width 1**, **all 6 member pairs
comparable, 0 incomparable**, `independentGroups: none`. Every position and every adjacency is forced —
position 1 by the unique in-degree-0 member, position 4 by the unique out-degree-0 member every other
member reaches, and positions 2 and 3 by E2. **No choice was made because none existed.**

Three things about it have no precedent in this vault, and the seal states them rather than smoothing them
over:

- **One member's whole invocation runs INSIDE another's still-open span.** `OUTBOUND_CHANNEL_ADAPTER` is
  invoked **once per target channel** from inside `MEETING_OUTPUT_DELIVERY_DISPATCH`'s open span.
  **Enclosure is NESTING, not concurrency — a box inside a box, not two boxes with a seam between them.**
- **The TERMINATION order INVERTS the start order.** Starts `GATE < DISP < ADPT < TRAIL`; **ends
  `GATE < ADPT < DISP < TRAIL`**, because the dispatch's §7 audit is written **FROM** what the adapter
  returned. **The END order is the only instrument any finalization claim here is made against.**
- **It TERMINATES.** `precedes` = `none`, `sequenceNext` = `none` — **VALUES, not missing parts.** Every
  earlier composite handed forward. This one ends.

**`asyncRequired` is FALSE as a verified structural value.** Largest antichain **1** under both relations
(pair exhaustion · subset exhaustion · Dilworth chain cover of size 1); **0** member-grain fan-out points;
**1** lane; **0** joins. **A single chain has no parallelism.** The per-destination fan-out inside the
dispatch's span is **intra-member iteration** — *a composite is not a loop* — and **the word *fan-out* in a
member's own text does not reopen the branch.**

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

**This skill is a MODULE and these are its parameters.** `/approve_and_deliver_report` is already the call —
nothing further is needed to invoke it, and *"이 스킬을 실행해주세요"* is not a parameter. Values may be
supplied in the same line as the call, or left out.

> **THE RULE, and it is the whole reason this list exists: A VALUE SUPPLIED IS NOT ASKED FOR AGAIN.**
> Take it, say which parameter you took it as, and move on. Ask ONLY for what was not supplied. Never
> re-ask for something already given, and never default something that was not.

| parameter | standing | what it is |
|---|---|---|
| the run to deliver against | **BLOCKING** | the run `meeting_open_and_invite` (통합 스킬 2a) opened. **The RECIPIENT SET is read from its durable record and is NEVER a parameter** — see below |
| the report artifact's path | **BLOCKING** | what `compose_report_content` (통합 스킬 5) wrote. The reviewer's grounding is assembled from it |
| the rendered PDF's path | **BLOCKING** | what `format_and_render_report` (통합 스킬 6) produced. It is **ATTACHED, never retyped into the body** |
| the reviewer's NAME | **BLOCKING** | *"someone approved it"* is refused. The gate requires an identified person |
| the decision | **BLOCKING** | exactly one of approve / reject / edit |
| a note | optional | carried with the approval record |
| a subject line | optional | overrides the composed subject |
| extra channels — a Telegram chat, a Discord webhook | optional | absent is a **NAMED GAP** and blocks no run |

### The recipient set is NOT a parameter, and that is deliberate

**It was settled when the meeting was opened, and it is READ — never re-elicited here.** A recipient list
supplied at delivery time would be a second, unreviewed list arriving at the one moment nothing can be
taken back. **If a recipient value is supplied in the call line anyway, do not use it: say it is not this
skill's parameter and name where the set actually comes from.**

### `DELIVERY_RUN_DIR` — the parameter the exactly-once guarantee actually rests on

**Where the send store lives is not bookkeeping. It is the whole of *exactly once*.** This stage
knows a report already went out because it finds the store an earlier run wrote. **Where it cannot
find one, it does not fail — it reads that absence as *nothing has been sent*, and sends again.**

The default is `<skill>/_deliveries`. **A REDEPLOY DOES NOT CARRY IT**: the deployment lands the
callable skill only, and a run's store, approval record and closed trail are moved out to the
deploy run's own folder. After any redeploy, **a resumed run is looking at an empty default while
its own store stands somewhere else.**

So before sending, this stage looks for a store belonging to this run **in the places it is NOT
about to read**, and **STOPS if it finds one** — naming both paths, sending nothing, reserving no
key. It never reads, merges or adopts what it finds: choosing which record of an irreversible act
to believe is the operator's call, and a process that guessed would be guessing about whether
somebody already received this.

**The check's limit, stated rather than implied: it looks inside this package only.** A store moved
out of the package — which is exactly what a redeploy does — is beyond it. **Point
`DELIVERY_RUN_DIR` at the preserved directory when resuming a run whose delivery began before a
redeploy.** That is the one case this stage cannot detect for you.

### Nothing is sent by supplying parameters

**SENDING IS IRREVERSIBLE, AND THE GATE IS CLOSED BY DEFAULT.** Supplying the reviewer's name and a
decision in the call line **records the decision** — it does not skip the grounding. The reviewer is shown
the evidence links, the unsupported-claim standing and the open questions **BEFORE** the decision is taken,
and a review that did not show them is not this review. **An absent part of that grounding is never shown
as a count of zero.**

## Interface

- **Input**:
  - **The formatted `draft` report artifact, WHOLE** — its evidence links, its `unsupported_claims` and its
    `open_questions` intact — from 통합 스킬 6, carrying 통합 스킬 5's content. It is **official of
    nothing**.
  - **The IDENTIFIED reviewer and their ONE explicit approve / reject / edit decision** — external,
    captured, never authored here.
  - **The human-review posture** set by `ZOOM_SECURITY_CONSENT_POLICY` — a policy this composite
    **enforces** and does not own.
  - **The recipient set** — 통합 스킬 2a's address-keyed `invitees` map, already on disk at
    `<skill>/_runs/run_<meeting>_<stamp>.json`. **It is not re-elicited.**
  - **The credential**, reaching `MEETING_OUTPUT_DELIVERY_DISPATCH` and `OUTBOUND_CHANNEL_ADAPTER`
    **independently, at their own send/call time**, from the hub 통합 스킬 1 governs — **runtime-injected,
    never embedded, held nowhere**.
  - **All five are BOUNDARY INPUTS, not edges.** **No caller was generated for any of them, no step reaches
    outside the composite for any of them, and a seventh caller would be an invention.** In particular
    **the credential is NOT an E2 payload** — folding it in would convert configuration flow into a
    member-to-member dependency, and it is the single most plausible mistake at that seam. **One owning
    context is a scoping fact; it grants no credential visibility whatsoever.**
  - **The return-path posture** of `DELIVERY_FAILURE_RETURN_PATH` — an **entry precondition, not a member**.
    Said plainly, because the operator will otherwise wait on it: **it is a lone `SKILL.md` with no `core/`
    and no implementation anywhere in this vault. NO BOUNCE MONITORING EXISTS, nothing reads a return
    mailbox, and silence after a send therefore guarantees nothing.** The record is unchanged by this —
    `accepted` stays the ceiling, `delivered` stays unrepresentable, and every claim's subject stays an
    ADDRESS.
  - **`core/` VALUES, supplied by the caller AFTER sealing.** This is a SCRIPT stage — see *Execution
    layer*.
  - Environmental: the bound **runRoot**. (Not an argument to the composite's logic.)
- **Outcome**: **only what an IDENTIFIED human approved, reaching each named ADDRESS exactly once, on a run
  that is answerable end to end afterwards — and then the trail CLOSES:**
  - **delivery held CLOSED by default**, opened only on an explicit approval, with **no path from `draft` to
    any channel that bypasses the gate**, and a **preflight-stop that refuses dispatch entry when no
    approval record is READABLE** — ***absence of a rejection is never approval***;
  - **the grounding shown BEFORE the decision** — evidence links, `unsupported_claims` and `open_questions`
    put in front of the reviewer, **not summarized away**; *a review that did not show them is not the
    review this gate names*;
  - **an ABSENT part is never shown as a count of zero.** A real run reached a reviewer with
    `unsupported_count: 0` on a draft that carried **no such field at all** — read, correctly, as
    *"checked, and clean."* Nothing had been checked. Where the draft carried nothing the count is
    **null** and the screen says so in words; a number the artifact never made may not appear on the
    one screen that decides whether something leaves the organisation. **Report it to the reviewer in
    those terms — "the draft carried no such field", not "0건".**
  - **and say what this gate cannot see.** It reads the DRAFT. What `compose_report_content` (통합 스킬 5)
    and `judge_transcript_purpose` (통합 스킬 4) **excluded** — content dropped for missing modality,
    claims cut for want of evidence — lives in **their** records, and **no edge carries it here**. Do not
    let a quiet gate stand in for a clean document: name that limit when you show the grounding.
  - **exactly ONE explicit approve / reject / edit decision from an IDENTIFIED reviewer**, with an auditable
    record of **who, when, what decision and what edits** — written **BEFORE the outcome is routed**;
  - **on approve/edit: each selected destination reached EXACTLY ONCE**, under an idempotent send key that
    is **PERSISTED and checked before every send**, each destination carrying its own independent
    `queued`/`sent`/`failed` state, **no retry ever becoming a duplicate send**;
  - **credentials resolved at send/call time and held nowhere**;
  - **each message shaped to its channel's native form within that channel's limits — SPLIT or ATTACHED,
    NEVER TRUNCATED**, oversize content linked or chunked;
  - **a missing OPTIONAL channel credential written as a NAMED GAP, never blocking the run**;
  - **a delivery audit preserving access class and retention class**, with per-destination results reported
    back to the run's state owner (which **leaves** this composite);
  - **ONE answerable continuity record** resolving all seven questions — which meeting, which transcript,
    which AI run, which report version, **who reviewed, what was released, what was delivered** —
    **witnessing that delivery followed review AND delivery control**, classifying every break as exactly
    one gap category, **and then CLOSING.**
  - **Nothing is composed, re-composed or re-formatted. No recipient set is re-elicited. No delivery claim
    is stronger than 통합 스킬 2a's: acceptance is the receiving server's OPEN two-branch obligation,
    `delivered` is unrepresentable, the subject is an ADDRESS, and HTTP 200 is not evidence of arrival.
    Nothing is handed forward.**

## Members (invoked UNCHANGED, exactly once each, in dependency order)

All four are existing atomic skills called as-is; none was modified and none was given a sync or async
parameter. The START order below is the invocation order; **the END order is noted because it governs
finalization.**

1. [HUMAN_REVIEW_APPROVAL_GATE](../HUMAN_REVIEW_APPROVAL_GATE/SKILL.md) — *in-degree **0** (the composite's
   opener, position 1 forced), out-degree 2.* **Default-closed**, the **grounding shown before the
   decision**, the **IDENTIFIED reviewer**, the **audit record written BEFORE routing**, and the routing
   itself — *"the decision's outcome count (3) is not the forward fan-out (1); a count is not a sense."*
   **Invoked once at step 1; READ AGAIN at step 5 for a second payload off ONE PERSISTED record, without
   re-invocation. Ends 1st.**
2. [MEETING_OUTPUT_DELIVERY_DISPATCH](../MEETING_OUTPUT_DELIVERY_DISPATCH/SKILL.md) — *dependency in-degree
   **2** / ordering **1** / backbone **1** — three counts, all true; out-degree 2.* **It performs the gate
   check ITSELF** at its §3, against the approval record as an operand — **two gates on one delivery**.
   Exactly-once as an **idempotent key**, per-destination independent state, fan-out with independent
   status, resolve-at-send-time holding nothing. **Owner of the ENCLOSING span, with FOUR edge-endpoint
   moments inside it. JOIN-SHAPED, NOT join-BEHAVED — a barrier here DEADLOCKS. Ends 3rd, AFTER the adapter,
   and its §7 is the composite's LAST finalize.**
3. [OUTBOUND_CHANNEL_ADAPTER](../OUTBOUND_CHANNEL_ADAPTER/SKILL.md) — *in-degree 1, out-degree 2.* The only
   member that actually **sends**. **SPLIT or ATTACH, NEVER TRUNCATE** — the suite's most exposed refusal,
   because a truncating adapter returns 200 while deleting the candour sections first. Authenticate at call
   time, hold nothing, honour rate limits, return a **concrete per-send result — *delivered/failed +
   provider message id***. Decides neither what to send nor where, and approves nothing. **Invoked at step
   2, once per target channel, INSIDE the dispatch's still-open span; its ONE finalize is read by TWO
   callers — step 3 as STATE, step 4 as EVIDENCE. Ends 2nd.**
4. [ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL](../ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL/SKILL.md) — *in-degree **3**,
   out-degree **0** — a **VALUE**.* The seven answerable questions, the **witness that delivery followed
   review and delivery control**, the **eight-category gap classifier** — *"a break is named, never silently
   tolerated"* — and *"Record. Perform nothing you record."* **JOIN-SHAPED, NOT join-BEHAVED: its three
   producers form a CHAIN. Invoked at step 6 by the E6 caller ALONE, STATICALLY DESIGNATED, exactly once.
   Ends 4th, CLOSES, and hands nothing forward.**

## Body

Deterministic, **one owning context** — `approve_and_deliver_report_delivery_context` — owning **all 6
callers, all 4 member invocations and all 6 guarantees**, with a lifetime of **the whole composite**. It
**must stay alive across the enclosed pair**: the dispatch's span is open from its §3 to its §7 and the
adapter's N per-destination invocations run inside it, so a context that ended between them would be the
**second ENTRY** refused as a loop at member grain. `contexts: 1`; `handoffGuaranteesRequired: 0` — there is
no inter-context edge, so there is no inter-context handoff to model.

**`deterministic: true`, and unusually strongly: the SCHEDULE is determined, not merely the result.** What
is determined — **the linearization** (unique, no free permutation to record); **which callers run**
(exactly the 6 generated ones, each exactly once, none conditional, none for a non-edge); **which members
are invoked and how often** (**4 of 4, exactly once each**, by an invoker fixed **in advance** for every one
of them — the trail's by **static designation**, not by arrival); and **what each caller does on discharge**
— three invoke a member (**E1 invokes two**; E2 invokes one, once per target channel; E6 invokes one) and
**three invoke NOTHING and STOP** (E3, E4, E5). **There is no third behaviour, no free choice inside a
caller, and no arrival-order trigger anywhere.** **The absence of a barrier is not a weakening of
determinism in a total order** — a barrier reconverges lanes, and this composite has one lane.

> **Steps are numbered E1…E6, the numbering every upstream file uses, and the numbering is a READING
> ORDER.** ***No step below is written as "step k finishes before step k+1 starts."*** That phrasing is
> false on the enclosed pair, contradicts E3, and would make the dispatch's §6–7 unperformable. **Every step
> names what is FINALIZED and what is READ, never a span boundary.**

1. [sync_edge_gate_to_dispatch_invocation_skill](edges/sync_edge_gate_to_dispatch_invocation_skill/SKILL.md)
   — **E1 `GATE → DISPATCH`**, guarantee **G1**; producer finalize **whole-span**, consumer read at **span
   entry (§3)**. **Invokes `HUMAN_REVIEW_APPROVAL_GATE`**, reads its **finalized** payloads, and then
   **invokes `MEETING_OUTPUT_DELIVERY_DISPATCH` DIRECTLY** — the only caller in the composite that invokes
   **two** members. **It OPENS THE ENCLOSING SPAN.** What is finalized and read: (a) **the approved
   (possibly edited) artifact envelope, carried WHOLE** — the gate *renders no content*; (b) **the auditable
   approval record**, written **BEFORE the outcome is routed**; (c) **the approve/edit routing.** **Payload
   (b) is a second payload, not a restatement of (a):** the dispatch **does not inherit** the gate's verdict,
   it performs the gate check **itself**, so **the record must be READABLE at dispatch time, not merely true
   earlier.** **Why the consumer is invoked directly and there is NO barrier here: a barrier would
   DEADLOCK** — E3's payload does not exist until the dispatch has itself run to its §5, so a wait-for-all
   at entry would block the production of the thing it waits for. Its two inbound edges are of **different
   KINDS** — a precondition read at span entry and a RETURN read mid-span — and **must not be read as a
   two-source join.** **No step exists for *reject*:** it is **F3**, targeting `ZOOM_REPORT_GENERATION`
   (27), and it **EXITS** the composite. **Ordered against:** nothing precedes it.
2. [sync_edge_dispatch_to_adapter_invocation_skill](edges/sync_edge_dispatch_to_adapter_invocation_skill/SKILL.md)
   — **E2 `DISPATCH → ADAPTER`**, guarantee **G2**; producer finalize **MID-SPAN (§4–5)**, consumer read at
   **span entry, once per target channel**. **Invokes `OUTBOUND_CHANNEL_ADAPTER` once per target channel,
   INSIDE the dispatch's still-open span.** What is finalized and read: (a) **the dispatched, approved
   artifact for ONE channel, handed WHOLE**, so the split/attach decision is made over the **entire document
   including the two candour sections at its back**; (b) **the destination reference — channel + target
   id**; (c) **the invocation as one unit of work per destination**, each with independent status. **This is
   the composite's ONLY mid-span producer finalize, and the claim is about a PAYLOAD, never about the
   producer having finished** — `claimsAboutOtherSpans -> none`. **ONE guarantee holding PER DESTINATION
   across N invocations:** N invocations of one member do not become N edges, N positions or N guarantees.
   **What must NOT be folded in:** the **credential** (a boundary input reaching both members independently
   at their own send/call time — the single most plausible mistake at this seam), the **channel's published
   limits**, the retry policy, and any authority to decide whether or what to send. **This step delegates an
   act, not a judgment.** **Ordered against:** it acts **inside** the span step 1 opened — **enclosure is
   nesting, not succession.**
3. [sync_edge_adapter_to_dispatch_invocation_skill](edges/sync_edge_adapter_to_dispatch_invocation_skill/SKILL.md)
   — **E3 `ADAPTER → DISPATCH`**, guarantee **G3**; producer finalize **whole-span (the adapter's)**,
   consumer read **MID-SPAN, into a still-open dispatch span (§6–7)**. **Invokes NOTHING — both members are
   already running.** It discharges its read and **STOPS.** What is finalized and read: **the concrete
   per-send result — *delivered/failed + provider message id* — one per send, per destination**, read as the
   **operand of a STATE transition**: what §6 moves each destination with (`queued → sent`, or
   `failed → retried` under the idempotent key) and what §7 audits. **Without this payload §6 and §7 are
   unperformable.** **This is the composite's ONLY mid-span consumer read** and it claims nothing about the
   other half's span — `claimsAboutOtherSpans -> none`. **Steps 2 and 3 are the two halves of ONE invocation
   and they do not contradict each other for exactly one reason — each claims only about its own payload.**
   The dispatch is **entered ONCE and exits ONCE**; **what is refused is not two moments but two ENTRIES.**
   **Why E3 is a step at all:** its *ordering force* was neutralized by the accepted invocation-grain
   reading; **its payload obligation was not touched** — the dispatch's own Bind table lists the returned
   send-result as a bound **INPUT owned by the adapter**. ***A classification is not an absence.***
   **Ordered against:** its read lands **between the dispatch's own steps**, inside the span step 1 opened.
4. [sync_edge_adapter_to_trail_invocation_skill](edges/sync_edge_adapter_to_trail_invocation_skill/SKILL.md)
   — **E4 `ADAPTER → TRAIL`**, guarantee **G4**; producer finalize **whole-span**, consumer read at **span
   entry**. **Invokes NOTHING — it discharges its read and STOPS. COVERAGE-ONLY.** What is finalized and
   read: **the SAME single adapter finalize as step 3, under a DIFFERENT description — as EVIDENCE**:
   *delivered/failed* **plus the provider message id**, the external system's own name for what it accepted,
   together with **the fact of the send having been attempted at all**. **ONE finalize, TWO guarantees —
   steps 3 and 4 are NOT merged. *Co-finalized is not merged.*** Step 3 reads a **state operand**; step 4
   reads **evidence** — and **a provider message id is not a state; the dispatch's vocabulary
   (`queued`/`sent`/`failed`) has no name for it at all.** ***A trail that could only say `sent` would be
   recording the pipeline's own opinion of itself.*** **Coverage still needs its own guarantee: waiting on
   step 6's payload entails nothing about this one's content — domination is not absorption.** **This caller
   invokes nothing and is still ENCLOSED, because enclosure is about WHEN it reads**: the adapter's finalize
   lands inside the dispatch's still-open span. ***"Pure read" is not a severability property.***
   **This step does NOT carry the composite's last finalize** — by the START order the natural guess lands
   here, and **it is wrong**. **Ordered against:** dischargeable when the adapter finalizes; must have
   discharged before the trail is invoked at step 6; **unordered against step 5.**
5. [sync_edge_gate_to_trail_invocation_skill](edges/sync_edge_gate_to_trail_invocation_skill/SKILL.md)
   — **E5 `GATE → TRAIL`**, guarantee **G5**; producer finalize **whole-span**, consumer read at **span
   entry**. **Invokes NOTHING — it discharges its read and STOPS. COVERAGE-ONLY.** What is finalized and
   read: (a) **the approval record** — reviewer identity, timestamp, decision, edits — the operand of *who
   reviewed*; (b) **the routing outcome** — *what was released*; (c) **the REVIEW half of the delivery
   precondition, carried with its timestamp.** **Steps 1 and 5 are TWO READS OF ONE PERSISTED OBJECT, not
   two copies of a message.** The approval record must be **durable, read back after write, and surviving
   the context that wrote it**; **the single owning context does NOT discharge that obligation and must not
   be read as discharging it** — the mechanism is `core/`'s, and a message model would defeat member 1's
   *record-before-route* guarantee outright. **WITNESS INDEPENDENCE, which no domination argument can
   touch:** if the trail learned that review happened only by being told so **along the delivery path**, it
   would be attesting an ordering **on the word of one of the things ordered**. **This read must be sourced
   from the producer's own record, DIRECTLY, and never relayed** — even though step 6's payload finalizes
   strictly later. *Record. Perform nothing you record.* **And steps 5 and 6 are the two halves of ONE
   ordering claim** — *"review **and** delivery control pass"* is **one** claim with **two preconditions on
   the same side of one send**, and **neither producer can supply the other's, because each is one of the
   things being ordered.** **Ordered against:** dischargeable the moment the gate finalizes — the earliest
   availability point in the composite; must have discharged before step 6; **unordered against step 4.**
6. [sync_edge_dispatch_to_trail_invocation_skill](edges/sync_edge_dispatch_to_trail_invocation_skill/SKILL.md)
   — **E6 `DISPATCH → TRAIL`**, guarantee **G6**; producer finalize **whole-span, at the dispatch's §7**,
   consumer read at **span entry**. What is finalized and read: (a) **the delivery audit**, preserving
   access class and retention class; (b) **the SELECTED DESTINATION SET and each destination's independent
   `queued`/`sent`/`failed` state** — the fan-out as a whole, which no single send result describes; (c)
   **the DELIVERY-CONTROL half of the precondition** — the dispatch's own gate-check, its idempotent send
   key, its per-destination state; (d) **the destinations that were NEVER ATTEMPTED.** **This is the
   composite's LAST finalize — not step 4's.** By the **END** order the last producer before the trail is
   the **dispatch**, because its §7 audit is written **FROM** what the adapter returned. **The START order
   is the wrong instrument for a finalization claim and is not used for one anywhere here.** This step is
   the fan-in's **sole delay-bearing arrival**: **`1 delay-bearing (E6) + 2 coverage-only (E5, E4) = 3`.** ✓
   **Payload (d) is what makes this step unmergeable, and it is the practical case:** when a Telegram or
   Discord token is absent, **no adapter call ever happens**, so no per-send result exists, so step 4
   carries *nothing at all* for that destination — **an adapter is structurally incapable of reporting a
   call that never occurred** — and the dispatch's own vocabulary cannot name it either, because
   ***a destination never attempted for want of a credential is a continuity rupture, not a delivery
   state.*** **Only the trail has vocabulary for it. This step is what turns *reported and not blocking*
   from a hope into an act.** **Then it invokes `ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL` EXACTLY ONCE — the
   single invoking caller at this consumer, STATICALLY DESIGNATED.** The trail resolves all seven questions,
   witnesses the ordering, names every break as exactly one gap category, and **CLOSES**; F5 leaves the
   composite. **Ordered against:** dischargeable at the dispatch's §7; performs the trail's invocation,
   which requires that steps 4 and 5 have already discharged. **It is the last step and it hands nothing
   forward.**

**Availability order of the three trail-inbound steps — the END order, and the only order any finalization
claim here is made against:** **E5** (the gate, 1st) · **E4** (the adapter, 2nd, **inside the dispatch's
still-open span**) · **E6** (the dispatch's §7, **the composite's LAST finalize**, delay-bearing, invokes
the trail). **Steps 4 and 5 are unordered against each other; both must have discharged before step 6
invokes the trail; no step waits on another's ARRIVAL, because nothing here is triggered by arrival.**

**How the ABSENCE of a barrier is expressed — six independent statements, any one of which is contradicted
by opening a ledger:**

1. **The *different groups* clause fails DECOMPOSITION-INDEPENDENTLY.** *A lane is a chain; a chain cannot
   hold two incomparable members; so a node's producers fall into different groups **iff** at least two are
   mutually incomparable.* **There is no antichain of size 2 anywhere in this graph** — largest antichain
   **1**, proved three ways. **The clause fails at EVERY node, unconditionally, in EVERY decomposition** —
   stronger than *"there is only one lane."*
2. **`ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL` (in-degree 3) is JOIN-SHAPED, NOT JOIN-BEHAVED.** All **3 of 3**
   producer pairs are comparable — `GATE < DISP`, `GATE < ADPT`, `DISP < ADPT`. **Its three producers are a
   CHAIN**, and its fan-in is **three sequential reads of three separately persisted artifacts — three
   points along one line, not three arms arriving together.** **A fan-in can span the whole height of an
   order and still be a chain, and a chain is not a barrier.**
3. **`MEETING_OUTPUT_DELIVERY_DISPATCH` (dependency in-degree 2) is JOIN-SHAPED, NOT JOIN-BEHAVED — and a
   barrier there DEADLOCKS.** Written into step 1, where a reader would install it, and into step 3, which
   owns the arc it would wait on.
4. **The arithmetic does not close if a barrier is added: `0 barriered + 6 unbarriered = 6`** — the edge
   file's row count. **A reader who opens a ledger has broken that sum.**
5. **The question *"then who invokes the shared consumer?"* is answered by STATIC DESIGNATION**, sound
   **because the producers are a chain**, so the last finalize is determinable in advance. The precedent is
   `meeting_open_and_invite`'s shared consumer — **NOT** `compose_report_content`'s undetermined-arrival
   ledger, which is named and explicitly **not imported**. `ledgersOpened: 0` · `barriersScoped: 0` ·
   `slots: 0` · `lanes: 1` · `fanOutPoints: 0`.
6. **There is no ledger, slot, lane or barrier vocabulary anywhere in this package to copy.** No caller
   defines a slot, marks a slot, evaluates a ledger or dispatches a lane.

**What the static designation costs, stated honestly: it is weak not because it is small but because it is
NON-LOCAL** — verifiable only from the **whole order**. That is precisely why it is safe here and only here:
**one context holds the whole order**, so *the single context is what makes the designation safe; the
designation does not make a boundary safe.*

**How the ENCLOSURE is expressed — as NESTING, in every statement that touches the pair:**

- **`OUTBOUND_CHANNEL_ADAPTER`'s entire lifetime is a SUB-INTERVAL of `MEETING_OUTPUT_DELIVERY_DISPATCH`'s.**
  Positions 2 and 3 are **a box inside a box**, not two adjacent boxes with a seam between them. There is no
  instant at which the dispatch has finished and the adapter has not started, nor the reverse.
- **At most two members are live at once, and they are NEVER PARALLEL.** Largest antichain **1**;
  `independentGroups: none`; **0 of 6 pairs incomparable**; maximum nesting depth **2**; **concurrency 0.**
  **Nothing in this composite runs side by side.**
- **The dispatch has FOUR edge-endpoint moments inside ONE span** — reads E1 at §3, **finalizes E2 MID-SPAN**
  at §4–5, **reads E3 MID-SPAN into a still-open span** at §6–7, finalizes E6 whole-span at §7 — and it is
  **entered ONCE and exits ONCE.**
- **The adapter's N per-destination invocations are intra-member iteration inside position 2's own span.**
  They never become a second position, a second lane or N guarantees.
- **The context's lifetime spans the enclosed pair.** A context that ended between them would be the refused
  second entry.

**How the INVERTED termination order is kept out of every step's wording — five ways:** (1) *"position k
finishes before position k+1 starts"* appears **in no step except as an explicitly named prohibition**;
(2) **every step names what is FINALIZED and what is READ, never a span boundary**, and each *ordered
against* line states an availability point or a nesting relation — never a completion; (3) **step 6 carries
the LAST finalize and step 4 says so from the other side**, so the natural wrong guess is refused at both
ends; (4) **the availability order above is the END order and is labelled as such** — the START order is
used for the step numbering and for nothing else; (5) **no step asserts any whole-span ordering across the
enclosed pair at all.**

**How the ONE owning context appears — as three things and nothing else:** (1) **a live frame the enclosed
pair lives inside** — a boundary there is **not costly, it is INEXPRESSIBLE**; (2) **a vantage point from
which the static designation is verifiable** — it is a property of the whole order, and **no party on one
side of a boundary could check it**; (3) **a place where every finalize is observed LOCALLY** — none of the
six is taken on trust, and *a fact about the interior of a frame is not sayable outside it*. **What one
context is NOT: it is not one durable store; it is not one credential scope — the context may see that a
credential RESOLVED, or that it was ABSENT, and may NEVER see what it was; and it is not a licence to
re-enter a member.**

**The one real cost, named rather than hidden: the witness and the witnessed share an owner.** The trail
attests an ordering between two acts its own context performed. **The mitigation is not a boundary** — a
trail in its own context would receive its payloads by handoff from the parties to the ordering, which is
**more relayed and less independent**. The mitigations are the ones written into the steps: **step 5 reads
the producer's own record and never the delivery path**; **step 4 carries the provider's own identifier
rather than the pipeline's `sent`**; **step 6 carries the destinations nobody could attempt.** **Three
payloads no participant could forge into a clean story.**

**Obligations the seal does not flatten:**

- **The three non-flattenings.** (1) **Steps 1 and 5 are two reads of ONE PERSISTED approval record** —
  durable, read-back-after-write, surviving the context that wrote it; **the single context does not
  discharge that durability obligation.** (2) **Steps 3 and 4 share ONE adapter finalize and are still TWO
  guarantees** — state operand vs. evidence. (3) **Step 2 is ONE guarantee holding per destination across N
  invocations.**
- **Four merges FAIL and are refused by name:** dropping E3 (*"only E2's return"* — its payload makes §6–7
  performable); merging E4 into E3 (*"one finalize"* — co-finalized is not merged); dropping E5 (the
  delivery path carries **none** of it, plus witness independence); dropping E6 (the adapter **cannot report
  a call that never occurred**, and E6 is the fan-in's only delay-bearing arrival). **E4 and E6 are
  individually redundant under the as-drawn relation and JOINTLY NON-REMOVABLE** — on this graph *redundant*
  does not mean *removable*. **The edge count is 6 under both readings, and 6 is the only figure that counts
  payloads.**
- **The refused relations are preserved by the ABSENCE of callers, not by an addressing wall.** **R1
  `GATE → ADAPTER` is the composite's most plausible false edge**: the gate produces **one approved
  artifact**, the adapter consumes **N per-channel dispatch units**, which do not exist until the dispatch
  creates them — ***there is no pair of endpoints where those are the same object.*** **R2 · R3
  (`→ GATE`)**: a failed send does not un-approve an artifact, and the gate captures exactly one decision.
  **R4 · R5 · R6 (`TRAIL → anything`)**: entitlement **AND clock** — ***a record answerable AFTER the run
  cannot be an input to an act performed INSIDE it***; **do not fabricate a forward successor to fill the
  terminus.** **F3** (*reject* → 27) **exits** and **F5** (trail → 10) **leaves**; neither is a step.
  ***A later reader must NOT treat the single owning context, or this seal, as permission to re-open any of
  them. They are settled non-edges, not missing steps. Edge-freeness is not independence, and a non-edge is
  not a boundary.***
- **Delivery is IRREVERSIBLE — this pipeline's second such act.** **A sent report cannot be unsent.** No
  re-send to "check"; no retry outside the idempotent key; **no reading HTTP 200 as evidence** — a
  truncating adapter returns 200 while deleting exactly the candour sections the pipeline spent five
  composites preserving, because `unsupported_claims` and `open_questions` sit at the **back** of the
  document and a ~2000-character cap does not know that. **Split or attach, never truncate.** Where the
  ceiling bites, the vocabulary is the trail's **`boundary`** gap category.
- **The delivery-claim ceiling is INHERITED and may not be raised.** **`delivered` in the strong sense is
  unrepresentable**; **an acceptance is the receiving server's OPEN two-branch obligation**; **a claim's
  subject is an ADDRESS, never a person.** No member here can learn that a delivery failed after the fact.
- **`unsupported_claims` and `open_questions` must reach the reviewer**, not be summarized away.
- **The 4 members are called UNCHANGED, exactly once each.** Every calling concern — finalize-then-read,
  per-payload finalize grain, which caller invokes a shared consumer, which caller re-reads a producer
  another caller invoked, which caller acts inside a span another caller opened — lives in a **caller**,
  never in a member. **No caller restarts a producer another caller invoked, and no caller invokes a
  consumer another caller invokes.**
- **No conditionals and no loops.** Nothing in the settled structure branches; *reject* is **F3 and exits**.
  Each member's own internal gates — the gate's default-closed posture, the dispatch's §3 gate-check, the
  adapter's never-truncate rule, the trail's gap classifier — belong to the **members**, not to the
  orchestration.
- **There is no capture step, no join-the-meeting step, no transcription step, no judgment step, no
  composing or formatting step, no credential step and no configuration step.**

## Execution layer

**This is a SCRIPT stage.** Runtime code lives in `core/`, **enclosed in this sealed composite folder by the
caller AFTERWARD, outside the `SKILL.md` closure**, exactly as for 통합 스킬 1 / 2a / 2b / 3 and unlike
통합 스킬 4 and 5. **`core/` is not a member and configuration flow is not an edge** — the four member
skills stay deliberately code-free concept/governance artifacts, and **no step in the Body above is a
`core/` step.** Secrets are **runtime-injected, never embedded**, and every credential VALUE is drawn from
통합 스킬 1's hub **at send/call time**, retaining nothing.

**What `core/` will hold — verified against this composite's suite entity at seal time, not copied
forward:**

| `core/` will hold | the member-stated discipline it implements |
|---|---|
| **the idempotent send key — computed, PERSISTED, checked before EVERY send** | member 2's exactly-once **rule**; unenforceable without durable state |
| **the per-destination state store** (`queued`/`sent`/`failed`, one row per destination) | *"no single shared result stands in for all of them"* |
| **backoff / retry timing** | the *rule* — retry transient failures, never duplicate — is member 2's |
| **rate-limit compliance and 429 handling** | mechanism; the published limits are the channel provider's, not the dispatch's |
| **the SMTP transport** — `smtp.gmail.com:587`, STARTTLS, app password from runtime injection | the operator's main channel |
| **the Telegram and Discord HTTP arms**, each degrading to a **NAMED GAP** when its token is absent | *reported and NOT blocking*; the gap category is member 4's |
| **credential resolution at send/call time from the injected environment, retaining nothing** | members 2 and 3 both forbid **holding** a credential |
| **character-limit arithmetic and the split / attach / chunk mechanics** | member 3 states the rule *never truncate*; the arithmetic is `core/`'s |
| **reading the recipient set** from 통합 스킬 2a's durable per-meeting run record | file I/O against a record this composite does not own |
| **writing the approval record and the delivery audit, with READ-BACK-AFTER-WRITE** | the record must survive the context that wrote it, or *record-before-route* is not enforceable |
| **a PREFLIGHT-STOP refusing to enter dispatch when no approval record is READABLE** | the executable form of member 1's **default-closed** posture |
| **assembling the seven answers as resolvable paths, and emitting exactly ONE gap category per break** | file-walk + classification mechanics; the seven questions and eight categories are member 4's vocabulary |

> **The sharpest constraint this stage puts on the composite: ONE OWNING CONTEXT IS NOT ONE DURABLE STORE.**
> The single context is where the six callers are sequenced. **The send key and the per-destination state
> store are `core/`'s PERSISTED objects, and the context's memory is not the record.** ***An idempotent key
> that exists only in an inference context is not idempotent — a retry from a fresh context re-sends.*** A
> reader who takes *single-context* as licence to hold delivery state in-context **has broken
> exactly-once.**

**And the ground that REVERSES here, conceded rather than smuggled.** 통합 스킬 4 and 5 refused a context
boundary partly because, having no `core/`, nothing would have noticed an unverifiable handoff. **This
composite HAS `core/`, so that ground is NOT available and is not used.** The single context stands on
**structural** grounds — the enclosure and the missing resume handle — which hold whether or not anything
could check them.

**The residual, which `core/` cannot enforce and which is the honest limit of this whole composite:**
***this composite's one irreversible act leaves the same external trace whether the discipline ran or not —
the message arrives either way. The evidence that it ran is what it did NOT send:*** the artifact **held**
while waiting for a human, the destination **not tried twice**, the message **split rather than truncated**,
the channel **named rather than silently skipped**, the **gap category recorded**. ***A run with nothing
held, nothing split and no gap named should be read as a run whose members never fired, not as a clean
one*** — and **there is no later stage to notice**, because this composite is the terminus and what the
trail could not say, nothing downstream will ask.

**What must be preserved if anything is ever attached to this composite:** membership, the edge set, the
**6 unbarriered guarantees**, the **absence of any barrier or ledger**, the **static designation of the E6
caller as the trail's sole invoker**, the **enclosure**, the **END order**, and **every refused relation**.

## Usage

**This package was originally sealed WITHOUT a runnable command block, and that was a defect:** an invoking
agent with no documented command reads `core/run.py` and improvises. The commands are below, and they are
the interface. Run them from the installed skill folder.

```bash
# 0a. what this stage needs, present or absent, and how to supply what is not.
#     Opens NO transport, approves nothing, sends nothing, writes nothing.
python -m core.run --preflight
python -m core.run --preflight --run-id <run> --artifact report.json --pdf report.pdf

# 0b. which runs 통합 스킬 2a settled — the recipient set is READ from these, never re-elicited
python -m core.run --list-runs

# 1. show the reviewer what the gate requires them to see, and STOP. Nothing is decided or sent.
python -m core.run --show --run-id <run> --artifact report.json

# 2. record the ONE explicit decision of an IDENTIFIED human. This writes the approval record.
python -m core.run --decide approve|reject|edit --reviewer "<name>" \
    --run-id <run> --artifact report.json [--note "..."]

# 3. deliver ONLY what was approved. REFUSES ENTRY if no approval record is readable.
#    --dry-run plans and shows the message without sending. Sending is IRREVERSIBLE.
python -m core.run --deliver --run-id <run> --artifact report.json [--pdf report.pdf] \
    [--dry-run] [--transcript-id trn_...] [--ai-run-id jset_...] \
    [--telegram-chat <chat_id>]... [--discord-webhook <url>]...

# 4. what has been sent under the persisted send key, and what has not
python -m core.run --status --run-id <run>
```

**START AT `--preflight` ON A MACHINE THAT HAS NOTHING SET UP.** One command, one pass. It says
**what this stage receives and from where** — the report compose_report_content (통합 스킬 5)
wrote, the PDF format_and_render_report (통합 스킬 6) rendered, and the run
meeting_open_and_invite (통합 스킬 2a) opened — and **what it produces and who reads it next**:
nothing reads it next, because this composite is the terminus.

Then it names **every required input, present or absent**, with what each is and what breaks
without it. **How to supply it** is added only for the absent ones. Specifically:

- **the run** is not a value to invent — it is a record meeting_open_and_invite already wrote,
  and the recipient set inside it is **never re-elicited here**;
- **an IDENTIFIED reviewer and their explicit decision** appear as a decision that **WILL BE
  DEMANDED**, with the flags that carry it. **This surface does not take that decision and does
  not stand in for it**; delivery stays closed until an approval record exists on disk, and the
  gate still performs its own check at dispatch entry;
- **SMTP is the BLOCKING credential group** — without it there is no destination this run can
  reach. **Telegram and Discord absent are NAMED GAPS and block nothing**;
- **the persisted send-key store** is reported by location and by whether it can be READ. It is
  what stops one message reaching a real person twice, and an unreadable store is said to be
  unreadable rather than treated as an empty one.

**It measures and reports.** It **opens no transport** — no SMTP connection, no HTTP request —
approves nothing, sends nothing, writes no file, creates no directory, and **touches the send-key
store only to read whether it exists and can be read**. **No credential VALUE is read for
reporting or printed**: every credential row says PRESENT or ABSENT and nothing else.

| flag | what it is |
|---|---|
| `--preflight` | name every input this stage needs — present or absent — what each is for, and how to supply the missing ones. Opens no transport, approves nothing, sends nothing |
| `--run-id` / `--meeting` | which run this delivery belongs to; `--meeting` finds it by meeting number instead |
| `--artifact` | the report artifact from 통합 스킬 5/6. JSON, or a text file read as one body |
| `--pdf` | the rendered file 통합 스킬 6 produced. **It is ATTACHED**, and the message body is a short covering note beside it |
| `--subject` | override the subject. Default: the artifact's own `title`, else the meeting topic, else a generic name — **never a kind token, a run id or an artifact id** |
| `--reviewer` | required with `--decide`. *"Someone approved it"* is refused; the reviewer is IDENTIFIED |
| `--dry-run` | plan the sends, print the exact subject and body, reserve nothing, send nothing |
| `--transcript-id` / `--ai-run-id` | supply the trail's questions 2 and 3 when the artifact does not carry them. Normally UNNEEDED: they are read from the artifact's own `source_transcript` / `source_run` (and the other spellings the pipeline has used). **Absent from both places, they stay a named gap — nothing is invented** |
| `--telegram-chat` / `--discord-webhook` | optional extra destinations, repeatable. A missing token makes the destination a **NAMED GAP**, never a block |

Environment, injected and never embedded: `SMTP_HOST` / `SMTP_USER` / `SMTP_PASSWORD` / `SMTP_FROM` (the
primary channel, and the only BLOCKING group), `SMTP_PORT` (not a secret; defaults to 587),
`TELEGRAM_BOT_TOKEN`, `DISCORD_BOT_TOKEN`, `DELIVERY_RUN_DIR` (approval record, send store, closed trail),
`MEETING_RUN_DIR` (where 통합 스킬 2a's run records live). All credential groups are governed by
통합 스킬 1 and drawn at send time.

**The message a recipient reads is a SHORT HUMAN NOTE** — what the document is, which meeting and when,
that it is attached, and its state where that is genuinely applicable. **The artifact is NEVER serialised
into the body, under any fallback.** This is the ATTACH branch of *SPLIT OR ATTACH, NEVER TRUNCATE*, not an
exception to it: nothing is trimmed, because the whole document is in the attached file. Where no rendered
file is supplied, the document's own PROSE travels in the message and the adapter splits it.

## Reporting

> **Tell the operator only what they must DECIDE and what is BLOCKED. Everything else goes to the run
> record.** Do not narrate internal reasoning, do not explain checks that passed, do not justify what was
> not done. A verdict nobody asked for is noise, and it buries the one line that mattered.

**ONE CARVE-OUT, AND IT IS REPORTED EVERY RUN, BEFORE THE WORK: THE FLOW.** What this stage
**receives and from which skill**, what it **produces**, and **which skill reads it next** — two or
three lines in, one or two out. Here the "next" line is that **nothing** reads it next: this skill
is the terminus. `core/preflight.py` already prints exactly those lines under *WHAT THIS STAGE
RECEIVES, AND FROM WHERE* and *WHAT THIS STAGE PRODUCES, AND WHO READS IT NEXT*; pass them on. **It
is orientation the operator needs in order to act, not narration about internal reasoning** — it is
neither a DECISION nor a BLOCK, and it is reported anyway. **It is not a licence to recite the rest
of the preflight.**

**NAME SKILLS BY THEIR SKILL NAME when speaking to the operator** — `compose_report_content`,
`format_and_render_report`, `meeting_open_and_invite`, `approve_and_deliver_report`. **The
`통합 스킬 N` numbers throughout this file are internal shorthand between the builder and the vault;
they mean nothing to someone receiving this pipeline.** They appear nowhere the operator can act on,
and the thing the operator will actually type is the name. A number may follow a name in parentheses
where it genuinely helps — `format_and_render_report (통합 스킬 6)` — but **a number must never
appear alone**.

Applied here, with one deliberate exception: **`--show` stays FULL.** The gate exists to put the evidence
in front of a human, and what the reviewer is shown IS the decision they must make — the grounding, the
unsupported claims, the open questions and the recipient set are the operator's business, not the run
record's. **`--deliver` and `--status` are short**: what was sent, to whom, what was blocked. `--dry-run`
additionally prints the subject and body, because deciding whether to send is exactly what a dry run is
for. The full dispatch record, the per-destination send store and the closed trail are written to
`DELIVERY_RUN_DIR` and are read from there.

## Boundary

- **Begins AFTER the report artifact exists and has been formatted** — 통합 스킬 6 hands over the `draft`,
  carrying 통합 스킬 5's content. **It does not compose, re-compose, format or re-format**, and an `edit`
  decision **records** the reviewer's edits rather than authoring them.
- **Ends when the TRAIL CLOSES — not merely when delivery is recorded.** The last act is the trail resolving
  its seven questions, witnessing that delivery followed **review and delivery control**, and naming every
  continuity break as exactly one gap category. **This is the only stage at which all seven questions are
  answerable, and the only one at which the backbone can terminate.**
- **It does not re-elicit, re-derive or extend the recipient set** — 통합 스킬 2a's address-keyed map, on
  disk, is the set. **It crosses the composite boundary; it crosses no edge and gets no caller.**
- **It does not own or drive the run's live control state and mints no resume handle** —
  `MEETING_REPORT_JOB_STATE` is not a member; the dispatch reports results **back** to it, and that report
  **leaves** the composite.
- **It does not learn that a delivery failed after the fact** — a DSN arrives minutes to days later, and
  **nothing is watching for it. `DELIVERY_FAILURE_RETURN_PATH` is a lone `SKILL.md` with no `core/` and no
  implementation anywhere in this vault: no bounce monitoring exists, so SILENCE AFTER A SEND GUARANTEES
  NOTHING.** Tell the operator that in one line rather than implying a branch a later process will close —
  it is open and unwatched. **The record does not move because of it:** `accepted` remains the ceiling,
  `delivered` remains unrepresentable, the subject remains an ADDRESS, and the trail's `terminal` gap
  category names the break exactly as it does now.
- **It does not mint, hold or govern credentials** (통합 스킬 1's); **does not set the human-review or
  consent posture** (`ZOOM_SECURITY_CONSENT_POLICY`'s — it **enforces** it); **does not build a review UI,
  define reviewer roles or configure storage**; **does not index evidence within a report**
  (`MEETING_REPORT_EVIDENCE_INDEX`'s); **does not regenerate on reject** (F3 exits toward
  `ZOOM_REPORT_GENERATION`).
- **It claims no person received anything, and it confers no correctness.** The gate *"cannot certify that
  the reviewer judged rightly"*; the dispatch *"cannot certify that the artifact was true or that anyone
  read it"*; the adapter cannot certify *"that the destination was the right one"*; and *"a complete,
  answerable trail can sit over a run whose report was wrong."*
- **It does not hand forward.** `precedes` = `none` and `sequenceNext` = `none` are **VALUES, not missing
  parts.** **No forward successor may be fabricated for F5 or F3.** **This composite terminates the
  pipeline.**

## Reported, not repaired

*Upstream observations carried forward rather than silently dropped. None changes any derived result, and
correcting an upstream entity file is a separate act.*

1. **The suite entity says *"two FeedbackLoopSet edges internal to the set"* and names only ONE (F4).**
   Caught by the edge step and correctly resolved — **F4 internal, F5 leaving, F3 exiting** — and
   re-confirmed by the sequence and workflow steps. **Carried for the fifth consecutive step. No file
   changed.**
2. **The redundancy DENOMINATOR shifts with the reading, and no upstream file states the shift.** *"3 of 6
   under Relation A, 2 of 5 under Relation B"* — the `5` counts **ordering-force arcs** (E3 carries none),
   the `6` counts **edges**. Both are correct; they measure different sets. **A later reader comparing them
   could conclude an edge went missing. It did not: the edge count is 6 under both readings, and 6 is the
   only figure that counts payloads.**
3. **The authoring run record's request snapshot says the composite *"ends when delivery is recorded"*,
   while the suite, agent and workflow entities put the end at the trail CLOSING.** The suite's reading is
   the later and the more specific and this seal follows it. **The snapshot is a request-time narrowing, not
   an error, and it is not edited.**
4. **The `core/` list in the workflow and agent entities is SHORTER than the suite's, and this seal follows
   the SUITE.** The suite's `core/`-vs-members table has **twelve** rows; the agent entity's paraphrase
   carries eleven, the workflow's ten. Both omit ***"assembling the seven answers as resolvable paths, and
   emitting exactly one gap category per break"***, and the workflow additionally folds *rate-limit / 429
   handling* into the backoff row. A paraphrase is not a deletion, so neither is an error of substance —
   but **the twelfth row is the executable form of member 4's own two refusals**, and dropping it silently
   would leave the terminus's mechanism unnamed at the only place mechanisms are named. **Both rows are
   restored in *Execution layer* above, against the suite. No upstream file was changed.**
5. **This composite's skill folder is `approve_and_deliver_report`, without a `_skill` suffix.** That
   matches all six composites sealed before it and matches the folder the caller-generation step already
   created and populated with `edges/`. **The folder name equals this file's `name:` field, which is the
   property the vault actually checks.** Recorded, not changed; changing it would orphan the six generated
   callers.
6. **No other discrepancy found.** The 4 members, the 6 edges with their 6 sync finalize-then-read
   guarantees (G1↔E1 … G6↔E6), the 6 callers, the 4 member invocations exactly once each, the 1 lane, the
   **0 barriers / 0 ledgers / 0 slots / 0 fan-out points**, the 1 mid-span finalize and 1 mid-span read, the
   fan-in decomposition **1 delay + 2 coverage = 3**, the accounting **`0 barriered + 6 unbarriered = 6`**,
   the unique linearization, the inverted END order and the single owning context were each matched against
   the upstream entity files and against the **6 caller folders on disk — 1:1 in every case, all 6 present,
   each leaf folder name equal to its `name:` field, and NONE modified by this step.**

## Links

- identity -> COMPOSITE
- producedBy -> composite_sealing_skill
- usesSkill -> composite_sealing_skill
- compositeEntity -> approve_and_deliver_report_composite.md
- workflow -> approve_and_deliver_report_workflow.md
- members ->
  [HUMAN_REVIEW_APPROVAL_GATE](../HUMAN_REVIEW_APPROVAL_GATE/SKILL.md),
  [MEETING_OUTPUT_DELIVERY_DISPATCH](../MEETING_OUTPUT_DELIVERY_DISPATCH/SKILL.md),
  [OUTBOUND_CHANNEL_ADAPTER](../OUTBOUND_CHANNEL_ADAPTER/SKILL.md),
  [ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL](../ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL/SKILL.md)
- edges ->
  [sync_edge_gate_to_dispatch_invocation_skill](edges/sync_edge_gate_to_dispatch_invocation_skill/SKILL.md),
  [sync_edge_dispatch_to_adapter_invocation_skill](edges/sync_edge_dispatch_to_adapter_invocation_skill/SKILL.md),
  [sync_edge_adapter_to_dispatch_invocation_skill](edges/sync_edge_adapter_to_dispatch_invocation_skill/SKILL.md),
  [sync_edge_adapter_to_trail_invocation_skill](edges/sync_edge_adapter_to_trail_invocation_skill/SKILL.md),
  [sync_edge_gate_to_trail_invocation_skill](edges/sync_edge_gate_to_trail_invocation_skill/SKILL.md),
  [sync_edge_dispatch_to_trail_invocation_skill](edges/sync_edge_dispatch_to_trail_invocation_skill/SKILL.md)
- nextSkill: none
- nextInput: none

_Provenance links (identity / producedBy / usesSkill) are written as PLAIN TEXT, not Markdown links, per the
vault convention — they would otherwise dangle out of the package at deploy time. **Cross-composite
references — 통합 스킬 1, 2a, 2b, 3, 4, 5, 6 and every sibling composite named anywhere above — are PLAIN
TEXT for the same reason and for a sharper one: a Markdown link to a sibling composite is followed by the
deployment closure walk and lands full duplicate copies of that composite inside this package.** Member
links and edge-caller links are in-package Markdown links that resolve within the sealed composite;
`compositeEntity` and `workflow` are the only `_entity/` references carried as Markdown links, following the
on-disk form of `compose_report_content`'s sealed SKILL, whose two `_entity/` links deployed cleanly because
their targets do not end in `SKILL.md` and are accounted for by residue class `_entity`. **`.claude` appears
in no Markdown link anywhere in this file.**_
