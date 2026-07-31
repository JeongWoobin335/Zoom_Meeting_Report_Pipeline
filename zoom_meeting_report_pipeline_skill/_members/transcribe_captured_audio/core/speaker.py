"""SPEAKER_ATTRIBUTION_BASIS — an acoustic label is not a person.

Two claims are available and must never be conflated:

  1. *these turns came from acoustically distinct sources* — supported by diarization
  2. *this turn was spoken by [named person]* — NOT supported by diarization

Diarization assigns generic labels (`SPEAKER_00`) by acoustic characteristics, language-
agnostically. Binding a label to a person is a SEPARATE ACT performed with information from
outside the audio, and nothing in the diarization output supplies it.

Two facts make this build's answer simpler and worse than the general case:

  * Diarization is DEFERRED by the operator. Deferred is not excluded — this module keeps
    the full vocabulary and the deferral is a `core/` schedule fact.
  * The capture is a SINGLE MIXED loopback stream with no separate microphone channel, so
    channel origin does not exist in these recordings. The usual shortcut — "the microphone
    channel has one speaker and their identity comes from the capture arrangement, not from
    acoustics" — is unavailable. Mixing happened at capture time and no later processing
    recovers it.

So with diarization off there is no attribution at all. Not weaker attribution: ABSENT. This
module makes that state explicit rather than letting unattributed lines read as if speakers
merely went unrecorded.

Turning diarization ON is not only a compute cost. Extracting voice embeddings or building
speaker profiles moves the processing into GDPR Article 9 (special category), which requires
explicit, documented, opt-in consent — legitimate interests and contractual necessity are
not available bases. That is a consent-relevant decision at a place that looks like a flag.
"""
from __future__ import annotations

BASIS_KINDS = {
    "absent": ("no attribution was attempted. Lines carry no speaker and none is implied. "
               "This is a statement about the evidence, not a placeholder for a name."),
    "acoustic_only": ("turns were separated by acoustic characteristics and carry generic "
                      "labels. Supports 'these turns came from distinct sources'. Does NOT "
                      "support 'this turn was spoken by X'."),
    "externally_bound": ("an acoustic label was bound to a person using information from "
                         "OUTSIDE the audio. The binding's source must be named; without a "
                         "source the binding is an assertion, not a record."),
    "channel_origin": ("the speaker follows from the capture arrangement — a dedicated "
                       "channel carrying one known participant. Not available here: this "
                       "capture is a single mixed stream."),
}


def absent_record(*, reason: str, channel_origin_available: bool = False) -> dict:
    """The honest record when no diarizer ran."""
    return {
        "basis": "absent",
        "meaning": BASIS_KINDS["absent"],
        "reason": reason,
        "channel_origin_available": channel_origin_available,
        "channel_origin_note": BASIS_KINDS["channel_origin"],
        "labels_present": False,
        "person_level": ("not knowable from here. No observation made on this side has a "
                         "person as its subject, so no accumulation of them produces one."),
        "recoverable_later": ("re-running with diarization enabled would yield "
                              "`acoustic_only`, which is still not a person. Binding a "
                              "label to a person needs information from outside the audio "
                              "and would move the processing into a consent regime that "
                              "requires explicit opt-in."),
    }


def acoustic_record(*, label_count: int, overlap_note: bool = True) -> dict:
    """The record when a diarizer DID run. Kept complete though this build does not call it —
    the member is a full member and deferring the diarizer does not narrow it."""
    rec = {
        "basis": "acoustic_only",
        "meaning": BASIS_KINDS["acoustic_only"],
        "distinct_labels": label_count,
        "labels_are_people": False,
        "binding_source": None,
        "person_level": ("still not knowable — a label is a voice, and the count of voices "
                         "is not a roster of people."),
    }
    if overlap_note:
        rec["limits"] = (
            "when two people speak at once the detector may register only one; and "
            "reconciling diarization turns with recognizer timestamps is a known open "
            "problem exactly where the meeting is most conversational."
        )
    return rec
