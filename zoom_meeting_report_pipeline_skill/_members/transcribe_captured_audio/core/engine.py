"""TRANSCRIPTION_ENGINE_PROFILE — the recognizer-at-settings that produced the words.

The member states that checkpoint, runtime and settings are **three independently variable
choices that are one unit of attribution**, and that the same separability which makes the
profile a tuple makes a PARTIAL RECORD WRONG. So this module writes the profile whole, and
`profile()` raises rather than returning a dict with a hole in it.

The operator has fixed the family to Whisper and the runtime to `faster-whisper`. That is a
`core/` VALUE — it makes one axis constant, it does not delete the other two and it does not
narrow the member. `large-v3` is the DEFAULT, not the only option: one install, the
checkpoint is a runtime argument, and switching is a lazy download rather than a reinstall.

Standard library plus `faster_whisper`.
"""
from __future__ import annotations

import os

RUNTIME = "faster-whisper"
RUNTIME_FORMAT = "CTranslate2"

# Checkpoints this runtime accepts. The invoking agent ASKS rather than assuming — the
# default is the one already in the local HuggingFace cache, so the default path downloads
# nothing. Sizes are approximate download footprints, recorded to make the cost of a
# non-default choice visible at the point of choosing.
CHECKPOINTS: dict[str, str] = {
    "large-v3": "highest published accuracy of the family; ~1.5 GB; DEFAULT (already cached)",
    "large-v3-turbo": "~7x lower latency than large-v3, small accuracy tradeoff; ~800 MB",
    "medium": "smaller and faster; noticeably weaker on non-English; ~1.5 GB",
    "small": "for machines that cannot hold the large checkpoints; ~500 MB",
}
DEFAULT_CHECKPOINT = "large-v3"

# Compute types. INT8 roughly 40% less memory for little added latency.
DEFAULT_COMPUTE_TYPE = "int8_float16"


class ProfileIncomplete(RuntimeError):
    """A profile was requested with an axis unset. A partial attribution is not a weaker
    attribution — it names something that could be any of several recognizers."""


def resolve_device(requested: str | None = None) -> tuple[str, str]:
    """Return (device, compute_type). Reported, never guessed silently."""
    if requested and requested != "auto":
        return requested, os.environ.get("WHISPER_COMPUTE_TYPE", DEFAULT_COMPUTE_TYPE)
    try:
        import torch  # noqa: PLC0415
        if torch.cuda.is_available():
            return "cuda", os.environ.get("WHISPER_COMPUTE_TYPE", DEFAULT_COMPUTE_TYPE)
    except Exception:
        pass
    # CPU cannot use float16 kernels; int8 is the honest fallback.
    return "cpu", os.environ.get("WHISPER_COMPUTE_TYPE", "int8")


def profile(checkpoint: str, *, device: str, compute_type: str, settings: dict) -> dict:
    """The attribution tuple, whole. Raises if any axis is unset.

    `settings` must already carry the decoding choices that change what the model says —
    not a subset chosen for brevity. Two settings matter enough to be named in the member's
    own material and are asserted present here:

      * `vad_filter`  — whether the pre-recognition gate ran at all
      * `condition_on_previous_text` — whether a window's decoding is conditioned on the
        previous window's transcript. This is the axis along which ONE confident-but-wrong
        segment poisons every window after it, so a profile that omits it cannot explain
        the shape of its own errors.
    """
    if not checkpoint:
        raise ProfileIncomplete("checkpoint unset — the profile names no recognizer")
    if not device or not compute_type:
        raise ProfileIncomplete("runtime axis unset (device/compute_type)")
    for required in ("vad_filter", "condition_on_previous_text"):
        if required not in settings:
            raise ProfileIncomplete(
                f"settings missing `{required}` — it changes what the model says, so a "
                f"profile without it does not identify the recognizer that ran"
            )
    return {
        "checkpoint": checkpoint,
        "runtime": RUNTIME,
        "runtime_format": RUNTIME_FORMAT,
        "device": device,
        "compute_type": compute_type,
        "settings": dict(settings),
        "unit": ("checkpoint, runtime and settings are ONE unit of attribution — this "
                 "profile is the subject that later obligations attach to, and a partial "
                 "record of it is wrong rather than merely incomplete"),
    }


def load(checkpoint: str, device: str, compute_type: str):
    """Instantiate the recognizer. Import is local so the module can be read, and the
    profile recorded, on a machine where the runtime is not installed."""
    from faster_whisper import WhisperModel  # noqa: PLC0415
    return WhisperModel(checkpoint, device=device, compute_type=compute_type)
