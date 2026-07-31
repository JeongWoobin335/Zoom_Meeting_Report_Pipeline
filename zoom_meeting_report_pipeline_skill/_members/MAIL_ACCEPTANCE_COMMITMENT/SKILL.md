---
name: MAIL_ACCEPTANCE_COMMITMENT
description: "Record what a transport's positive acknowledgement actually commits the RECEIVING server to — per RFC 3461, on a 2xx reply to RCPT it agrees to accept responsibility for either delivering the message or sending the sender a notification that delivery failed — so that acceptance is never read downstream as delivery. Use immediately after any outbound transport hand-off, before any consumer reads the result. Settles the reply per named recipient, names the obligated party (the receiver, not the recipient), and leaves the second branch explicitly OPEN, because a 250 is a promise about one of two futures and not a report that either has happened — the moment of maximum apparent success is the moment of minimum knowledge, and a record that stores an unresolved obligation as a settled outcome reads exactly like a success. Does NOT describe how a failure notification arrives, its format or timing, does not hold or read a mailbox, and does not settle what may be claimed about an address or a person."
---

# MAIL_ACCEPTANCE_COMMITMENT

Fix what a transport's positive acknowledgement asserts, and stop there. On a positive (2xx) reply to a
`RCPT` command, the receiving server

> *"agrees to accept responsibility for either delivering the message to the named recipient, or
> sending a notification to the sender of the message indicating that delivery has failed."*

A `250` is therefore **a promise about one of two possible futures, not a report that one of them has
happened** — and the party it binds is **the receiver**, not the recipient. This skill records exactly
that, and refuses to record more.

## When to use it (and when NOT to)

- **Use** immediately after any outbound transport hand-off, **before** any consumer reads the result —
  the record's limits have to exist before the first reader arrives, because the misreading this skill
  prevents happens downstream and cannot be supervised from here.
- **Do not use** to learn whether the message arrived. Nothing in a send-time reply carries that. The
  failure notification's own path, format and timing — and the requirement to hold and keep reading a
  mailbox — belong to
  `DELIVERY_FAILURE_RETURN_PATH`,
  which this node `entails` and does not describe.
- **Do not use** to decide what may be said about an address or a person, or to enumerate address
  states. That is
  `RECIPIENT_REACHABILITY_CLAIM`'s,
  reachable from here only *through* the return path — Stage 3 hard-rejected the direct edge as a
  `TransitiveShortcut`.

## Steps (ordered — tense first, the stop last)

1. **Tense first.** Settle that what you are about to record is an **undertaking whose outcome is in the
   future**, and confirm the record can say **open** distinctly from **fine**. If it cannot, **stop and
   fix the record's vocabulary first** — a store with no way to hold *open* does not fail loudly, it
   stores *done*, and that row reads like a success forever.
2. **Attribution.** Bind the reply to **this** send attempt and **these** envelope recipients before
   drawing anything from it. A misattributed acknowledgement is worse than a missing one; a missing one
   is visibly missing.
3. **Classify by what it commits to, per recipient.** Not by whether it looks good. Positive at `RCPT`
   for a named recipient = the receiver **took on the obligation** for that recipient; refusal = it did
   not. Keep the protocol's per-recipient granularity — it is free here and unrecoverable later. Read an
   empty refused-recipient list as *every address was taken on*, **never** *every address was reached*.
4. **Bind the subject.** Write **whose** obligation it is — the receiving server that answered — as a
   value, not as something inferable from context. This is the field a reader will otherwise supply from
   assumption, and the assumption is *the recipient*.
5. **Open the second branch explicitly.** Record the obligation as **unresolved, as of time T**. Absence
   of a failure signal is the **absence of a value**; storing it identically to *fine* destroys the only
   distinction this step produces.
6. **Refuse the upgrade, in-band.** Shape the record so a delivery claim is **unavailable**, not merely
   discouraged: no field whose name asserts arrival, no boolean whose `true` reads as *it got there*.
   Subject and openness ride **inside** the value. **A record that is correct only when read attentively
   is not correct.**
7. **A request is not an answer.** If the transport's notification-request extension was used, record
   that it was **requested** — never that notification is assured. Honoring it is the receiving side's
   choice and it is not universally supported. It can add a hoped-for signal; **it cannot subtract the
   openness.**
8. **Stop, and hand forward with the work deliberately undone.** Do not go and find out whether the
   message arrived; do not describe or arrange the failure path; do not settle any claim about an address
   or a person. Hand the open commitment forward **as open**, and record to whom the second branch is
   owed. This is the only step discharged by an omission, and the only one likely to be skipped —
   because resolving the openness feels like finishing the job.

