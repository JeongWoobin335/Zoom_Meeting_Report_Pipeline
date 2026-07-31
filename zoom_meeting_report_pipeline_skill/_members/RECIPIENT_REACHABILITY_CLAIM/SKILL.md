---
name: RECIPIENT_REACHABILITY_CLAIM
description: "Settle what a sender is actually in a position to claim, and write it so the stronger claim is unavailable — because an address can be correct-and-monitored, correct-but-abandoned, wrong-but-valid or invalid, and only the last is detectable from the sending side, so three of the four produce the SAME observation and 'the person was reached' is a claim a sender is not in a position to make at all. Use wherever a delivery outcome is about to be recorded, reported to a human, or consumed as evidence that someone got something. Takes an acceptance (a fact about the receiving server) and the return path's report or its silence over a stated interval (a fact about this system's inbox), names which address states the evidence cannot separate, binds the claim's subject explicitly to an ADDRESS, binds a time, states the limit as no-failure-reported, and marks the person-level claim unavailable in principle rather than pending better instrumentation. Does NOT re-derive what an acknowledgement commits the receiving server to, does NOT describe how the failure return path works, does NOT enumerate the sender's outcome states, and does NOT decide entitlement, retry, destination selection or an address's retention and access class — it settles what a record may SAY and hands every decision about what to DO to the party that owns it, by name."
---

# RECIPIENT_REACHABILITY_CLAIM

Settle what may honestly be claimed, and stop at the claim. An address can be **correct and monitored**,
**correct but abandoned**, **wrong but valid**, or **invalid** — and

> *"Only the last is detectable from the sending side. The first three are indistinguishable to a sender.
> 'The address was reached' is therefore a claim about a mailbox, and 'the person was reached' is a claim a
> sender is not in a position to make at all."*

Three of the four produce **the same observation**. Not a similar one — the same one. So the strongest true
sentence available is *accepted by the receiving server, and no failure reported as of time T*: a sentence
whose subject is **an address**, bounded by **a time**, carrying **a limit**. This skill writes that
sentence, names what it is about, and refuses the upgrade in the record's own shape rather than in a caveat
someone has to remember.

## When to use it (and when NOT to)

- **Use** wherever a delivery outcome is about to be **recorded**, **reported to a human**, or **consumed as
  evidence** that someone got something — at the moment the claim is composed, not afterwards. Afterwards
  there is nothing to fix: the record is true, and the substituted noun is in the reader.
- **Do not use** to establish what the acknowledgement committed the receiver to. That is
  `MAIL_ACCEPTANCE_COMMITMENT`, **sealed**, and reachable
  from here **only** through the middle — Stage 3 hard-rejected the direct edge as a `TransitiveShortcut`
  (**R1**). Its result is the first clause of the honest sentence, cited and not re-derived.
- **Do not use** to hold, read, parse or correlate the return path. That is
  `DELIVERY_FAILURE_RETURN_PATH`, **sealed**, which
  `bounds` this node (**B2**). This skill consumes **what that channel can report**; it describes **nothing**
  of how it arrives, in what format, over what interval, or what holding it costs.
- **Do not use** to decide what to *do*. Entitlement (should an unreached invitee still receive the output?),
  retry, and destination selection belong to the registered
  `MEETING_OUTPUT_DELIVERY_DISPATCH` and
  `MEETING_INVITATION_DISPATCH`; an address's retention and
  access class belongs to `ZOOM_SECURITY_CONSENT_POLICY`, held at ManualReview. **This skill settles what may
  be said, never what should be done.**
- **Do not use** to enumerate the outcome states a sender can occupy. `SEND_OUTCOME_SET` was **deferred to
  ManualReview** as an ambiguous containment, and a deferral is not an invitation to absorb.

## Steps (ordered — the category question first, the stop last)

1. **Category first: what is this evidence about?** Settle that every observation in hand was made **of a
   transport** — a server issued a reply, a notification arrived or did not, an inbox was held over an
   interval — and that **none of them has a person as its grammatical subject.** If a person-level answer is
   being asked for, say here that it is unavailable, before producing anything. A claim about a person is
   not a strong conclusion from this evidence; it is a conclusion from evidence nobody has.
2. **Admit the two observations with their subjects still attached.** The acceptance is a fact about **the
   receiving server**. The return path's report — or its silence over a stated interval — is a fact about
   **this system's inbox**. **Do not fold them into one status on the way in.** A status is a subjectless
   noun, and discarding a subject is one-way: nothing below can re-attach it, only guess.
