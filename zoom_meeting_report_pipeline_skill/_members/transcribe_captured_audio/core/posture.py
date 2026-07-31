"""AUDIO_PROCESSING_LOCALITY — does the audio leave the machine that recorded it?

Three postures, not three prices. Each carries a different obligation, and the obligation
attaches at the moment of the choice, not at the moment something goes wrong.

This build is `local_runtime` and that is a `core/` VALUE. The member is not narrowed by it:
the other postures stay describable, and a later build that transmits audio must record the
posture it actually took and satisfy what that posture owes.
"""
from __future__ import annotations

POSTURES: dict[str, dict] = {
    "local_runtime": {
        "what": "the recognizer runs in this process; audio and transcript stay on this machine",
        "third_party": None,
        "owes": ("nothing to a processor — no processing relationship is created. The cost "
                 "is hardware and time, not governance."),
    },
    "hosted_api": {
        "what": "audio is transmitted to a third-party recognizer",
        "third_party": "the API vendor",
        "owes": ("a signed Data Processing Agreement BEFORE any file is transferred, plus a "
                 "data protection impact assessment and ongoing governance. The audio is "
                 "personal data the moment an identifiable person speaks in it."),
    },
    "platform_native": {
        "what": "the conferencing platform transcribes its own recording",
        "third_party": "the platform (already holds the recording by construction)",
        "owes": ("no NEW processor, but the transcript must have been enabled BEFORE the "
                 "meeting was recorded — it is not generated retroactively."),
    },
}

THIS_BUILD = "local_runtime"


class PostureUnsettled(RuntimeError):
    """Recognition was reached without the posture being settled. The member's own rule is
    that the posture is what every later stage runs INSIDE — an unsettled posture is not a
    default, it is a stage that has not happened."""


def settle(name: str = THIS_BUILD) -> dict:
    """Settle and RECORD the posture. Returns the record; never returns silently on an
    unknown name."""
    if name not in POSTURES:
        raise PostureUnsettled(
            f"unknown posture {name!r}. Known: {', '.join(POSTURES)}. Inventing a fourth "
            f"posture here would put a processing relationship outside the record."
        )
    row = POSTURES[name]
    return {
        "posture": name,
        "what": row["what"],
        "third_party": row["third_party"],
        "owes": row["owes"],
        "settled_before_recognition": True,
    }
