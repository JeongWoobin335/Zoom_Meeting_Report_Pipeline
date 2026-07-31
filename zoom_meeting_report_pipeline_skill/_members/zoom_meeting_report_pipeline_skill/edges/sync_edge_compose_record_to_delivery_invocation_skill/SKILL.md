---
name: sync_edge_compose_record_to_delivery_invocation_skill
description: "Edge invocation caller for sync edge E14, compose_report_content -> approve_and_deliver_report (positions 6 -> 8, forward shortcut, span 2). Carries F2(b) — the COMPOSITION RECORD's exclusion facts (*.composition.md): what was CUT and the ground it was cut on — to the review gate BEFORE THE DECISION. E14 does not absorb E13 and E13 does not absorb E14: the artifact does not carry what was cut at all. Discharges and STOPS. Calls both composites UNCHANGED."
---

# sync_edge_compose_record_to_delivery_invocation_skill

Caller skill owning the sync calling behavior of edge **E14** — positions **6 → 8**, forward shortcut, span
2. It does not modify either composite; it sequences them and preserves
`finalize_then_read_before_proceed`.

## THE RECORD WAS DESIGNED TO BE READ BY SOMETHING. UNTIL NOW NOTHING READ IT.

The producer built `*.composition.md` for exactly this and said so: *"what was excluded and why, which units
were redacted, which claims had no evidence, the open questions, the consent and redaction state, each
validation's outcome and its ground, and the declared state. **All of it goes THERE and none of it goes into
the report content.**"* And, deliberately: *"**That evidence is read IN THE COMPOSITION RECORD, never on the
page.**"*

**F2(b) — the payload, at its own grain:**

- claims moved to `unsupported_claims` **and EXCLUDED from `sections`** — an exclusion act, not a warning;
- matters left in `open_questions`, **which may not be emptied by promotion**;
- **the four absences at THREE states, not two**;
- **the two ungroundable prescribed acts — the maker of a main motion, and attendance — left UNFILLED**;
- **each validation that SUPPRESSED and its ground**, including validation #3's ***not-applicable*** as a
  **third state** on the minutes route;
- the **consent and redaction state**.

> ***"A run in which nothing was refused is not a clean run. It should be read as a failure."***
> With no `core/` at position 6, **a composition in which the members refused nothing and one in which no
> member ever ran are byte-identical from the outside.** This record is the only place the difference is
> visible.

## E13 AND E14 ARE TWO EDGES AND DO NOT MERGE

Four steps in a row refused to merge them, and this caller refuses too.

| | what it carries | what it cannot carry |
|---|---|---|
| **E13** — [the draft caller](../sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md) | what **SURVIVES in the artifact**, read **as FIELDS** — the only form in which *absent* is distinguishable from *zero* | what was cut, and why |
| **E14** — this caller | what was **CUT, and the ground it was cut on** | the artifact's own surviving fields |

***Two files, two payloads, TWO GUARANTEES. A shared producer, a shared consumer, a shared mode and a shared
span are together still not a licence to collapse them.*** **Merging them would lose exactly the half the
consumer says is missing.**

## THE PROCEED-POINT — BEFORE THE DECISION

**This guarantee is discharged only if the record is read and SHOWN before the decision is taken**, in the
same screen as the member's own `--show`, **not merely before the member is entered.**

**The member has no flag for a composition record, and none is added.** This caller hands it over **as a
readable path on disk** — the way that member's recipient set already arrives — to be put in front of the
reviewer alongside `--show`, **before `--decide` is run.** **The member's own gate takes the decision.**

**FOUR BOUNDS, restated and not loosened:** it **changes no member**; it **does not open the delivery gate**
(default-closed, opened only on an explicit approval from a NAMED reviewer, with the preflight-stop intact —
carrying more facts **strengthens** the gate and does not widen it); it **does not make the exclusion facts
a BLOCK** — a suppression stays the producer's own act and a decline stays a QUESTION; and it is **not a
licence to summarize** — *"not summarized away."*

## this caller DISCHARGES AND STOPS

Position 8's five producers are **totally ordered**, so its in-degree-6 fan-in is **join-SHAPED, not
join-BEHAVED** — **no barrier, no ledger, no slot**, wait-for-all discharged **by the order**, invoker
designated **statically**.
**[sync_edge_compose_draft_to_delivery_invocation_skill](../sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md)
(E13) invokes.** This caller discharges before it and stops.

## Procedure (sync: finalize_then_read_before_proceed)

1. **Do not invoke the producer.** `compose_report_content` was invoked exactly once by the E7 caller.
2. **Confirm the composition record `*.composition.md`, emitted BESIDE the composed content, is written and
   CLOSED** and still readable at position 8's time.
3. **Read F2(b) whole**, at its own grain, each cut still attached to the ground it was cut on.
4. **Discharge and STOP.** Hand the path and the read facts to the E13 caller **with the requirement that
   they be in front of the reviewer before `--decide` is run.** **Do not invoke position 8 here, and do not
   run `--decide` here.**

## Guarantee

`finalize_then_read_before_proceed`, **BEFORE THE DECISION.** Payload: **F2(b)**, the composition record's
exclusion facts. **Producer not invoked here; consumer not invoked here.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [compose_report_content](../../../compose_report_content/SKILL.md), [approve_and_deliver_report](../../../approve_and_deliver_report/SKILL.md)
- reads -> [compose_report_content](../../../compose_report_content/SKILL.md)'s finalized `*.composition.md`; guarantee **E14** and findings **S4** / **S5** in zoom_meeting_report_pipeline_sync.md; payload **E14** and **F2** in zoom_meeting_report_pipeline_edge.md
- writes -> the composition record path, handed to [sync_edge_compose_draft_to_delivery_invocation_skill](../sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md) for the pre-decision screen
- nextSkill -> [sync_edge_compose_draft_to_delivery_invocation_skill](../sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md)
- nextInput -> [compose_report_content](../../../compose_report_content/SKILL.md)'s finalized `report.json`, read AS FIELDS
- sourceInvocation -> zoom_meeting_report_pipeline_invocation.md
- edge -> **E14** `compose_report_content -> approve_and_deliver_report` (sync, shortcut, 6 -> 8, span 2)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_capture_to_compose_invocation_skill](../sync_edge_capture_to_compose_invocation_skill/SKILL.md)
- consumerInvokedHere -> false (discharge-and-stop)
- consumerInvokedBy -> [sync_edge_compose_draft_to_delivery_invocation_skill](../sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md)
- parallelEdgeSamePair -> [sync_edge_compose_draft_to_delivery_invocation_skill](../sync_edge_compose_draft_to_delivery_invocation_skill/SKILL.md) (E13 — **NOT merged**)
- pairedExclusionFactEdge -> [sync_edge_judgment_to_delivery_invocation_skill](../sync_edge_judgment_to_delivery_invocation_skill/SKILL.md) (E11 — the other half of F2)
- feedsJoin -> none (join-SHAPED, not join-BEHAVED; no barrier, no ledger)
- memberSkillsUnchanged -> true
