---
name: sync_edge_capture_to_transcript_invocation_skill
description: "Edge invocation caller for sync edge E6, bot_join_and_capture -> transcribe_captured_audio (positions 3 -> 4, spine, span 1). The background capture task EXITS having written meeting_audio.wav AND result.json — exit is the finalize — and this caller reads result.json as PART OF THE PAYLOAD before handing the wav on and invoking transcribe_captured_audio. The named capture gaps travel as gaps. No held call. Calls both composites UNCHANGED."
---

# sync_edge_capture_to_transcript_invocation_skill

Caller skill owning the sync calling behavior of edge **E6** — positions **3 → 4**, spine, span 1. It does
not modify either composite; it sequences them and preserves `finalize_then_read_before_proceed`.

## EXIT IS THE FINALIZE — the background wait stays background

`bot_join_and_capture`'s session runner **joins, records, detects meeting end, writes
`<MEETING_CAPTURE_DIR>/<number>/meeting_audio.wav` + `result.json`, and EXITS**. Meeting-end = process exit
= notification.

> **This caller is discharged by the background task's EXIT and its two files — NEVER by holding the
> capture call open.** Holding it would kill the session on a long meeting. The wait is **inside** position
> 3's own procedure and is preserved unchanged; what is finalized is the artifact the wait produces, and
> what is read is that artifact.

## `result.json` IS PART OF THE PAYLOAD, not packaging

The producer says it in its own words: every named capture gap is *"written to `result.json` beside the
`.wav` and **read by the transcription stage**; they are not narrated. **A gap in the record is not a caveat
to recite — it is a fact the next stage consumes.**"*

**A run whose microphone silently failed and a run where the operator said nothing produce identical
audio.** Only `result.json` tells them apart. **The `.wav` alone does not discharge this guarantee.**

`result.json` carries: `meeting_number` · `bot_name` · `ok` · `reason` · `audio_path` · `audio_frames` ·
`recorder_error` · `audio_mix` (the devices, rates and per-source levels **actually mixed**) ·
`capture_gaps` (`loopback_absent`, `microphone_absent`, `*_silent`, `mix_clipped`, `capture_never_started`,
…).

**Either audio side may be absent, and the named gap travels as a gap.** The session runner refuses only
when NEITHER side opened; otherwise it records what it has and names the gap. **This caller does not repair,
suppress or summarize a gap, and does not convert one into a block.**

## Procedure (sync: finalize_then_read_before_proceed)

1. **Do not invoke the producer.** `bot_join_and_capture` was invoked exactly once by
   [sync_edge_credential_to_capture_invocation_skill](../sync_edge_credential_to_capture_invocation_skill/SKILL.md)
   (E2), by resume.
2. **Wait for the background task's COMPLETION NOTIFICATION.** Do not poll it with extra tasks and do not
   hold a call open across it. **Exit is the finalize.**
3. **Read `<MEETING_CAPTURE_DIR>/<number>/result.json` — the closed held/missed record — in full**, and
   confirm `meeting_audio.wav` is closed and readable. A `result.json` that cannot be read means the capture
   is not finalized; **do not proceed to recognition on the `.wav` alone.**
4. **Only then invoke [transcribe_captured_audio](../../../transcribe_captured_audio/SKILL.md) UNCHANGED,
   exactly once**, handing the `.wav` and binding the capture run:
   `python -m core.run --audio "<path>\meeting_audio.wav" --language ko --source-run <capture run id>`.
   Carry the named gaps forward as facts the consumer reads — **not as narration.**
   **Its own preflight and its own refusals stay live; this caller swallows neither.**
5. **The recognizer runs in the background and notifies.** Await that notification; do not hold it
   synchronously.

## Bounds this caller holds

- **The recognizer checkpoint and the meeting language are position 4's question**, asked by position 4.
  This caller neither front-loads nor defaults them.
- **It writes no record of its own** and does not restate `result.json` into a second store.
- **It reports gaps to the operator only where the stage's own reporting rule reports them** — a gap in the
  record is a fact the next stage consumes, not a caveat to recite.

## Guarantee

`finalize_then_read_before_proceed`, discharged by the **background task exiting with both files closed**.
Payload: `meeting_audio.wav` **+ `result.json`** (held/missed record, named capture gaps, devices/rates/
per-source levels actually mixed) **+ the capture run id**. **Producer not invoked here; consumer invoked
here** (position 4 has in-degree 1 — no barrier, direct invocation).

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> [bot_join_and_capture](../../../bot_join_and_capture/SKILL.md), [transcribe_captured_audio](../../../transcribe_captured_audio/SKILL.md)
- reads -> [bot_join_and_capture](../../../bot_join_and_capture/SKILL.md)'s finalized `meeting_audio.wav` + `result.json`; guarantee **E6** in zoom_meeting_report_pipeline_sync.md; payload **E6** in zoom_meeting_report_pipeline_edge.md
- writes -> the single invocation of [transcribe_captured_audio](../../../transcribe_captured_audio/SKILL.md)
- nextSkill -> [sync_edge_transcript_to_judgment_invocation_skill](../sync_edge_transcript_to_judgment_invocation_skill/SKILL.md)
- nextInput -> [transcribe_captured_audio](../../../transcribe_captured_audio/SKILL.md)'s sealed `<artifact_id>.json`
- sourceInvocation -> zoom_meeting_report_pipeline_invocation.md
- edge -> **E6** `bot_join_and_capture -> transcribe_captured_audio` (sync, spine, 3 -> 4, span 1)
- producerInvokedHere -> false
- producerInvokedBy -> [sync_edge_credential_to_capture_invocation_skill](../sync_edge_credential_to_capture_invocation_skill/SKILL.md)
- consumerInvokedHere -> true (in-degree 1; no barrier)
- feedsJoin -> none
- memberSkillsUnchanged -> true