3. **Name the collapse before naming anything else.** State as a property of the evidence that **more than
   one address state produces this same observation**, and that exactly one — *invalid* — is discriminable,
   only by announcing itself on the return path. This is not a caveat on the result; **it is what the result
   is.**
4. **Bind the subject, in-band.** Write **an address** as the claim's subject, beside the claim itself — not
   in documentation, a naming convention, or a reviewer's memory, all of which are discharged once and read
   never. **Naming the subject is not naming the field:** a claim that says what it is about survives an
   awkward field name; a beautifully named field that never says does not, because ***a claim whose subject
   is implicit has an implicit subject chosen by the reader.***
5. **Bind the time.** Write **as of when**, carrying the interval the silence was observed over from the
   channel that owns it. The one discriminable state announces itself *later*, on a channel still open —
   **a claim with no time asserts that the future has been checked.**
6. **State the limit, and make the upgrade unrepresentable.** The claim is *no failure reported*, which names
   the **observation**. That absence narrows the state set by exactly one member — the one that would have
   announced itself — and by no more, because disposal after acceptance generates no notification at all.
   Shape the record so **`delivered` has nowhere to be written**: no field for it, no default meaning it, no
   blank that reads as it. Leaving it merely unstated is not this step; a blank is filled in by whoever
   arrives next.
7. **Mark the person-level claim unavailable in principle, not pending.** Distinguish **not yet known** from
   **not knowable from here**, and record which this is. *Delivered* is blocked by a collapse; *read* is
   blocked by **the absence of a channel** — a different kind of obstruction. *Not yet known* silently
   authorizes work aimed at a distinction the evidence does not contain, and that work never fails visibly;
   it just never finishes.
8. **Stop: describe, and decline to prescribe.** Do not decide entitlement, retry, destination selection or
   retention class; do not enumerate the sender's outcome states; do not rename or correct any consumer's
   field. Hand forward the claim — subject, time, limit, marked collapse — and hand each withheld decision to
   the party that owns it, **by name**. This is the only step discharged by an omission, and it is a harder
   omission than the one the middle of the chain made: that node withheld a conclusion it did not have;
   **this one withholds a conclusion it does have**, from a decision it can see, for a party not in the room.

## Worked instance

*Picking up exactly where the middle of this backbone stopped. The corpus's own observation, 2026-07-26: a
message handed to `smtp.gmail.com:587` returned `250` with an empty refused-recipient list;*
`MAIL_ACCEPTANCE_COMMITMENT` *recorded that as an obligation
of Gmail's, open;* `DELIVERY_FAILURE_RETURN_PATH` *held
the inbound channel and left the send as **unresolved as of 2026-07-26, reader up continuously since before
the send**, with the conclusion deliberately undrawn and owed here. **This is that conclusion arriving.***

- **Step 1 (category):** the question *"did they get it?"* is refused as unanswerable from here — not
  expensive, **unanswerable**: nothing observed has a person as its subject. **If the work cannot proceed
  without a person-level answer, it ends here**, and that ending is the finding.
- **Step 2 (admit with subjects):** two observations are taken, not one. *Gmail accepted responsibility for
  every address in the envelope* (subject: the receiving server, from the sealed head). *No delivery status
  notification has arrived, over an interval read continuously from before the send* (subject: this system's
  inbox, from the sealed middle). Neither is collapsed into a status.
- **Step 3 (name the collapse):** recorded explicitly — this evidence is consistent with the address being
  **correct and monitored**, **correct but abandoned**, or **wrong but valid**, and rules out only
  **invalid**. Three states, one observation.
- **Step 4 (bind the subject):** the claim's subject is written as **the address**. **This is the step the
  instance turns on**: every later reader who never opens this file will still see the noun.
- **Step 5 (bind the time):** *as of 2026-07-26*, over the coverage interval the return path supplied. The
  window is still open, and the record says so rather than implying it has closed.
- **Step 6 (limit, upgrade unrepresentable):** the recorded claim is *no failure reported*. There is no
  `delivered` field to leave empty and no default that means it — the word is not merely unwritten, it is
  **unrepresentable in this record**.
- **Step 7 (in principle, not pending):** marked — *the person was reached* is **not knowable from here**,
  not *not yet known*. No retry, longer window or better parser is scheduled against it, because none of
  them is aimed at anything.
