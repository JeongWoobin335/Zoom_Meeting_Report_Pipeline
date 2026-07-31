---
name: OUTBOUND_CHANNEL_ADAPTER
description: "Render ONE dispatched, approved meeting artifact into ONE specific outbound channel's NATIVE message and send it within that channel's constraints -- map the artifact to the channel's payload shape and honour its size/format limits (Telegram Bot API text ~4096 chars, Discord ~2000 chars with embeds/attachments), splitting or attaching rather than truncating; handle attachments and oversize content by the channel's file rules (link or chunk); authenticate the channel with its own mechanism (bot token) resolved AT CALL TIME via INTEGRATION_SECRET_MANAGEMENT while holding NO credential; respect the channel's rate limits; and return a concrete per-send RESULT (delivered/failed + provider message id) to the dispatcher. Channels: Discord bot, Telegram bot, email/SMTP, or a generic webhook. This is the PER-CHANNEL ADAPTER CONTRACT, invoked by MEETING_OUTPUT_DELIVERY_DISPATCH once per target channel; it does NOT decide whether or what to send, does NOT decide routing, retry policy, or which destinations receive an artifact (that is MEETING_OUTPUT_DELIVERY_DISPATCH 29), does NOT decide approval (that is HUMAN_REVIEW_APPROVAL_GATE 28), and stores NO credentials. It is the CHANNEL-SHAPER, not the dispatcher (29), not the report-maker (27), not the approval gate (28), and not the secret store (INTEGRATION_SECRET_MANAGEMENT). Bound the span by line number first (zoom_identity_27 L6-L9 `## Identity`, L15-L21 `## Collected Facts`): this is a SINGLE-OWNER 29-line identity note that carries NO ids -- `send_result`/`message_`/`dest_`/`retry_`/`result_` occur 0 times and there is no lower_snake id token at all -- so bind what the operand names in PROSE (the approved artifact for one channel, the channel's message model and limits, the call-time credential, the returned per-send result), never an invented structure. Element 29 predicted this node would bind a `channel`/`message`/`send_result` structure or a per-channel adapter vocabulary; on this operand the SENSE is right (it IS the channel-shaper -- it maps one artifact to one channel's payload within its limits, authenticates, respects rate limits, and returns a result) but the FORM is wrong -- they are named in prose, no structure or id is bound. And the probe trap element 29 warned of fires here too: a case-insensitive `channel_` probe returns 2 hits that both MEAN the UPPERCASE self/neighbour NAME OUTBOUND_CHANNEL_ADAPTER (L1 title, L8), not a bound id -- a token count is not a sense. What a handoff predicts (a structure) and what an operand binds (a prose vocabulary) are two claims; what a probe counts and what a token means are two more. Shape to the channel's limit BEFORE sending, splitting or attaching not truncating (L17). Handle attachments/oversize by the channel's file rules (L20). Authenticate with a call-time credential held nowhere and respect the channel's rate limits (L18/L29). Return a delivered/failed + provider-message-id result to the dispatcher (L19). Decide neither what to send nor where; approve nothing (L19/L29). On the incoming side this node is SIMPLE (`follows` = MEETING_OUTPUT_DELIVERY_DISPATCH 29 via B31, its ONE real incoming relation, coinciding with `sequencePrevious`); on the forward side it is SIMPLE (`precedes` = ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL 31 via B32). The subtlety is an OUTBOUND feedback edge: this node returns a send-result BACK to dispatch (29) as F4 (FeedbackLoopSet), which is NOT a `precedes`/forward backbone relation -- do not read an outbound feedback edge as a second forward edge; a channel's edge count is not the backbone relation count. Use whenever one approved pipeline artifact must be rendered into one channel's native message and sent within that channel's limits, authenticated and rate-compliant, with a per-send result returned. Central refusal: the adapter guarantees CORRECT per-channel SHAPING, AUTHENTICATION, RATE-COMPLIANCE, and a returned RESULT -- never that the delivered artifact's CONTENT is CORRECT, that the routing was right, or that a recipient acted on it; it makes one channel's send correctly shaped and answerable, it does not make the content true or choose the destination. Not the dispatcher (29), not the generator (27), not the approval gate (28), not the secret store (INTEGRATION_SECRET_MANAGEMENT), not the continuity record (ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL 31)."
---

# OUTBOUND_CHANNEL_ADAPTER

