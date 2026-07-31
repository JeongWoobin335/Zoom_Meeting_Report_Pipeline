"""VOICE_ACTIVITY_DETECTION_STAGE — the pre-recognition gate.

The member's whole content is a tradeoff with NO SETTING AT WHICH NEITHER LOSS OCCURS. This
module exists to make that recordable instead of implicit, because both losses are SILENT:

  * gate ON, conservative (the shipped default) — silence is stripped before it can be
    hallucinated over, and the cost is that the detector is slow to trigger and quick to cut
    off: it clips word beginnings, clips endings, and occasionally DROPS ENTIRE SHORT
    PHRASES. A dropped phrase leaves no gap marker. "아니요" is one second long and can be
    the most consequential second in the meeting.
  * gate OFF — every short utterance survives, and non-speech reaches a model that was
    trained on pairs where non-speech was sometimes matched with arbitrary text. It produces
    coherent, entirely fabricated sentences, often looping.

So the gate's outcome IS the recognizer's input, and neither setting is the safe one. What
this module refuses to do is let the choice go unrecorded.
"""
from __future__ import annotations

DEFAULT_MIN_SILENCE_MS = 2000

TRADEOFF = {
    "gate_on": ("non-speech is withheld from the recognizer, which is what it was tuned "
                "for; the cost is clipped word onsets and offsets and whole short "
                "utterances dropped, with NO marker left where they were"),
    "gate_off": ("every short utterance reaches the recognizer; the cost is that silence "
                 "and noise reach it too, and it answers them with fluent invented text"),
    "no_neutral_setting": ("there is no threshold at which neither loss occurs. Choosing is "
                           "mandatory; only the record of what was chosen is optional, and "
                           "this module removes that option."),
}


def gate_record(*, enabled: bool, min_silence_ms: int | None = None,
                threshold: float | None = None) -> dict:
    """Record the gate as configured, with the loss it accepted named in the same object.

    The loss is written as a property of the choice, not as a warning attached to it — a
    caveat someone must remember is not a record.
    """
    return {
        "enabled": enabled,
        "detector": "silero (integrated in faster-whisper)" if enabled else None,
        "min_silence_ms": (min_silence_ms if min_silence_ms is not None
                           else DEFAULT_MIN_SILENCE_MS) if enabled else None,
        "threshold": threshold,
        "loss_accepted": TRADEOFF["gate_on"] if enabled else TRADEOFF["gate_off"],
        "loss_avoided": TRADEOFF["gate_off"] if enabled else TRADEOFF["gate_on"],
        "no_neutral_setting": TRADEOFF["no_neutral_setting"],
        "silent": ("both losses are silent — a dropped phrase leaves no gap and a "
                   "fabricated phrase arrives looking like speech. Neither is detectable "
                   "in the transcript alone."),
    }


def admitted_record(*, segment_count: int, admitted_seconds: float,
                    source_seconds: float | None) -> dict:
    """What actually reached recognition. `admitted != source` is the gate's real effect and
    is stated as a measurement, never inferred from the setting."""
    rec: dict = {
        "segments_admitted": segment_count,
        "seconds_admitted": round(admitted_seconds, 3),
        "seconds_in_source": round(source_seconds, 3) if source_seconds else None,
    }
    if source_seconds:
        withheld = max(0.0, source_seconds - admitted_seconds)
        rec["seconds_withheld"] = round(withheld, 3)
        rec["withheld_note"] = (
            "withheld audio was NOT transcribed. Whether any of it was speech is not "
            "knowable from this side — that is exactly the gate's accepted loss."
        )
    return rec
