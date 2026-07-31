---
name: sync_edge_botclient_to_collection_invocation_skill
description: "Edge invocation caller for the sync edge ZOOM_MEETING_BOT_CLIENT -> ZOOM_MEETING_CONTENT_COLLECTION. Calls the producer and waits for its step-10 SOURCE ARM hand-off to be FINAL — the payload is live-accumulated across the whole meeting lifecycle — reads it, and only then invokes the consumer, which has no partial-arm admission and whose step 6 destroys the evidence a mid-flight read would corrupt. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_botclient_to_collection_invocation_skill

Caller skill owning the sync calling behavior of edge `sync_edge_botclient_to_collection` (member 2 →
member 3, the tail of the chain). It does not modify the atomic skills — it sequences them and preserves
the finalize-then-read guarantee.

The producer here is the **same single invocation** of `ZOOM_MEETING_BOT_CLIENT` that
`sync_edge_statemachine_to_botclient_invocation_skill` ended with; this caller does not start a second one.
Member 3 has **in-degree 1** and member 2 has **out-degree 1** — there is **no chord anywhere in this
composite**, so unlike the sibling composite `meeting_open_and_invite` there is no consumer reached by two
callers, no double-invocation problem, and no deferred-consumer rule. This caller invokes its own consumer
directly and normally.

## why "finalize" here means the producer's step 10, and nothing earlier

Edge 2's payload is **not** a value the producer holds at its start and passes along. Most of it is
**live-accumulated — written while capture runs — and the media itself arrives across the whole meeting
lifecycle**:

- *collection time and the held/missed record* — producer step 9, written *"while capture runs, since the
  meeting cannot be re-asked"*, and **not closed until capture ends**;
- *the consent/disclosure reference* — confirmed at producer step 7 as having held **before the first
  trusted frame** (*"cleared before capture, never reconciled after"*), and written into the **live**
  record at step 9;
- *the normalized per-participant media itself* — producer step 8 reads it **across the meeting's
  lifecycle**, treating reconnects and partials as gaps to record.

So this caller may read only when the producer's **step-10 hand-off is FINAL**: capture ended, the
held/missed record closed, the consent reference written into the live record, the media normalized. Not
when the first frames exist, not when the arm is identifiable, not when the meeting is merely under way.

**A mid-flight read would admit a PARTIAL ARM, and the consumer has NO partial-arm admission.** Its step 4
admits an arm **once**; there is no incremental and no re-admitting path in its procedure. A partial read
is not a smaller correct read — it is an admission the consumer's procedure has no state for.

**The damage would be silent and unrepairable**, which is why this caller waits rather than polls. The
consumer's step 6 success *"is what destroys the evidence. After a correct flattening the arm is, by
design, unrecoverable from the content."* A provenance record built from a not-yet-closed held/missed
record would state, in **finalized** provenance, that nothing was missed — and the arm that could
contradict it no longer exists. The consumer's step 10 answer (*a gap reported as a gap*) would become a
false negative rather than a shrug.

**Streaming is not available as a relaxation.** Pipelining a producer into its direct consumer needs a
streaming/incremental hand-off contract that **neither member declares**: member 2 hands off **once**, at
its step 10; member 3 admits **once**, at its step 4.

## Procedure (sync: finalize_then_read_before_proceed)

1. Continue the single invocation of the producer
   [ZOOM_MEETING_BOT_CLIENT](../../../ZOOM_MEETING_BOT_CLIENT/SKILL.md) begun by
   `sync_edge_statemachine_to_botclient_invocation_skill` — unchanged, and not restarted — and let it
   **finalize** its step-10 SOURCE ARM hand-off. Finalized means all four of: capture **ended**; the
   held/missed record **closed**; the consent/disclosure reference **written** into the live record; the
   per-participant media **normalized**. Anything short of all four is mid-flight and must not be read.
2. Read that finalized hand-off. The payload:
   - **the normalized per-participant raw media**, held **distinct per participant** — the operand of the
     consumer's step 6 flattening;
   - **the arm's self-identification as a SOURCE ARM** (*"it is a SOURCE ARM feeding the same downstream
     its sibling arms feed"*) — the value written into the consumer's `source type` slot;
   - **the dated consent/disclosure reference** — the producer holds the referent; the consumer records
     the **pointer** and refuses to decide the policy (*"the noun is `reference`"*);
   - **the collection time and the held/missed record** — what makes the consumer's step 10 answer
     truthful rather than a shrug;
   - **the meeting reference as the producer actually joined it** — the capture bound to that meeting.

   Together these fill **4 of the consumer's 5** provenance slots. The fifth — downstream artifact target —
   is produced by **no member**; the consumer establishes it backwards from `ZOOM_TRANSCRIPT_ARTIFACT`,
   outside this suite. That is not a missing payload and not a missing edge.
3. Only then invoke the consumer
   [ZOOM_MEETING_CONTENT_COLLECTION](../../../ZOOM_MEETING_CONTENT_COLLECTION/SKILL.md) unchanged, passing
   the finalized hand-off. The member is invoked **UNCHANGED and whole** — its arm-blind Phase I (steps
   1–3) consumes nothing from this edge and must not, but per the sequence step's settled no-overlap
   ruling Phase I still does **not** begin earlier within this composite. The member is not split into
   schedulable halves. The payload landing at the consumer's **step 4** rather than its step 1 is a true
   **intra-member** fact about where inside member 3 it lands — never a scheduling licence, never a fork.

## Guarantee

`finalize_then_read_before_proceed` — the consumer proceeds only after the producer's output is finalized
and read. Payload: the producer's step-10 SOURCE ARM hand-off — normalized per-participant media held
distinct per participant, the arm's self-identification, the dated consent/disclosure reference, the
collection time plus the held/missed record, and the joined meeting reference. **Finalization is
step 10 and only step 10**, because the payload is live-accumulated; there is no partial-arm admission to
fall back on and no streaming contract to relax against. Both endpoints are directly adjacent members
(`2 → 3`).

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> bot_join_and_capture_invocation.md
- producerSkill -> [ZOOM_MEETING_BOT_CLIENT](../../../ZOOM_MEETING_BOT_CLIENT/SKILL.md)
- consumerSkill -> [ZOOM_MEETING_CONTENT_COLLECTION](../../../ZOOM_MEETING_CONTENT_COLLECTION/SKILL.md)
- consumerInvokedHere -> true (no chord, no in-degree > 1; this caller invokes its own consumer normally)
- precedingCaller -> [sync_edge_statemachine_to_botclient_invocation_skill](../sync_edge_statemachine_to_botclient_invocation_skill/SKILL.md)
- atomicSkillsUnchanged -> true
