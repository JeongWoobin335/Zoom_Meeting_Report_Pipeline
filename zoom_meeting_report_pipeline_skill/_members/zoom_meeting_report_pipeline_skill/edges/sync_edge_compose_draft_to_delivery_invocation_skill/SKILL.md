---
name: sync_edge_compose_draft_to_delivery_invocation_skill
description: "Edge invocation caller for sync edge E13, compose_report_content -> approve_and_deliver_report (positions 6 -> 8, forward shortcut, span 2). Carries the filled draft artifact report.json ITSELF, read DIRECTLY at the gate AS FIELDS — the only form in which ABSENT is distinguishable from ZERO. A PDF cannot discharge this guarantee. The statically designated sole invoker of position 8: it runs the member's own --show with E11's and E14's exclusion facts in the same pre-decision screen, takes exactly ONE explicit decision from a NAMED reviewer, and only then delivers. Calls both composites UNCHANGED."
---

# sync_edge_compose_draft_to_delivery_invocation_skill

Caller skill owning the sync calling behavior of edge **E13** — positions **6 → 8**, forward shortcut, span
2. It does not modify either composite; it sequences them and preserves
`finalize_then_read_before_proceed`.

## AS FIELDS — because ABSENT is not ZERO

The consumer insists on the distinction and records the run where it was lost:

> *"an **ABSENT** part is never shown as a count of zero. A real run reached a reviewer with
> `unsupported_count: 0` on a draft that carried **no such field at all** — read, correctly, as *'checked,
> and clean.'* **Nothing had been checked.** … Report it to the reviewer in those terms — **'the draft
> carried no such field', not '0건'.**"*

***A PDF CANNOT DISCHARGE THIS GUARANTEE.*** A rendered page shows a number or shows nothing; it cannot
distinguish *the field was empty* from *the field did not exist*. **The JSON, read as fields, is the only
form in which that distinction survives** — which is why **E13 and E15 are two edges, not one**.

**And the JSON reaching the gate is position 6's own, not a relay.** Position 7 **consumes** `report.json`
(`--render --artifact report.json`) and emits only `<stem>.html`, `<stem>.pdf` and
`<stem>_render_record.json`. **It produces no `report.json`.** So this caller reads position 6's finalized
artifact **directly, past position 7.** ***Position is not satisfaction, and* ran *is not* was read.**

## THE SOLE INVOKER OF POSITION 8 — and why it is this caller

Position 8 has **in-degree 6 from 5 distinct producers** (E3 · E5 · E11 · E13 · E14 · E15) and must be
invoked **exactly once**. All five producers are **totally ordered among themselves** along the spine, so:

- the fan-in is **join-SHAPED, not join-BEHAVED** — `independentGroups` is NONE, no fan-in draws from two
  different groups, and the wait-for-all is discharged **BY THE ORDER**;
- **no barrier, no ledger, no slot, no lane** is declared, and the undetermined-arrival ledger pattern is
  **deliberately not imported** — it is needed only where producers are incomparable, and these are a chain;
- the invoker is designated **STATICALLY**, which is sound here for exactly that reason.

**This caller is the designated invoker**, because its payload is the `--artifact` **without which the
member cannot be entered at all**: `--show`, `--decide` and `--deliver` each take it.

**The other five callers discharge and stop.** Their payloads land at their own proceed-points inside this
one invocation — E11 and E14 in the pre-decision screen, E15 at message shaping, E5 at destination
resolution, E3 at send time. **A read landing inside a still-open span is nesting, not a second entry.**

## Procedure (sync: finalize_then_read_before_proceed)

1. **Do not invoke the producer.** `compose_report_content` was invoked exactly once by the E7 caller.
2. **Confirm the filled draft `report.json` is FINALIZED and READABLE**, and **read it AS FIELDS** —
   evidence links, `unsupported_claims`, `open_questions`. **Where the draft carries no such field, the
   value is `null` and the reviewer is told so IN WORDS. A number the artifact never made may not appear on
   the one screen that decides whether something leaves the organisation.**
3. **Collect the already-discharged co-producer payloads**, each read by its own caller and none re-read
   here:
   - **E11** — the judgment's exclusion facts, from
     [sync_edge_judgment_to_delivery_invocation_skill](../sync_edge_judgment_to_delivery_invocation_skill/SKILL.md);
   - **E14** — the composition record's exclusion facts, from
     [sync_edge_compose_record_to_delivery_invocation_skill](../sync_edge_compose_record_to_delivery_invocation_skill/SKILL.md);
   - **E15** — the rendered PDF and its same-stem files, from
     [sync_edge_render_to_delivery_invocation_skill](../sync_edge_render_to_delivery_invocation_skill/SKILL.md);
   - **E5** — the recipient set's readable location, from
     [sync_edge_meetingopen_to_delivery_invocation_skill](../sync_edge_meetingopen_to_delivery_invocation_skill/SKILL.md);
   - **E3** — the send-credential draw point, from
     [sync_edge_credential_to_delivery_invocation_skill](../sync_edge_credential_to_delivery_invocation_skill/SKILL.md).