- **Step 8 (stop):** the record does **not** say whether this invitee should still receive the run's output
  (dispatch's), does **not** say whether to resend (dispatch's), does **not** fix the address's retention or
  access class (the consent policy's, at ManualReview), and does **not** enumerate outcome states
  (`SEND_OUTCOME_SET`, deferred). Each withheld decision is named with its owner.

**Outcome:** the strongest true sentence in the record is *"the address was accepted by the receiving
server, and no failure has been reported as of 2026-07-26, on a channel continuously read from before the
send."* Its subject is an address. It carries a time and a limit. **And it matches what this vault already
did:** the corresponding registered node's `verified` slot is **false** — Stage 1 admitted this identity
precisely as *"the reason its `verified` slot can be false"*, and Stage 2 recorded it as false **because of**
this identity. The system declined the upgrade before this file existed; this file is why that was right.

## Boundary

This skill settles **what may honestly be claimed and what it is about**, and **stops at the claim**. It
does **not** re-derive what a positive acknowledgement commits the receiving server to — the two-branch
shape, its grammatical subject, or the refusal to read acceptance as delivery — all of which are
`MAIL_ACCEPTANCE_COMMITMENT`'s, **sealed**, and reachable
from here only through the middle, because Stage 3 hard-rejected the direct edge as a `TransitiveShortcut`
(**R1**) — a rejection that binds this end of the chain as much as the other. It does **not** describe the
return path — its mechanics, format, timing, retrieval protocol, coverage discipline or the mailbox it
requires are `DELIVERY_FAILURE_RETURN_PATH`'s, **sealed**;
this skill consumes only **what that channel can report** and describes **none** of how. It does **not**
enumerate the sender's outcome states (`SEND_OUTCOME_SET`, **deferred to ManualReview** — the corpus's
*accepted, and no failure reported as of T* sentence sits in that candidate's span, and only **the form of
the claim** is taken from it). It decides **no policy**: not entitlement, not retry, not destination
selection (`MEETING_OUTPUT_DELIVERY_DISPATCH` and
`MEETING_INVITATION_DISPATCH`, both **registered**), and
not an address's retention or access class (`ZOOM_SECURITY_CONSENT_POLICY`, ManualReview carry-over). It
**reports** that the word `delivered` in
`OUTBOUND_CHANNEL_ADAPTER`'s per-send result is overstated for
a mail transport — **compare-only, exactly as Stage 1 and Stage 2 recorded it — and repairs it nowhere**: no
registered verdict is re-decided, no field renamed, no schema corrected. It defines none of the dated
ENTITIES: the specific four-state partition, any provider's bounce classification vocabulary, the
correlation window's length, the literal field name a consumer uses, or the transport and its reply codes.
It sends nothing, reads no mailbox, and holds no credential.

## Derivation

Generated LAST in the concept-to-skill closure for `RECIPIENT_REACHABILITY_CLAIM`, by reading each prior
stage's finalized file and deriving the next — no stage from memory, none skipped:

- Identity → `_identity/RECIPIENT_REACHABILITY_CLAIM.md`
  (the meaning: a sender can observe a transport, and a transport is not a person — so a delivery record's
  subject is an address, and its strongest honest form carries a timestamp and a limit)
- Goal → `_goal/recipient_reachability_claim_goal.md`
  (`definesGoal` — keep every delivery record honest about its own subject: subject named in-band, bounded
  by a time, the indistinguishable left indistinguishable)
- Task → `_task/recipient_reachability_claim_task.md`
  (`requiresTask` — the G1–G7 gate ladder, G1 uniquely one-way and G7 uniquely discharged by withholding a
  conclusion the node holds)
- Knowledge → `_knowledge/recipient_reachability_claim_knowledge.md`
  (`requiresKnowledge` — K1–K5, K5 underneath: a sender can observe a transport, and a transport is not a
  person)
- Method → `_method/recipient_reachability_claim_method.md`
  (`appliedThrough` → `developsSkill` — the T1–T8 ordered tests these 8 steps realize)
- Source → `mail_delivery_semantics_2026_07_26.md`
  (functional/standards material, **L106-L118** the admitted span `SP-mail_delivery_semantics_2026_07_26-08`:
  the four address states, that only the invalid one is detectable from the sending side, and that reaching
  an address and reaching a person are different claims)
- Chain neighbours: `sequencePrevious` = `DELIVERY_FAILURE_RETURN_PATH`
  (**B2** `bounds` inbound, real file, sealed) · `sequenceNext` = **none** — out-degree 0, the tail of the
  backbone; the explicit sentinel, never a bare name
- Provenance chain (resolvable): Stage 3 `## CandidateSetForStage4`
  ← Stage 2 `## C1`
  ← Stage 1 `## C0 Roster`

This terminal skill carries `## Derivation` back to the identity and **no outgoing chain edge**.