Render one **dispatched, approved meeting artifact** into **one specific outbound channel's native message**
and send it **within that channel's constraints** — mapping the artifact to the channel's payload shape and
honouring its size and format limits (Telegram ~4096, Discord ~2000; split or attach, never truncate),
handling attachments and oversize content by the channel's file rules (link or chunk), authenticating the
channel with a bot token resolved at call time (holding none), respecting the channel's rate limits, and
returning a concrete per-send result (delivered / failed + provider message id) to the dispatcher. This is the
per-channel adapter contract, invoked by MEETING_OUTPUT_DELIVERY_DISPATCH once per target channel.

This node is not a dispatcher, not a report generator, and not an approval gate. It is the ACT of rendering
one approved artifact into one channel's native message and answering with a result. Its value is that one
approved artifact reaches one channel correctly shaped, authenticated, and rate-compliant, and that the
dispatcher gets back a result it can record. **The node is the shape-one-artifact-to-one-channel-and-return-a-
result discipline made a step.**

## The ordering rule

**Map the artifact to the channel's payload shape within its limits (split or attach, never truncate) before
sending; resolve the channel credential at call time and hold nothing; respect the channel's rate limits;
return a delivered/failed + provider-message-id result; and select no destination and decide no approval —
binding what the operand names in prose, never an invented structure.**

Element 29 predicted this node would bind a `channel`/`message`/`send_result` structure or a per-channel
adapter vocabulary. This node's own admitted source (zoom_identity_27) names its per-channel vocabulary in
prose and binds no ids at all. An adapter built from the invented `send_result` structure imports a form the
source never uses; an adapter built from the operand shapes to the prose limits the source actually names and
is defined by what it must DO. **The disambiguation here is NAMING-vs-BINDING — a per-channel vocabulary named
in prose is not a structure bound as an id — AND COUNT-vs-SENSE — a probe's hit count is not a bound id — and
that is the work.**

## 1 — Bound by line number. Never by document, never by token.

- **primary:** zoom_identity_27 **L6–L9** (`## Identity`), the contract sentence at **L8**; unit hash
  `22537988c15c32ee932fa7894a1a9e8c`.
