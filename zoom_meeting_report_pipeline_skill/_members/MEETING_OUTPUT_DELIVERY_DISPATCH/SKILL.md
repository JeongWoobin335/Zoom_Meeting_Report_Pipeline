---
name: MEETING_OUTPUT_DELIVERY_DISPATCH
description: "Get every APPROVED, delivery-ready meeting artifact to each of its selected outbound destinations EXACTLY ONCE -- select the destinations, delegate per-channel message shaping and authentication to OUTBOUND_CHANNEL_ADAPTER, resolve destination references (channel + target id) and credentials at SEND TIME via INTEGRATION_SECRET_MANAGEMENT while holding NO long-term credential, track each destination's delivery state (queued / sent / failed) independently, retry transient failures with backoff under an IDEMPOTENT send key so a retry never becomes a duplicate send, record a delivery audit preserving access class and retention class, and report delivery results back to MEETING_REPORT_JOB_STATE. This is the TERMINAL delivery-dispatch step (the system's step 7: send to Discord/Telegram/email); it dispatches ONLY artifacts that passed HUMAN_REVIEW_APPROVAL_GATE and never bypasses the gate. It is the SENDER, not the report-maker (27), not the approval gate (28), and not the channel-shaper (30): it renders no report content, makes no approval decision, shapes and authenticates no channel, and holds no credentials. Bound the span by line number first (zoom_identity_26 L6-L9 `## Identity`, L14-L20 `## Collected Facts`): this is a SINGLE-OWNER 28-line identity note that carries NO ids -- `send_result`/`delivery_state`/`dest_`/`retry_` occur 0 times and there is no lower_snake id token at all -- so bind what the operand names in PROSE (the approved artifact, the destination references + credentials resolved at send time, the per-channel shaping delegated to the adapter, the returned send-result), never an invented structure. Element 28 predicted this node would bind a `send_result`/`delivery_state` structure or a state vocabulary; on this operand the SENSE is right (it DOES own destination selection, delivery state, retry and audit and DOES name a queued/sent/failed state vocabulary) but the FORM is wrong -- they are named in prose, no structure or id is bound. And the sharpest catch is in the measurement: a case-insensitive `channel_` probe returns 3 hits that all MEAN the UPPERCASE neighbour NAME OUTBOUND_CHANNEL_ADAPTER, not a bound id -- a token count is not a sense. What a handoff predicts (a structure) and what an operand binds (a prose vocabulary) are two claims; what a probe counts and what a token means are two more. Check approval BEFORE selecting a destination (L16). Resolve references + credentials at send time and hold nothing (L17/L28). Delegate per-channel shaping + auth to OUTBOUND_CHANNEL_ADAPTER (L17). Drive each destination through queued/sent/failed under an idempotent send key with backoff so a retry converges to ONE delivery (L18). Record a delivery audit preserving access + retention class and report results back to MEETING_REPORT_JOB_STATE (L18/L24). One artifact may fan out to many destinations, each with independent status (L19). On the incoming side this node is SIMPLE (`follows` = HUMAN_REVIEW_APPROVAL_GATE 28 via B30, its ONE real incoming relation, coinciding with `sequencePrevious`); on the forward side it is SIMPLE (`precedes` = OUTBOUND_CHANNEL_ADAPTER 30 via B31). The subtlety is an INBOUND feedback edge: the adapter (30) returns a send-result BACK into this node as F4 (FeedbackLoopSet), which is NOT a `follows`/incoming backbone relation -- do not read an inbound feedback edge as a second incoming edge; a decision's or channel's edge count is not the backbone relation count. Produce NO report content, per-channel shaping, authentication, held credential, or run-state ownership (`## Boundary` L26-L28). Use whenever an approved pipeline artifact must be delivered exactly once to one or more channels with per-destination state, idempotent retry, and a delivery audit. Central refusal: the dispatch guarantees EXACTLY-ONCE delivery, per-destination STATE, the AUDIT, and the approval-gating -- never that the delivered artifact's CONTENT is CORRECT or that a recipient acted on it; it makes delivery exactly-once and accountable, it does not make the content true. Not the generator (27), not the approval gate (28), not the channel adapter (30), not the secret store (INTEGRATION_SECRET_MANAGEMENT), not the run-state owner (MEETING_REPORT_JOB_STATE)."
---