## Worked instance

*The corpus's own observation, 2026-07-26: a message handed to `smtp.gmail.com:587` returned `250` with
an empty refused-recipient list.*

- **Step 1 (tense):** the run record has an `unresolved` state distinct from any success value → the
  reply can be stored as an undertaking. Proceed.
- **Step 2 (attribution):** the reply is bound to this attempt and to the envelope's named recipients,
  with the receipt time. Without this the remaining seven steps would be precise statements about an
  unknown message.
- **Step 3 (classify, per recipient):** every named recipient accepted; refused list empty. Recorded as
  **`accepted` per recipient** — *taken on*, not *reached*. **This is where the whole instance turns:**
  the empty list is the most success-shaped thing in the transaction and carries no information about
  any mailbox.
- **Step 4 (subject):** obligated party = **the Gmail SMTP server that answered**. Written as a value.
  What the observation establishes is that *Gmail accepted responsibility*; it establishes **nothing**
  about the recipient's mailbox.
- **Step 5 (open branch):** second branch recorded **open as of 2026-07-26**. Not *no failure* — *no
  resolution yet*.
- **Step 6 (no upgrade):** the stored value carries its subject and its openness in-band, so a consumer
  reading only the value cannot render it as "delivered". No `delivered` field exists to be set.
- **Step 7 (request ≠ answer):** no notification was requested; had one been, it would be stored as
  *requested*, and the branch would still read open.
- **Step 8 (stop):** the record does not say when or how a bounce would arrive, does not open an inbox,
  and does not state whether the people behind those addresses were reached. The open branch is handed
  forward, owed to the return path.

**Outcome:** the strongest true sentence in the record is *"the receiving server accepted responsibility
for each named recipient; neither branch has resolved as of 2026-07-26."* Which is exactly what happened.

## Boundary

This skill fixes what an acknowledgement commits the receiver to and **stops there**. It does **not**
describe how the failure notification arrives, its format, its timing, or the requirement to hold and
read an inbox (`DELIVERY_FAILURE_RETURN_PATH`). It does **not** settle what may be claimed about a person
and does **not** enumerate address states (`RECIPIENT_REACHABILITY_CLAIM`). It does **not** enumerate the
sender's outcome states — `SEND_OUTCOME_SET` was **deferred to ManualReview** as an ambiguous containment
under this very identity, and a deferral is not an invitation to absorb. It defines none of the dated
ENTITIES: the code `250`, the RFC document numbers and their wording, any one provider's reply text, or
the `DSN` request syntax. It holds no credential (`TRANSPORT_CREDENTIAL_MODEL`, deferred), operates no
transport, and knows nothing of any provider's host, port or ceiling (dropped at Stage 1 as dated values).

## Derivation

Generated LAST in the concept-to-skill closure for `MAIL_ACCEPTANCE_COMMITMENT`, by reading each prior
stage's finalized file and deriving the next — no stage from memory, none skipped:

- Identity → `_identity/MAIL_ACCEPTANCE_COMMITMENT.md`
  (the meaning: an acknowledgement is a two-branch commitment, and the party it binds is the receiver)
- Goal → `_goal/mail_acceptance_commitment_goal.md`
  (`definesGoal` — record the acknowledgement as the open, receiver-bound obligation it is)
- Task → `_task/mail_acceptance_commitment_task.md`
  (`requiresTask` — the A1–A6 gate ladder, A6 uniquely discharged by an omission)
- Knowledge → `_knowledge/mail_acceptance_commitment_knowledge.md`
  (`requiresKnowledge` — K1–K5, K5 underneath: a positive reply is a statement in the future tense)
- Method → `_method/mail_acceptance_commitment_method.md`
  (`appliedThrough` → `developsSkill` — the T1–T8 ordered tests these 8 steps realize)
- Source → `mail_delivery_semantics_2026_07_26.md`
  (functional/standards material, **L8-L24** the admitted span `SP-mail_delivery_semantics_2026_07_26-02`:
  the quoted RFC 3461 obligation, the two-futures reading, and the 2026-07-26 `smtp.gmail.com:587`
  observation)
- Provenance chain (resolvable): Stage 3 `## CandidateSetForStage4`
  ← Stage 2 `## C1`
  ← Stage 1 `## C0 Roster`

This terminal skill carries `## Derivation` back to the identity and **no outgoing chain edge**.
