"""Execution layer for the transcribe_captured_audio composite (통합 스킬 3).

The nine member skills stay code-free concept/governance artifacts. This package is the
runtime that carries out what they govern — the stage BETWEEN capture and judgment:

- posture   : AUDIO_PROCESSING_LOCALITY — settles and RECORDS whether the audio leaves the
              machine that recorded it. This build is `local_runtime`: faster-whisper runs
              in-process, nothing is transmitted, no processor relationship is created.
- gate      : VOICE_ACTIVITY_DETECTION_STAGE — the pre-recognition gate. Records what was
              admitted AND what the setting cost, because the two losses trade against each
              other and there is no setting at which neither occurs.
- engine    : TRANSCRIPTION_ENGINE_PROFILE — the hub. checkpoint + runtime + settings are
              THREE INDEPENDENTLY VARIABLE CHOICES THAT ARE ONE UNIT OF ATTRIBUTION. A
              partial record is wrong, so the profile is written whole or not at all.
- timing    : TRANSCRIPTION_TIMING_MODE — batch or streaming are different recognition
              systems. This build is `batch`: one emission, so the designation question
              ("which emission is the record?") is ANSWERED, not absent.
- segments  : TRANSCRIPT_SEGMENT_MODEL — cuts the emission into utterance units each of
              which a claim can point at and be checked against.
- speaker   : SPEAKER_ATTRIBUTION_BASIS — an acoustic label is not a person. With
              diarization deferred, attribution is recorded ABSENT, not defaulted.
- artifact  : ZOOM_TRANSCRIPT_ARTIFACT — the envelope: one identifier, origin, and the
              constraints under which the contents were produced.
- claim     : TRANSCRIPT_EVIDENCE_CLAIM (+ TRANSCRIPT_ACCURACY_METRIC_LIMIT) — the sink.
              States the strongest honest claim a line supports, and no more.
- preflight : the RUN PREFLIGHT surface — every input this stage needs, present or absent,
              what each is for and how to supply the missing ones. It measures and reports;
              it transcribes nothing, loads no model and writes no file. It also refuses to
              answer the two questions this composite ASKS (checkpoint, language).
- run       : orchestrate the above with a preflight stop.

WHAT THIS LAYER EXISTS TO PREVENT

A transcript is a HYPOTHESIS rendered in the same voice as a fact. Nothing in the text
distinguishes a word the model was certain of from a word it invented over silence. And the
two signals that exist to catch that — `avg_logprob` and `no_speech_prob` — READ NORMAL on
fabricated segments: hallucinated output carries elevated average log-probability while
no-speech probability stays unexpectedly low, so both filters pass it.

So this layer never emits bare text. Every artifact carries the profile that produced it,
the gate that fed it, the confidence signals AND the standing statement of what those
signals cannot separate. `verified` is not a field here and neither is `accurate`.

Deliberately NOT here: capture (bot_join_and_capture, 통합 스킬 2b, which hands over the
audio and whose recorder decided channel origin before this stage existed), and judgment
(통합 스킬 4). This composite does not collect, does not observe what it was not there for,
and does not judge.

Requires `faster-whisper` at run time. No credential is needed for the default path —
the checkpoint is a public model and nothing leaves the machine.
"""

from . import (posture, gate, engine, timing, segments, speaker, artifact, claim,  # noqa: F401
               preflight)

__all__ = [
    "posture", "gate", "engine", "timing", "segments", "speaker", "artifact", "claim",
    "preflight", "run",
]

# `run` is DELIBERATELY NOT eagerly imported. It is the module the documented command
# executes as `__main__` (`python -m core.run`), and importing it here makes the interpreter
# load it TWICE — once as `core.run`, once as `__main__` — which emits a RuntimeWarning on
# every documented invocation. `from core import run` still works.