- **admitted secondary:** `## Collected Facts` **L15–L21** (per-channel message model and limits **L17**,
  per-channel auth / rate limits / send-time credential supply **L18**, per-send result + *"does not decide
  whether or what to send"* **L19**, attachment/oversize handling **L20**); `## Relevance` **L22–L26**
  (realizes the actual Discord/Telegram send **L24**, invoked once per target channel **L25**); `## Boundary`
  **L27–L29**.

**This is a SINGLE-OWNER 29-line note with NO ids.** Measured across the whole document: `send_result`,
`message_`, `dest_`, `destination_`, `retry_`, `audit_`, `result_` each occur **0** times, and there is **no
`lower_snake` id token at all**. The one case-insensitive `channel_` probe returns (**×2**) the UPPERCASE
self/neighbour NAME `OUTBOUND_CHANNEL_ADAPTER` (L1 title, L8 identity sentence), not a bound id.

> **Test:** if you are about to bind `send_result` (the structure element 29 predicted) or a `message_` field
> as this node's input, you invented a form this operand does not carry; and if you file `channel_` ×2 as a
> bound id, you counted an UPPERCASE self/neighbour NAME. This node's inputs are the prose things at
> L8/L17/L18/L19: the approved artifact for one channel, the channel's message model and limits, the call-time
> credential, and the returned per-send result.

## 2 — Bind what the operand names. Record the prediction's refutation beside them.

**Bind** (L8, L17, L18, L19):

| input | form | owner |
|---|---|---|
| the dispatched, approved artifact (for one channel) | a report artifact, handed once per target channel | MEETING_OUTPUT_DELIVERY_DISPATCH (29) via B31 |
| the target channel + its message model/limits | Discord bot / Telegram bot / email-SMTP / webhook; ~4096 / ~2000 char limits | the channel provider (Discord/Telegram docs) |
| the channel credential | bot token, resolved at call time, held nowhere | INTEGRATION_SECRET_MANAGEMENT |
| the returned send-result | delivered/failed + provider message id, per send | returned BY this node TO the dispatcher (29) via F4 (feedback) |

**State beside it:** element 29's seal predicted this node binds a `channel`/`message`/`send_result` structure
or a per-channel adapter vocabulary.

**Write all rows:**

| probe | result in this node's span (zoom_identity_27, 29 lines) |
|---|---:|
| `send_result` / `message_` (the structure element 29 predicted) | **0 / 0** |
| `dest_` / `destination_` / `retry_` / `audit_` / `result_` (a delivery/result id vocabulary) | **0 / 0 / 0 / 0 / 0** |
| any `lower_snake` id token at all (`\b[a-z]+_[a-z_]+\b`) | **0** |
| *case-insensitive* `channel_` | **2 — both the UPPERCASE self/neighbour NAME `OUTBOUND_CHANNEL_ADAPTER`, NOT a bound id** |

**Element 29's hypothesis is right in SENSE and wrong in FORM — and the id probe itself needed reading for
sense.** The operand IS the channel-shaper: it maps one artifact to one channel's payload within its limits,
authenticates, respects rate limits, and returns a result; but it binds them as PROSE, not as a `channel`
structure, a `message_` field, or a `send_result` id. And the `channel_` probe's 2 hits MEAN the UPPERCASE
self/neighbour NAME, not an id. **What crosses in is a DUTY, stated in prose — shape-to-channel, authenticate,
respect-limits, send, return-result. The adapter is defined by what it must DO, not by a structure a
downstream implementation will realize. What the handoff predicted and what the operand binds are two claims;
what a probe counts and what a token means are two more; a vocabulary can be NAMED without being BOUND.**

**Never re-order the chain.** The order 29→30→31 is Stage-3's sealed decision. What is refuted is a prediction
about this node's FORM, not the position of any edge.

## 3 — Shape one artifact to one channel's payload. Honour its limits. Never truncate.

Map the dispatched, approved artifact to the channel's native message model (**L8/L17**): *"maps one artifact
to the channel's payload shape and splits or attaches as needed,"* because *"each channel has a distinct
message model and limits — e.g. Telegram ~4096 characters, Discord ~2000."* **Split or attach rather than
truncating content to fit.**

## 4 — Handle attachments and oversize content by the channel's file rules.

Follow each channel's file rules (**L20**): *"attachments/large artifacts follow each channel's file rules;
oversize content is linked or chunked per channel."* Large or attached content is **linked or chunked**, not
dropped.

## 5 — Authenticate at call time. Respect the rate limit. Hold nothing.

Authenticate with the channel's mechanism (**L18**): *"each channel authenticates differently (bot token)."*
Resolve the credential *"at call time … via INTEGRATION_SECRET_MANAGEMENT"* (**L18**) and hold **no**
credential (**L29**). Respect *"its own rate limits the adapter must respect"* (**L18**). **This node consumes
a credential at call time; it does not store one.**

## 6 — Send. Return a concrete per-send result.

Send the shaped, authenticated message for the one channel, and return the per-send result (**L19**): *"a
per-send result (delivered/failed + provider message id) to the dispatcher."* Record the measurement beside
the send: `send_result` / `message_` / `dest_` / `retry_` / `result_` = 0, no `lower_snake` id token at all,
and the `channel_` ×2 hits are the UPPERCASE self/neighbour NAME — **the result is named in prose, no
structure is bound.** **The dispatcher records the outcome from this result; this node does not own the
outcome.**

## 7 — Decide neither what to send nor where. Approve nothing.

Honour the `## Boundary` (**L29**): the adapter *"does not decide routing, retry policy, or which destinations
receive an artifact (that is
`MEETING_OUTPUT_DELIVERY_DISPATCH`), and it does not
decide whether an artifact is approved (that is HUMAN_REVIEW_APPROVAL_GATE),"* and (**L19**) *"does not decide
whether or what to send."* End at the shaped, authenticated, rate-compliant send and the returned result.
Select no destination, set no retry policy, make no approval decision, and retain no credential.

## 8 — Keep the edges honest. One incoming, one forward, one outbound feedback.

On the INCOMING side this node is SIMPLE: it `follows` exactly ONE real incoming backbone edge,
`MEETING_OUTPUT_DELIVERY_DISPATCH` (29, **B31**), and
`sequencePrevious` coincides with it. On the FORWARD side it is SIMPLE: its ONE forward edge is `precedes
ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL` (31, **B32**); `sequenceNext` coincides.

> The subtlety is an OUTBOUND FEEDBACK edge: this node — invoked by dispatch (29) — *"returns a send result"*
> BACK to dispatch, an outbound edge classified into the FeedbackLoopSet (**F4**), off the forward line and
> pointing BACK toward 29. **Do not read F4 as a second `precedes`.** Two edges connect this node and node 29
> (the incoming backbone B31 and the outbound feedback F4), but only ONE is a backbone relation (`follows`,
> B31). **An edge that departs toward a predecessor is not a forward backbone relation — a count is not a
> sense.** This is the mirror of node 29's inbound feedback edge, read from the outbound/feedback side. Node
> 31's identity does not exist yet, so a forward pointer resolves to its Stage-3 block, not a dangling
> identity link.

## 9 — The end-to-end test. The only step that produces a fact.

Take one approved artifact and one target channel (say Discord) and follow it:

1. was the artifact mapped to the channel's payload shape within its size/format limit (split or attached,
   not truncated), and were attachments/oversize content handled by the channel's file rules (linked or
   chunked)?
