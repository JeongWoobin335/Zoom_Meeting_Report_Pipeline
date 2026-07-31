---
name: sync_edge_capture_to_compose_invocation_skill
description: "Edge invocation caller for sync edge E7, bot_join_and_capture -> compose_report_content (positions 3 -> 6, forward shortcut, span 3). Carries the meeting's own moment for meeting_datetime, ISO 8601 WITH THE TIME OF DAY, read DIRECTLY past positions 4 and 5 from the durable run record the capture stage resumed against — and if that moment is genuinely unknown, carries NOTHING so the consumer's own omit-both rule applies. The statically designated invoker of position 6. Calls both composites UNCHANGED."
---

# sync_edge_capture_to_compose_invocation_skill

Caller skill owning the sync calling behavior of edge **E7** — positions **3 → 6**, forward shortcut, span
3. It does not modify either composite; it sequences them and preserves
`finalize_then_read_before_proceed`.

## WHICH FILE THIS CALLER OPENS — the question G4 / M4 / H4 / S2 handed to this step, SETTLED HERE

The consumer's own words: *"`meeting_datetime` is the same moment in **ISO 8601 WITH THE TIME OF DAY**
(`2026-07-29T15:32:00`), **taken from the run record the capture stage wrote** — not re-derived, and not the
composing moment."*

The upstream steps recorded the ambiguity and refused to guess: `bot_join_and_capture` writes `result.json`,
but it also states that it **"writes nothing at run grain and mints nothing"**, and the run-GRAIN record
belongs to `meeting_open_and_invite`. **The invocation step was told to settle which file on disk this
caller actually opens. It is settled here, on the files themselves.**

**The on-disk facts, checked rather than assumed:**

| file | what it actually carries |
|---|---|
| `<MEETING_CAPTURE_DIR>/<number>/result.json` — the capture stage's own file | `meeting_number` · `bot_name` · `ok` · `reason` · `audio_path` · `audio_frames` · `recorder_error` · `audio_mix` · `capture_gaps`. **NO TIMESTAMP OF ANY KIND. No start, no end, no collection time.** |
| `<MEETING_RUN_DIR>/run_<meeting>_<stamp>.json` — the run record position 3 is RESUMED AGAINST | `run_id` · `opened_at` · **`meeting.start_time` · `meeting.timezone` · `meeting.duration`** (the meeting **as scheduling actually left it**) · `step_order` · `step` · `invitees` |

> **RULING: this caller opens `<MEETING_RUN_DIR>/run_<meeting>_<stamp>.json` and reads
> `meeting.start_time` (with `meeting.timezone`).** It is the **only** ISO 8601 moment-of-the-meeting
> anywhere in this pipeline, and it is the record the capture stage **resumed against** — which is the sense
> in which it is *"the run record the capture stage wrote"* is satisfiable at all, since the capture stage
> writes nothing at run grain.
>
> **THE EDGE IS NOT REORIENTED.** E7's producer stays `bot_join_and_capture`, as the edge step settled it on
> the consumer's literal words. **What is settled here is the FILE and the KEY, which is this step's
> question and no other step's.** No sixteenth edge is minted, no member is changed, and no new reader is
> invented.

**And the honest residual, recorded rather than papered over:** `meeting.start_time` is the meeting's
**scheduled** moment, not a measurement of when speech began. **That is the pipeline's honest best, and it
is not silently upgraded.** Where the key is absent or unparsable — an instant meeting created with no
`start_time` — **this caller carries NOTHING for either date field** and the consumer's own rule governs:
***"If the moment is genuinely unknown, omit BOTH."*** **It is never substituted by the composing moment, by
a file's mtime, by the capture directory's timestamp, or by any derivation.** *A date without its time is
not a smaller truth here; it is a name collision waiting for the second document.*

## why the missing read is expensive — the observed failure this caller exists to stop

The producer of the draft records it: *"A run emitted only the human line, and both the cover and the PDF
filename lost the time … the `draft → approved` re-render — same date, same title — **silently overwrote the
draft PDF and its render record, so what went to the reviewer could no longer be recovered.**"*

**This is exactly the class of thing the composite exists to stop being carried by hand.**

## POSITION IS NOT SATISFACTION — and this caller therefore INVOKES

Positions 4 and 5 ran between the producer and the consumer. **Neither carries the meeting's moment**, and
the consumer forbids re-deriving it. **Being ordered after position 3 guarantees only that position 3 ran;
*ran* is not *was read*.**

Position 6 has **in-degree 3** (E7 · E9 · E10) over a producer set that is **totally ordered among itself**
(positions 3 < 4 < 5), so the fan-in is **join-SHAPED, not join-BEHAVED**: `independentGroups` is NONE, no
fan-in draws from two different groups, and the wait-for-all is discharged **BY THE ORDER**. **No barrier,
no ledger, no slot** — and the undetermined-arrival ledger pattern is **deliberately not imported**, because
it is unsound only where producers are incomparable and these are not.

