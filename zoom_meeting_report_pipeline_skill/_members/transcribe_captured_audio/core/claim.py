"""TRANSCRIPT_EVIDENCE_CLAIM (+ TRANSCRIPT_ACCURACY_METRIC_LIMIT) — the sink.

The strongest honest statement about a line of transcript, and no more. Every earlier bound
flows here; this module states the claim and COMPUTES NONE OF THE BOUNDS — it gathers them
by name from the producers that own them.

The J2 barrier in the composite is why: five producers feed this node, and four of them lie
on one lane, so waiting for the last implies the other three RAN. Ran is not read. This
module therefore requires all five bounds to be handed in, and raises if one is missing
rather than reconstructing it.

TRANSCRIPT_ACCURACY_METRIC_LIMIT is realized as `AGGREGATE_LIMIT` below: a published error
rate is a property of a recognizer measured on a corpus, and it says nothing about WHICH
words in THIS recording are wrong. Word Error Rate weights every token equally, so a
misrecognized name, figure, or decision verb counts exactly as a misrecognized particle —
and a meeting's value is concentrated in precisely those tokens.
"""
from __future__ import annotations

AGGREGATE_LIMIT = (
    "No aggregate accuracy figure applies to any single line here. Word Error Rate is "
    "computed at the lexical level with UNIFORM COST per token, so it cannot say which "
    "words were lost — a misrecognized personal name, number, or decision verb scores the "
    "same as a misrecognized function word. It is measured on a corpus, not on this "
    "recording, and improvement in it does not guarantee any perceptible improvement for a "
    "reader of this transcript. Treat any published figure as a fact about the recognizer, "
    "never as a per-line guarantee."
)

REQUIRED_BOUNDS = ("engine_profile", "accuracy_limit", "speaker_basis", "timing_mode",
                   "segment_unit")


class BoundMissing(RuntimeError):
    """A bound was not handed in. The claim's own rule is to gather bounds BY NAME and
    compute none of them — reconstructing a missing bound here would substitute an
    inference for a read, which is the exact substitution the barrier exists to prevent."""


def claim_for_artifact(*, bounds: dict, channel: str | None) -> dict:
    """The claim this artifact supports, stated whole.

    `channel` is the capture channel the audio came from. When it is unknown — as it is for
    a single mixed loopback stream — the absence is WRITTEN WHERE THE BOUND WOULD HAVE
    STOOD. An unstated channel is not a weaker qualification; it is a missing one.
    """
    missing = [b for b in REQUIRED_BOUNDS if b not in bounds or bounds[b] is None]
    if missing:
        raise BoundMissing(
            "cannot state the claim — bounds not handed in: " + ", ".join(missing) +
            ". Gather them by name from their producers; do not compute them here."
        )

    prof = bounds["engine_profile"]
    engine_phrase = (f"{prof['checkpoint']} on {prof['runtime']} "
                     f"({prof['device']}/{prof['compute_type']}) at the recorded settings")

    return {
        "form": ("This text is the recognizer's HYPOTHESIS for the audio in the stated "
                 "interval of the stated channel, produced by the stated engine at the "
                 "stated settings."),
        "engine": engine_phrase,
        "channel": channel,
        "channel_absence": None if channel else (
            "NOT STATED. This capture is a single mixed stream with no separate microphone "
            "channel, so channel origin does not exist in it. The absence is written here "
            "because a claim with an unstated subject-channel is not a weaker claim — it is "
            "one whose subject is unfixed."
        ),
        "timing": bounds["timing_mode"].get("mode"),
        "designation": bounds["timing_mode"].get("designation"),
        "speaker": bounds["speaker_basis"].get("basis"),
        "speaker_meaning": bounds["speaker_basis"].get("meaning"),
        "aggregate_limit": AGGREGATE_LIMIT,
        "confidence_limit": bounds["accuracy_limit"],
        "unit": bounds["segment_unit"],
        "what_this_is_NOT": [
            "not a record of what was said — a record is made by someone who was there",
            "not 'X said Y' — no observation on this side has a person as its subject",
            "not verified — a recognizer offers no read-back against the truth of the audio",
            "not uniformly reliable — the confidence signals do not separate a confident "
            "correct line from a confident fabricated one",
        ],
        "ceiling": ("The strongest honest claim is the form above. It is a ceiling set by "
                    "what the evidence contains, not a gap that a better model closes."),
    }
