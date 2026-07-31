---
name: sync_edge_statemachine_to_botclient_invocation_skill
description: "Edge invocation caller for the sync edge ZOOM_COLLECTION_WORKFLOW_STATE_MACHINE -> ZOOM_MEETING_BOT_CLIENT. Calls the producer to finalize its policy-cleared standing report, reads that finalized output, and only then invokes the consumer — which is what restores the in-degree policy guarantee that this composite's resume entry would otherwise void. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_statemachine_to_botclient_invocation_skill

Caller skill owning the sync calling behavior of edge `sync_edge_statemachine_to_botclient` (member 1 →
member 2, the head of the chain). It does not modify the atomic skills — it sequences them and preserves
the finalize-then-read guarantee.

This caller is the **single invocation point of `ZOOM_COLLECTION_WORKFLOW_STATE_MACHINE`** in the
composite, and it invokes its own consumer directly. Member 1 has out-degree 1, member 2 has in-degree 1:
there is **no chord and no in-degree > 1 anywhere in this composite**, so unlike the sibling composite
`meeting_open_and_invite` there is no double-invocation problem to solve and no deferred-consumer rule to
state. Each caller here invokes its own consumer normally.

## why this edge's read is load-bearing, not bookkeeping

The producer proves *"no path reaches a source without passing policy"* **by in-degree** — arithmetic over
every row naming the first source-touching state, not a consent sentence in prose. *"One in-edge from
anywhere else defeats every consent sentence in the document."* The producer's own step 5 then names the
single path that **voids** that proof:

> *"Check the resume path specifically: an attempt resuming directly at the collecting state is the
> plausible-looking edge that voids the guarantee, and it is the path least exercised in testing."*

**This composite IS entered by a resume.** The run was opened earlier — possibly days earlier — by the
sibling composite `meeting_open_and_invite`, and this composite is invoked at meeting time against that
already-open run, by a process **sharing no continuity with the one that opened it**. The durable per-run
record arrives as an interface input, carrying an attempt that is already somewhere. So the entry
condition of this composite is exactly the condition the producer names as the guarantee's one failure
mode. Three consequences, all binding on this caller:

- **The read of the machine's FINALIZED policy-cleared state before the bot client acts is precisely what
  RESTORES the guarantee the resume entry would otherwise void.** The resume does not pass through the
  in-edges the in-degree argument counted; this finalize-then-read is what puts the attempt back behind
  the policy state before any source is touched.
- **The read must be of a FINALIZED output, never a machine in progress.** The thing being read is a
  completed enumeration. A partially enumerated in-degree proves nothing — an unfinished count is
  indistinguishable from a count that would have found the defeating in-edge.
- **Position after member 1 is not satisfaction.** Being ordered second in the total order does not
  discharge this; only the direct read of the finalized report does. This caller therefore performs the
  read explicitly and does not treat sequence position as a substitute for it.

Everything downstream inherits the policy gate **only because** this guarantee is discharged before the
arm runs — the edge step's Ground 3 (*"the fact that the bot client ran at all is itself the discharge of
that guarantee"*) is sound only on that condition. This caller is the sole load-bearer of the policy gate
for the whole composite: the rejected chord `statemachine -> collection` does not re-assert it, and member
3 explicitly refuses the machine's only other output.

## Procedure (sync: finalize_then_read_before_proceed)

1. Invoke the producer
   [ZOOM_COLLECTION_WORKFLOW_STATE_MACHINE](../../../ZOOM_COLLECTION_WORKFLOW_STATE_MACHINE/SKILL.md)
   unchanged; let it **finalize** its HOLDS-or-named-break report. Finalized means: the in-degree
   enumeration over every row naming the first source-touching state is **complete**, the **resume path
   has been specifically checked**, and any break is **named**. A report still open or with an unnamed
   break is not finalized and may not be read past.
2. Read that finalized output. Three payload components come across, all settled before the consumer acts:
   - **(a) the legal, policy-cleared standing to touch a source at all** — an *unreachability* guarantee
     proved by **in-degree, not by intent**;
   - **(b) the attempt's `source` FIELD carrying this run's arm value** — the producer originates the
     **slot**, not the value (*"one machine drives every source arm; the source is a field of the attempt,
     never a state of it"*), which is what lets the consumer *be* the arm without forking the machine;
   - **(c) the refusal-≠-failure terminal vocabulary** the consumer's outcome must land in — a host
     refusing the bot at the door is a **refusal** (`blocked`, do not retry); an unready host build or a
     wrong-class credential is an **inability** (`failed`/`expired`, retry with backoff).
3. Only then invoke the consumer [ZOOM_MEETING_BOT_CLIENT](../../../ZOOM_MEETING_BOT_CLIENT/SKILL.md)
   unchanged, passing (a), (b) and (c). The consumer proceeds to its **step 5 admission** and **step 6
   raw-data grant** — the first moves in this composite that reach a source — only on the strength of this
   read. It does **not** join, and does **not** request a raw-data grant, against a machine whose policy-state
   enumeration is still open or whose break is unnamed. Its step 2 (*"confirm presence-based collection is
   actually required"*) **confirms** the arm value that arrived in the `source` field; it does not choose it.

## Guarantee

`finalize_then_read_before_proceed` — the consumer proceeds only after the producer's output is finalized
and read. Payload: (a) the policy-cleared standing to touch a source, proved by in-degree with the resume
path specifically checked; (b) the attempt's `source` field carrying this run's arm value; (c) the
refusal-≠-failure terminal vocabulary. Both endpoints are directly adjacent members (`1 → 2`), so no
payload is discharged against a non-adjacent producer.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> bot_join_and_capture_invocation.md
- producerSkill -> [ZOOM_COLLECTION_WORKFLOW_STATE_MACHINE](../../../ZOOM_COLLECTION_WORKFLOW_STATE_MACHINE/SKILL.md)
- consumerSkill -> [ZOOM_MEETING_BOT_CLIENT](../../../ZOOM_MEETING_BOT_CLIENT/SKILL.md)
- consumerInvokedHere -> true (no chord, no in-degree > 1; this caller invokes its own consumer normally)
- atomicSkillsUnchanged -> true