4. **Invoke [approve_and_deliver_report](../../../approve_and_deliver_report/SKILL.md) UNCHANGED, exactly
   once**, as one entry with three moments:
   1. **SHOW, and stop.** `python -m core.run --show --run-id <run> --artifact report.json`. **`--show`
      stays FULL** — the member's own grounding display. **In the SAME screen, put E11's and E14's
      exclusion-fact records in front of the reviewer, as themselves, at their own grain, not summarized
      away** — this is the *"name that limit when you show the grounding"* the member instructs its invoker
      to perform. **Nothing is decided or sent here.**
   2. **DECIDE — exactly ONE explicit decision from an IDENTIFIED, NAMED reviewer.**
      `python -m core.run --decide approve|reject|edit --reviewer "<name>" --run-id <run> --artifact
      report.json`. ***"Someone approved it" is refused.*** The approval record is written **BEFORE the
      outcome is routed**. ***ABSENCE OF A REJECTION IS NEVER APPROVAL.***
   3. **DELIVER only what was approved.** `python -m core.run --deliver --run-id <run> --artifact
      report.json --pdf <stem>.pdf …`. **It REFUSES ENTRY when no approval record is READABLE, and that
      preflight-stop stays live.** Sending is **IRREVERSIBLE**.
5. **The run ends here.** Position 8 is the terminus: `precedes` = `none`, `sequenceNext` = `none` — VALUES,
   not missing parts. **Nothing is handed forward and no forward successor may be fabricated.**

## Bounds this caller holds

- **NOTHING IS SENT WITHOUT AN EXPLICIT APPROVAL FROM A NAMED REVIEWER.** The gate stays **default-closed**;
  carrying more facts to the reviewer **strengthens** it and does not widen it. **There is no path from
  draft to any channel that bypasses it, and this caller creates none.**
- **The reviewer's name and decision are position 8's question**, asked there. This caller neither answers
  nor defaults it.
- **It does not compose, re-compose, format or re-format**, and an `edit` decision **records** the
  reviewer's edits rather than authoring them.
- **It does not re-elicit the recipient set.** See E5.
- **It does not summarize the exclusion facts** into a status line, a count, or a reassurance.
- **It converts no QUESTION into a BLOCK** and swallows no preflight.

## Guarantee

`finalize_then_read_before_proceed`, **AS FIELDS**, with the position-8 proceed-point: **read and shown
before the decision.** Payload: the filled draft artifact `report.json` itself — evidence links,
`unsupported_claims`, `open_questions` as fields. **Producer not invoked here; consumer invoked here,
exactly once.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [compose_report_content](../../../compose_report_content/SKILL.md), [approve_and_deliver_report](../../../approve_and_deliver_report/SKILL.md)
- reads -> [compose_report_content](../../../compose_report_content/SKILL.md)'s finalized `report.json`, directly and past position 7; guarantee **E13** and findings **S4** / **S5** in zoom_meeting_report_pipeline_sync.md; payload **E13** in zoom_meeting_report_pipeline_edge.md
- writes -> the single invocation of [approve_and_deliver_report](../../../approve_and_deliver_report/SKILL.md)
- nextSkill -> none — **position 8 is the TERMINUS and this is the last caller to invoke a member**
- nextInput -> none
- sourceInvocation -> zoom_meeting_report_pipeline_invocation.md
- edge -> **E13** `compose_report_content -> approve_and_deliver_report` (sync, shortcut, 6 -> 8, span 2)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_capture_to_compose_invocation_skill](../sync_edge_capture_to_compose_invocation_skill/SKILL.md)
- consumerInvokedHere -> true (statically designated sole invoker at position 8)
- coProducerCallers -> [sync_edge_credential_to_delivery_invocation_skill](../sync_edge_credential_to_delivery_invocation_skill/SKILL.md) (E3) · [sync_edge_meetingopen_to_delivery_invocation_skill](../sync_edge_meetingopen_to_delivery_invocation_skill/SKILL.md) (E5) · [sync_edge_judgment_to_delivery_invocation_skill](../sync_edge_judgment_to_delivery_invocation_skill/SKILL.md) (E11) · [sync_edge_compose_record_to_delivery_invocation_skill](../sync_edge_compose_record_to_delivery_invocation_skill/SKILL.md) (E14) · [sync_edge_render_to_delivery_invocation_skill](../sync_edge_render_to_delivery_invocation_skill/SKILL.md) (E15) — all discharge-and-stop
- parallelEdgeSamePair -> [sync_edge_compose_record_to_delivery_invocation_skill](../sync_edge_compose_record_to_delivery_invocation_skill/SKILL.md) (E14 — **NOT merged**)
- feedsJoin -> none (join-SHAPED, not join-BEHAVED; no barrier, no ledger)
- memberSkillsUnchanged -> true