# MEETING_OUTPUT_DELIVERY_DISPATCH

Get every **approved, delivery-ready meeting artifact** to each of its selected outbound destinations
**exactly once** — selecting the destinations, delegating per-channel shaping and authentication to
OUTBOUND_CHANNEL_ADAPTER, resolving references and credentials at send time (holding none), tracking each
destination's delivery state (queued / sent / failed) independently, retrying transient failures with
backoff under an idempotent send key so a retry never duplicates, recording a delivery audit preserving
access class and retention class, and reporting results back to MEETING_REPORT_JOB_STATE. This is the
terminal delivery-dispatch step, the system's step 7 (send to Discord/Telegram/email).

This node is not a generator, not an approval gate, and not a channel adapter. It is the ACT of getting an
approved artifact to every recipient exactly once, with tracked per-destination state and an audit. Its
value is that an approved artifact actually reaches its destinations once each, that every outcome is on the
record, and that no transient retry ever becomes a duplicate send. **The node is the exactly-once,
audited-dispatch discipline made a step.**

## The ordering rule

**Check the gate before selecting a destination; resolve credentials at send time and hold nothing; make
every send idempotent so a retry converges to one delivery; and audit and report each outcome — binding what
the operand names in prose, never an invented structure.**

Element 28 predicted this node would bind a `send_result`/`delivery_state` structure or a state vocabulary.
This node's own admitted source (zoom_identity_26) names its delivery-state vocabulary in prose and binds no
ids at all. A dispatcher built from the invented `send_result` structure imports a form the source never
uses; a dispatcher built from the operand tracks the prose state the source actually names and is defined by
what it must DO. **The disambiguation here is NAMING-vs-BINDING — a state vocabulary named in prose is not a
structure bound as an id — AND COUNT-vs-SENSE — a probe's hit count is not a bound id — and that is the
work.**

## 1 — Bound by line number. Never by document, never by token.

- **primary:** zoom_identity_26 **L6–L9** (`## Identity`), the routing sentence at **L8**; unit hash
  `104160fcd8d15e0e8805b6f8a0ed02e5`.
- **admitted secondary:** `## Collected Facts` **L14–L20** (approval-gate precondition **L16**,
  credential/shaping resolution **L17**, per-destination status / idempotent send keys / backoff retry /
  delivery audit **L18**, fan-out **L19**); `## Relevance` **L21–L25** (step-7 send role **L23**, report back
  to job state **L24**); `## Boundary` **L26–L28**.

**This is a SINGLE-OWNER 28-line note with NO ids.** Measured across the whole document: `send_result`,
`delivery_state`, `dest_`, `destination_`, `retry_`, `audit_` each occur **0** times, and there is **no
`lower_snake` id token at all**. The one case-insensitive `channel_` hit (**×3**) is the UPPERCASE neighbour
NAME `OUTBOUND_CHANNEL_ADAPTER` (L12/L17/L28), not a bound id.

> **Test:** if you are about to bind `send_result` (the structure element 28 predicted) or a `delivery_state`
> enum as this node's input, you invented a form this operand does not carry; and if you file `channel_` ×3
> as a bound id, you counted an UPPERCASE neighbour NAME. This node's inputs are the prose things at
> L8/L17/L18: the approved artifact, the destination references + credentials resolved at send time, the
> per-channel shaping delegated to the adapter, and the returned send-result.

## 2 — Bind what the operand names. Record the prediction's refutation beside them.

**Bind** (L8, L16, L17, L18):

| input | form | owner |
|---|---|---|
| the approved, delivery-ready artifact | a report artifact that passed the gate | ZOOM_REPORT_GENERATION (27), approved by HUMAN_REVIEW_APPROVAL_GATE (28) via B30 |
| the destination references + credentials | channel + target id, resolved at send time | INTEGRATION_SECRET_MANAGEMENT (ManualReview) |
| the per-channel shaping + auth | delegated per channel | OUTBOUND_CHANNEL_ADAPTER (30) via B31 |
| the returned send-result | a per-destination outcome fed back | OUTBOUND_CHANNEL_ADAPTER (30) via F4 (feedback) |

**State beside it:** element 28's seal predicted this node binds a `send_result`/`delivery_state` structure
or a state vocabulary.

**Write all rows:**