**This caller is the statically designated invoker**, and the reason is about the payload: **a shortcut's
guarantee is persistence across an interval, and persistence is only demonstrable by reading AFTER the
interval.** A caller that read the moment before positions 4 and 5 ran would have performed an ordinary
adjacent read and tested nothing. **The caller that runs last at a consumer is the caller that invokes.**

## Procedure (sync: finalize_then_read_before_proceed)

1. **Do not invoke the producer.** `bot_join_and_capture` was invoked exactly once by the E2 caller.
2. **Open `<MEETING_RUN_DIR>/run_<meeting>_<stamp>.json` DIRECTLY, past positions 4 and 5**, and read
   `meeting.start_time` with `meeting.timezone`. Confirm the record is closed and readable.
3. **Normalize to ISO 8601 WITH THE TIME OF DAY** without inventing precision. **If the value is absent or
   unparsable, carry nothing** and record that both date fields are to be omitted. **Do not substitute.**
4. **Collect the co-producers' already-discharged payloads:** E9's citable unit set and artifact path from
   [sync_edge_transcript_to_compose_invocation_skill](../sync_edge_transcript_to_compose_invocation_skill/SKILL.md),
   and E10's judgment document from
   [sync_edge_judgment_to_compose_invocation_skill](../sync_edge_judgment_to_compose_invocation_skill/SKILL.md).
   **Both must have discharged before this step. Neither is re-read on their behalf and neither producer is
   re-invoked.**
5. **Only then invoke [compose_report_content](../../../compose_report_content/SKILL.md) UNCHANGED, exactly
   once**, with the two boundary artifacts and the moment. **It has NO `core/`; the composing is the
   invoking agent's own reasoning.**
6. **Its BLOCKING questions are ITS OWN and are asked THERE — consent linkage, and the redaction decision.**
   **Neither may be front-loaded**: what must be redacted cannot honestly be answered before the meeting
   happened. While either is unestablished the report is **SUPPRESSED — a suppression, not a warning** —
   and that suppression stays live.

## Bounds this caller holds

- **It hands over no invitee list.** `meeting_open_and_invite → compose_report_content` is a **settled
  non-edge**: that consumer names no invitee input, its handover roster is a closed seven-key set with no
  slot for one, and `participants` is closed three ways. **This caller reads the run record for ONE key and
  carries nothing else out of it.**
- **It does not compose, does not summarize a speaker's remarks, and writes no sentence of the report.**
- **It does not fill `participants`.** This pipeline carries no speaker attribution; the field is **simply
  absent**, never `unknown` and never an empty heading.
- **It swallows no preflight and converts no QUESTION into a BLOCK.**

## Guarantee

`finalize_then_read_before_proceed`, discharged by a **direct read past an interval in which two other
members ran**. Payload: the meeting's own moment for `meeting_datetime`, ISO 8601 with the time of day —
**or nothing, so the consumer omits both date fields.** **Producer not invoked here; consumer invoked here,
exactly once.**

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [bot_join_and_capture](../../../bot_join_and_capture/SKILL.md), [compose_report_content](../../../compose_report_content/SKILL.md)
- reads -> the durable run record `<MEETING_RUN_DIR>/run_<meeting>_<stamp>.json` that [bot_join_and_capture](../../../bot_join_and_capture/SKILL.md) was resumed against, at key `meeting.start_time`; guarantee **E7** and finding **S2** in zoom_meeting_report_pipeline_sync.md; payload **E7** and finding **G4** in zoom_meeting_report_pipeline_edge.md
- alsoReads -> [meeting_open_and_invite](../../../meeting_open_and_invite/SKILL.md) — the composite whose `core/runstate.py` writes that record. **Named for the file's provenance only; this is NOT an edge and no caller exists for it.**
- writes -> the single invocation of [compose_report_content](../../../compose_report_content/SKILL.md), carrying E7's moment with E9's and E10's already-discharged payloads
- nextSkill -> [sync_edge_compose_to_render_invocation_skill](../sync_edge_compose_to_render_invocation_skill/SKILL.md)
- nextInput -> [compose_report_content](../../../compose_report_content/SKILL.md)'s filled draft, WHOLE, as seven named fields
- sourceInvocation -> zoom_meeting_report_pipeline_invocation.md
- edge -> **E7** `bot_join_and_capture -> compose_report_content` (sync, shortcut, 3 -> 6, span 3)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_credential_to_capture_invocation_skill](../sync_edge_credential_to_capture_invocation_skill/SKILL.md)
- consumerInvokedHere -> true (statically designated invoker at position 6)
- coProducerCallers -> [sync_edge_transcript_to_compose_invocation_skill](../sync_edge_transcript_to_compose_invocation_skill/SKILL.md) (E9) · [sync_edge_judgment_to_compose_invocation_skill](../sync_edge_judgment_to_compose_invocation_skill/SKILL.md) (E10) — both discharge-and-stop
- feedsJoin -> none (join-SHAPED, not join-BEHAVED; no barrier, no ledger)
- memberSkillsUnchanged -> true
