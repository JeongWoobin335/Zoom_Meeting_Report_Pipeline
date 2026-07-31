"""TRANSCRIPTION_TIMING_MODE — batch and streaming are different recognition systems.

Not one system at two speeds. In batch the network may look FORWARD past the current point
to disambiguate it; in streaming, looking forward IS latency, so it is not done. Vendors
commonly run a separate model for streaming. The measured gap is largest on noisy audio,
heavy accents, and CODE-SWITCHED sentences — which is where Korean technical meetings live.

Streaming emits provisional partials, revises them, then a final. Two emissions that
disagree exist, and something must designate which one is THE RECORD.

This build is `batch`, and that makes the designation question ANSWERED rather than absent:
one emission, so the record is that emission. The member's point survives — a downstream
reader is told the question was asked and how it resolved, not left to assume there was only
ever one thing to read.
"""
from __future__ import annotations

MODES = {
    "batch": {
        "whole_audio_available": True,
        "may_look_forward": True,
        "emissions": "one",
        "accuracy": "higher — full context available at every point",
    },
    "streaming": {
        "whole_audio_available": False,
        "may_look_forward": False,
        "emissions": "provisional partials, revised, then a final",
        "accuracy": "lower — looking forward would be latency, so it is not done",
    },
}

THIS_BUILD = "batch"


def mode_record(name: str = THIS_BUILD) -> dict:
    if name not in MODES:
        raise ValueError(f"unknown timing mode {name!r}")
    row = MODES[name]
    rec = {
        "mode": name,
        "whole_audio_available": row["whole_audio_available"],
        "may_look_forward": row["may_look_forward"],
        "emissions": row["emissions"],
        "accuracy_posture": row["accuracy"],
    }
    if name == "batch":
        rec["designation"] = (
            "ANSWERED, not absent: batch emits once, so the designation question — which "
            "emission is the record — does not arise. It was asked and resolved, and this "
            "field is the resolution rather than a gap."
        )
        rec["why_available"] = (
            "this composite begins AFTER capture is finished, so the whole audio exists by "
            "construction. Nothing is given up by not streaming."
        )
    else:
        rec["designation"] = (
            "REQUIRED: provisional and final both existed and disagree. The designation "
            "must name which one this artifact carries."
        )
        rec["designated_emission"] = None
    return rec