| probe | result in this node's span (zoom_identity_26, 28 lines) |
|---|---:|
| `send_result` / `delivery_state` (the structure element 28 predicted) | **0 / 0** |
| `dest_` / `destination_` / `retry_` / `audit_` (a delivery id vocabulary) | **0 / 0 / 0 / 0** |
| any `lower_snake` id token at all (`\b[a-z]+_[a-z_]+\b`) | **0** |
| *case-insensitive* `channel_` | **3 — all the UPPERCASE neighbour NAME `OUTBOUND_CHANNEL_ADAPTER`, NOT a bound id** |

**Element 28's hypothesis is right in SENSE and wrong in FORM — and the id probe itself needed reading for
sense.** The operand DOES own destination selection, delivery state, retry and audit, and DOES name a
queued/sent/failed state vocabulary; but it binds them as PROSE, not as a `send_result` structure or a
`delivery_state` id. And the `channel_` probe's 3 hits MEAN an UPPERCASE neighbour NAME, not an id. **What
crosses in is a DUTY, stated in prose — gate, select, resolve-at-send-time, delegate, track-state,
retry-idempotently, audit, report. The dispatch is defined by what it must DO, not by a structure a
downstream implementation will realize. What the handoff predicted and what the operand binds are two claims;
what a probe counts and what a token means are two more; a vocabulary can be NAMED without being BOUND.**

**Never re-order the chain.** The order 28→29→30 is Stage-3's sealed decision. What is refuted is a
prediction about this node's FORM, not the position of any edge.

## 3 — Check the gate. Select nothing for an unapproved artifact.

Admit the delivery-ready artifact only if it passed
`HUMAN_REVIEW_APPROVAL_GATE` (28, this node's real `follows`
source, B30). Enforce the precondition (**L16**): *"only artifacts that passed HUMAN_REVIEW_APPROVAL_GATE are
dispatched; the gate is never bypassed."* **There is no path from an unapproved artifact to any destination.**

## 4 — Select destinations and fan out. Each with independent status.

Resolve *"destination selection"* (**L8**) and honour the fan-out (**L19**): *"a single artifact may fan out
to multiple destinations, each with independent status."* Create one unit of work per destination; **no
single shared result stands in for all of them.**

## 5 — Resolve at send time. Hold nothing. Delegate shaping to the adapter.

Resolve *"destination references (channel + target id) and credentials … at send time via
INTEGRATION_SECRET_MANAGEMENT"* (**L17**) and hold **no** long-term credential (**L28**). Delegate
*"channel-specific message shaping and auth … to OUTBOUND_CHANNEL_ADAPTER"* (**L17**): invoke the adapter
(30) to shape and authenticate per channel. **This node owns WHICH destination and the state; the adapter
owns HOW the message is shaped and authenticated.**

## 6 — Drive each destination through its state under an idempotent key. Never duplicate.

Drive each destination through the operand's prose state vocabulary (**L8/L18**): **queued → sent**, or
**failed → retried** with backoff. Use an *"idempotent send key"* (**L18**) so a transient retry converges to
exactly ONE delivery per destination. Record the measurement beside the state: `send_result` /
`delivery_state` / `dest_` / `retry_` = 0, no `lower_snake` id token at all, and the `channel_` ×3 hits are
the UPPERCASE neighbour NAME — **the state is named in prose, no structure is bound.**

## 7 — Record a delivery audit. Report results back.

Record a *"delivery audit preserving access class and retention class"* (**L18**) for each delivery, and
*"report delivery results back to
`MEETING_REPORT_JOB_STATE`
for the run's audit trail"* (**L24**). Every dispatch leaves an audit and a report back; nothing's outcome is
lost.

## 8 — Keep the edges honest. One incoming, one forward, one inbound feedback.

On the INCOMING side this node is SIMPLE: it `follows` exactly ONE real incoming backbone edge,
`HUMAN_REVIEW_APPROVAL_GATE` (28, **B30**), and
`sequencePrevious` coincides with it. On the FORWARD side it is SIMPLE: its ONE forward edge is `precedes
OUTBOUND_CHANNEL_ADAPTER` (30, **B31**); `sequenceNext` coincides.

