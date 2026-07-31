"""TRANSCRIPT_SEGMENT_MODEL — the unit a claim can point at and be checked against.

An utterance-level unit with a stable handle, an interval, the text, and the recognizer's own
confidence signals. The handle is stable RELATIVE TO ONE ARTIFACT — a citation is two hops,
`artifact_id` then `segment_id`, which is why this module does not mint artifact identity
(ZOOM_TRANSCRIPT_ARTIFACT owns that) and does not fill the speaker slot from nothing
(SPEAKER_ATTRIBUTION_BASIS owns that).

The confidence fields are carried because a caption format has nowhere to put them and
discarding them makes the question unaskable. Carrying them does NOT make them sufficient —
see `CONFIDENCE_LIMIT`, which travels with every artifact rather than living in a comment.
"""
from __future__ import annotations

import math

# The standing caveat. It is a value, not a docstring, so it lands in the artifact.
CONFIDENCE_LIMIT = (
    "`avg_logprob` and `no_speech_prob` are the recognizer's own signals and they DO NOT "
    "separate a confident correct line from a confident fabricated one: hallucinated output "
    "is documented to carry ELEVATED average log-probability while no-speech probability "
    "stays unexpectedly LOW, so both default filters pass it. These numbers bound nothing "
    "on their own; they are recorded so the question can be asked, not because they answer it."
)

ERROR_INDEPENDENCE_LIMIT = (
    "segment errors are not necessarily independent. When decoding is conditioned on the "
    "previous window, one confident-but-wrong segment poisons the conditioning context for "
    "every window after it. Check the profile's `condition_on_previous_text` before reading "
    "a bad passage as locally caused."
)


def _confidence(avg_logprob: float | None) -> float | None:
    """exp(avg_logprob) approximates a segment-level confidence. Approximates."""
    if avg_logprob is None:
        return None
    try:
        return round(math.exp(avg_logprob), 4)
    except OverflowError:
        return None


def build(raw_segments, *, speaker_basis: dict) -> list[dict]:
    """Cut the designated emission into utterance units.

    `raw_segments` is whatever the runtime yielded. `speaker_basis` comes from the speaker
    module — when its basis is `absent` the speaker key is written as an EXPLICIT absence,
    never as an empty string or a default label that would read as an unnamed person.
    """
    basis = speaker_basis.get("basis")
    out: list[dict] = []
    for i, s in enumerate(raw_segments):
        avg_logprob = getattr(s, "avg_logprob", None)
        seg = {
            "segment_id": f"seg_{i:05d}",
            "start_ms": int(round(getattr(s, "start", 0.0) * 1000)),
            "end_ms": int(round(getattr(s, "end", 0.0) * 1000)),
            "text": (getattr(s, "text", "") or "").strip(),
            "speaker": None if basis == "absent" else {"basis": basis, "label": None},
            "speaker_basis": basis,
            "confidence_signals": {
                "avg_logprob": avg_logprob,
                "approx_confidence": _confidence(avg_logprob),
                "no_speech_prob": getattr(s, "no_speech_prob", None),
                "compression_ratio": getattr(s, "compression_ratio", None),
            },
        }
        out.append(seg)
    return out


def summarize(segs: list[dict]) -> dict:
    """Counts only. Deliberately NOT an accuracy figure — see TRANSCRIPT_ACCURACY_METRIC_LIMIT."""
    spans = [s["end_ms"] - s["start_ms"] for s in segs]
    return {
        "segment_count": len(segs),
        "spanned_ms": sum(spans),
        "shortest_ms": min(spans) if spans else None,
        "longest_ms": max(spans) if spans else None,
        "confidence_limit": CONFIDENCE_LIMIT,
        "error_independence_limit": ERROR_INDEPENDENCE_LIMIT,
        "not_an_accuracy_figure": (
            "these are counts of what was emitted. Nothing here states how much of it is "
            "right, and no aggregate computed from them would either."
        ),
    }
