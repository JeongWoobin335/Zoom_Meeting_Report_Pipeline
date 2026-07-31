"""ZOOM_TRANSCRIPT_ARTIFACT — the envelope the segments live in.

One identifier with a fixed role, the origin, the constraints under which the contents were
produced, and the segments slot. This module owns the envelope and NOT the grain: it opens
`segments: []` and lets TRANSCRIPT_SEGMENT_MODEL fill it. A citation is two hops —
`artifact_id`, then `segment_id` — which is why a segment handle means nothing without this.

Output is JSON, deliberately. TXT, SRT and WebVTT are caption formats: they carry text and
time ranges and have NO FIELD for how sure the recognizer was, none for the engine that
produced it, and none for channel origin. That is a property of those formats, not of the
recognizer — a more accurate transcript would arrive in VTT with exactly the same fields
missing. A caption rendering is available as a SECONDARY view, and it is lossy by
construction rather than by accident.
"""
from __future__ import annotations

import hashlib
import json
import os
import time

SCHEMA = "transcribe_captured_audio/v1"


def artifact_id(audio_path: str, profile: dict) -> str:
    """Derived from the audio it is of AND the profile that produced it — the same audio
    transcribed by a different recognizer is a different artifact, not a revision of one."""
    h = hashlib.sha256()
    h.update(os.path.basename(audio_path).encode())
    h.update(json.dumps(profile, sort_keys=True, ensure_ascii=False).encode())
    return "ta_" + h.hexdigest()[:16]


def open_envelope(*, audio_path: str, profile: dict, posture: dict, gate: dict,
                  timing: dict, speaker_basis: dict, source_run: str | None) -> dict:
    """The envelope, with `segments` deliberately EMPTY. Filling it is not this module's."""
    return {
        "schema": SCHEMA,
        "artifact_id": artifact_id(audio_path, profile),
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "origin": {
            "audio_file": os.path.basename(audio_path),
            "audio_bytes": os.path.getsize(audio_path) if os.path.isfile(audio_path) else None,
            "handed_over_by": "bot_join_and_capture (통합 스킬 2b)",
            "source_run": source_run,
            "channel_origin": None,
            "channel_origin_note": (
                "absent by construction — a single mixed output-device loopback stream with "
                "no separate microphone channel. Mixing happened at capture time and no "
                "processing here recovers it."
            ),
        },
        "produced_under": {
            "processing_posture": posture,
            "engine_profile": profile,
            "gate": gate,
            "timing": timing,
            "speaker_attribution": speaker_basis,
        },
        "segments": [],
        "claim": None,
    }


def seal(envelope: dict, *, segments: list[dict], summary: dict, claim: dict) -> dict:
    envelope["segments"] = segments
    envelope["segment_summary"] = summary
    envelope["claim"] = claim
    return envelope


def write(envelope: dict, out_dir: str) -> str:
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f"{envelope['artifact_id']}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(envelope, f, ensure_ascii=False, indent=2)
    with open(path, encoding="utf-8") as f:   # an unread write is not a durable artifact
        json.load(f)
    return path


def write_caption_view(envelope: dict, out_dir: str) -> str:
    """A SECONDARY, LOSSY view for humans. Everything in `produced_under` and every
    confidence signal is dropped — the format has nowhere to put them. The header says so,
    inside the file, so a reader who only ever sees this one knows what it is missing."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f"{envelope['artifact_id']}.md")
    lines = [
        f"# transcript — {envelope['origin']['audio_file']}",
        "",
        f"- artifact: `{envelope['artifact_id']}`  (the JSON beside this file is the artifact;",
        "  this rendering is a lossy view of it)",
        "- **dropped by this format**: engine profile, VAD gate record, confidence signals,",
        "  processing posture, and the claim. A caption format has no field for any of them.",
        "- **speaker**: " + str(envelope["produced_under"]["speaker_attribution"].get("basis")),
        "",
        "## utterances",
        "",
    ]
    for s in envelope["segments"]:
        t0 = s["start_ms"] // 1000
        lines.append(f"- `[{t0//60:02d}:{t0%60:02d}]` {s['text']}")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return path