> The subtlety is an INBOUND FEEDBACK edge: the adapter (30) — the very node this node PRECEDES — *"returns a
> send result"* BACK into dispatch, an inbound edge classified into the FeedbackLoopSet (**F4**), off the
> forward line. **Do not read F4 as a second `follows`.** Two edges touch node 30 (the forward B31 and the
> feedback F4), but only ONE is a backbone relation (`precedes`, B31). **An edge that arrives is not
> necessarily an incoming backbone relation — a count is not a sense.** This is the mirror of node 28's
> outgoing decision fork, read from the incoming/feedback side. Node 30's identity does not exist yet, so a
> forward pointer resolves to its Stage-3 block, not a dangling identity link.

## 9 — The end-to-end test. The only step that produces a fact.

Take one approved artifact with two destinations and follow it:

1. was the artifact confirmed gate-passed before any destination was selected, and did it fan out to both
   destinations with independent status?
2. were credentials resolved at send time (nothing held), shaping delegated to the adapter, and did each
   destination move through queued → sent (or failed → retried under an idempotent key with backoff) with NO
   duplicate send?
3. is there a delivery audit preserving access class and retention class, and were the per-destination
   results reported back to MEETING_REPORT_JOB_STATE — with NO report content generated and NO channel shaped
   or authenticated here?

**All three answer ⇒ an exactly-once, audited, gate-respecting dispatch. Any silent ⇒ an unapproved or
duplicated send, a lost destination outcome, or a credential held that must never be.**

> **Steps 1–8 configure a dispatcher. Step 9 is the only one that produces a fact.** A dispatcher's failure
> mode is one that LOOKS successful: a send fired, no error surfaced, the artifact "went out" — while it was
> sent twice because the retry was not idempotent, or it was dispatched for an artifact that skipped the
> gate, or a destination's outcome was lost so no audit exists. No error-absence check catches it. **Run the
> test against the gate check, the send-time credential resolution, the idempotent per-destination state, the
> delivery audit, and the report back — not the absence of an error.**

## What this is not

- **not the generator** — `ZOOM_REPORT_GENERATION` (27) produces
  the delivery-ready artifact and *"does no sending"* (L28); this node sends an already-approved one;
- **not the approval gate** — `HUMAN_REVIEW_APPROVAL_GATE`
  (28, this node's real `follows` source) makes the approve/reject/edit decision; this node enforces the
  precondition but makes no decision;
- **not the channel adapter** — `OUTBOUND_CHANNEL_ADAPTER` (30) performs *"per-channel message shaping or
  authentication"*; the `## Boundary` forbids that here — this node selects the destination and owns the send
  state;
- **not the secret store** — `INTEGRATION_SECRET_MANAGEMENT` (a ManualReview node) resolves references and
  credentials at send time; this node holds none;
- **not the run-state owner** — `MEETING_REPORT_JOB_STATE` (11) owns the durable run state; this node reports
  results back to it.

## Central refusal

**The dispatch guarantees EXACTLY-ONCE delivery, per-destination STATE, the AUDIT, and the approval-gating —
never that the delivered artifact's CONTENT is CORRECT, or that a recipient acted on it.**

This node can deliver an approved artifact exactly once to each destination, track each outcome as its own
state, retry transiently without duplicating, and record a delivery audit — reporting results back to the
job state. **It cannot certify that the artifact was true or that anyone read it.** The artifact it sends was
approved, not proven; the delivery it records happened, but the recipient's response is not its to know.

> **So never ask of a delivered artifact "is it correct?" — ask "was it gate-passed before selection, was
> each destination delivered exactly once under an idempotent key, is every outcome audited and reported
> back, and were shaping and credentials left to the adapter and the secret store?"** A delivery dispatch
> makes delivery exactly-once and accountable. Correctness of the content, and the recipient's response, are
> claims no dispatcher can hold, and this one does not pretend otherwise.

## Derivation

`MEETING_OUTPUT_DELIVERY_DISPATCH` → `_goal/meeting_output_delivery_dispatch_goal.md`
→ `_task/meeting_output_delivery_dispatch_task.md`
→ `_knowledge/meeting_output_delivery_dispatch_knowledge.md`
→ `_method/meeting_output_delivery_dispatch_method.md`
→ this skill.

Identity: `_identity/MEETING_OUTPUT_DELIVERY_DISPATCH.md`.
Stage-4 closure artifact:
`stage4_29_meeting_output_delivery_dispatch_concept_to_skill_closure_artifact.md`.