2. was the channel authenticated with a credential fetched at call time and held nowhere, and were the
   channel's rate limits respected?
3. was a concrete per-send result (delivered/failed + provider message id) returned to the dispatcher — with
   NO destination selected, NO retry policy set, NO approval decided, and NO credential retained here?

**All three answer ⇒ a correctly-shaped, authenticated, rate-compliant, answered send. Any silent ⇒ a
truncated or mis-shaped message, a throttled or unauthenticated channel, a retained credential, or a send the
dispatcher cannot record.**

> **Steps 1–8 configure an adapter. Step 9 is the only one that produces a fact.** An adapter's failure mode
> is one that LOOKS successful: a request returned 200, the message "went out" — while the report was
> truncated past the channel's cap, an attachment was silently dropped, the channel was throttled because a
> rate limit was ignored, or no usable result came back so the dispatcher recorded nothing. No status-code
> check catches it. **Run the test against the shaping-to-limit, the attachment handling, the call-time auth
> and rate compliance, and the returned per-send result — not the absence of an error.**

## What this is not

- **not the dispatcher** — `MEETING_OUTPUT_DELIVERY_DISPATCH`
  (29, this node's real `follows` source) selects destinations, owns delivery state, retry policy, and the
  delivery audit, and invokes this adapter once per target channel; the `## Boundary` forbids deciding
  routing, retry, or destinations here;
- **not the generator** — `ZOOM_REPORT_GENERATION` (27) produces the delivery-ready artifact; this node adapts
  an already-approved one to a channel;
- **not the approval gate** — `HUMAN_REVIEW_APPROVAL_GATE` (28) makes the approve/reject/edit decision; the
  adapter *"does not decide whether an artifact is approved"* and *"does not decide whether or what to send"*;
- **not the secret store** — `INTEGRATION_SECRET_MANAGEMENT` (a ManualReview node) supplies credentials at
  call time; this node stores none;
- **not the continuity record** — `ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL` (31) is the continuity record its
  send-result helps close; this node returns a result, it does not keep the trail.

## Central refusal

**The adapter guarantees CORRECT per-channel SHAPING, AUTHENTICATION, RATE-COMPLIANCE, and a returned RESULT —
never that the delivered artifact's CONTENT is CORRECT, that the routing was right, or that a recipient acted
on it.**

This node can render one approved artifact into one channel's native message within its limits, authenticate
the channel, respect its rate limits, and return a per-send result — reporting the outcome back to the
dispatcher. **It cannot certify that the artifact was true, that the destination was the right one, or that
anyone read it.** The artifact it sends was approved, not proven; the destination was chosen by the
dispatcher, not by it; the delivery it reports happened, but the recipient's response is not its to know.

> **So never ask of a sent message "is it correct?" — ask "was it shaped to the channel's limit not
> truncated, were attachments handled by the channel's rules, was the channel authenticated at call time and
> rate-respected with nothing held, and did a per-send result come back?"** A channel adapter makes one
> channel's send correctly shaped and answerable. Correctness of the content, the wisdom of the routing, and
> the recipient's response are claims no adapter can hold, and this one does not pretend otherwise.

## Derivation

`OUTBOUND_CHANNEL_ADAPTER` → `_goal/outbound_channel_adapter_goal.md`
→ `_task/outbound_channel_adapter_task.md`
→ `_knowledge/outbound_channel_adapter_knowledge.md`
→ `_method/outbound_channel_adapter_method.md`
→ this skill.

Identity: `_identity/OUTBOUND_CHANNEL_ADAPTER.md`.
Stage-4 closure artifact:
`stage4_30_outbound_channel_adapter_concept_to_skill_closure_artifact.md`.
