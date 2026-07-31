"""Orchestrate transcribe_captured_audio (통합 스킬 3) with a RUNTIME PREFLIGHT-STOP.

    python -m core.run --preflight
    python -m core.run --audio "...\\meeting_audio.wav"
    python -m core.run --audio "..." --checkpoint large-v3-turbo --no-vad
    python -m core.run --list-checkpoints

`--preflight` is the surface a fresh recipient starts at: it names every input this stage
needs, present or absent, what each is for and how to supply the ones that are missing. It
measures and reports — nothing is transcribed and no model is loaded. See core/preflight.py.

Order (the composite's own, with its two barriers honoured):

  settle posture -> record the gate -> name the engine profile (whole) -> designate the
  emission -> [J1] cut segments only once the envelope AND the designation are both in hand
  -> record the speaker basis -> [J2] state the claim only once all five bounds are in hand
  -> seal and write.

The barriers are not decorative. J2 gathers five bounds by name; four of them lie on one
lane so waiting for the last IMPLIES the other three ran — and ran is not read. `claim.py`
raises if a bound is missing rather than reconstructing it.

Nothing here judges. That is 통합 스킬 4, which reads the artifact this writes.
"""
from __future__ import annotations

import argparse
import json
import os
import sys

from . import (artifact, claim, engine, gate, posture, preflight, segments, speaker,
               timing)


def _preflight(checkpoint: str) -> list[str]:
    problems: list[str] = []
    try:
        import faster_whisper  # noqa: F401,PLC0415
    except Exception:
        problems.append("faster-whisper is not importable — `pip install faster-whisper`")
    if checkpoint not in engine.CHECKPOINTS:
        problems.append(
            f"unknown checkpoint {checkpoint!r}. Known: {', '.join(engine.CHECKPOINTS)}"
        )
    return problems


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="core.run")
    ap.add_argument("--audio", help="the .wav handed over by bot_join_and_capture (통합 2b)")
    ap.add_argument("--checkpoint", default=engine.DEFAULT_CHECKPOINT,
                    help=f"default {engine.DEFAULT_CHECKPOINT} (already cached locally)")
    ap.add_argument("--list-checkpoints", action="store_true",
                    help="print the checkpoints this runtime accepts, then exit")
    ap.add_argument("--preflight", action="store_true",
                    help="name every input this stage needs — present or absent — what each is "
                         "for, and how to supply the missing ones. Transcribes nothing")
    ap.add_argument("--language", default=None, help="ISO code, e.g. ko. Omit to auto-detect")
    ap.add_argument("--device", default="auto")
    ap.add_argument("--no-vad", action="store_true",
                    help="disable the pre-recognition gate. NOT the safe setting — it admits "
                         "silence to a model that answers silence with fluent invented text")
    ap.add_argument("--condition-on-previous-text", action="store_true",
                    help="condition each window on the previous window's transcript. Off by "
                         "default: it is the axis along which one confident-but-wrong "
                         "segment poisons every window after it")
    ap.add_argument("--source-run", default=None, help="the 2b run id this audio came from")
    ap.add_argument("--out-dir", default=None, help="default: <skill>/_transcripts")
    args = ap.parse_args(argv)

    if args.preflight:
        # `--checkpoint` carries a default, so its VALUE cannot say whether the operator chose
        # it. Only an actual mention on the command line counts — the preflight must not report
        # a default as an answer to a question this composite ASKS.
        raw = list(argv) if argv is not None else sys.argv[1:]
        named_ck = any(a == "--checkpoint" or a.startswith("--checkpoint=") for a in raw)
        chk = preflight.checklist(
            audio=args.audio, source_run=args.source_run, out_dir=args.out_dir,
            checkpoint=args.checkpoint if named_ck else None, language=args.language)
        print("\n".join(preflight.report(chk)))
        return 0 if chk["can_run"] else 2

    if args.list_checkpoints:
        for name, note in engine.CHECKPOINTS.items():
            print(f"  {name:<16} {note}")
        print("\nOne install; the checkpoint is a runtime argument. Switching downloads the\n"
              "weights once and caches them — it is never a reinstall.")
        return 0

    if not args.audio:
        print("STOP — give --audio <path to the .wav handed over by 통합 스킬 2b>")
        print("       `python -m core.run --preflight` names every input this stage needs,")
        print("       present or absent, and where each missing one comes from.")
        return 2
    if not os.path.isfile(args.audio):
        print(f"STOP — no such audio file: {args.audio}")
        return 2

    problems = _preflight(args.checkpoint)
    if problems:
        print("STOP — preflight:")
        for p in problems:
            print(f"  - {p}")
        print("\nNothing was transcribed and nothing was written.")
        return 2

    # ---- posture: settled BEFORE recognition, because it is what recognition runs inside
    post = posture.settle()
    print(f"posture: {post['posture']} — {post['what']}")

    # ---- the gate, with the loss it accepts named in the same record
    vad_on = not args.no_vad
    gate_rec = gate.gate_record(enabled=vad_on)
    print(f"gate: {'on' if vad_on else 'OFF'} — accepted loss: {gate_rec['loss_accepted'][:78]}…")

    # ---- the engine profile, WHOLE (engine.profile raises on a partial tuple)
    device, compute_type = engine.resolve_device(args.device)
    settings = {
        "vad_filter": vad_on,
        "condition_on_previous_text": args.condition_on_previous_text,
        "language": args.language,
        "beam_size": 5,
    }
    prof = engine.profile(args.checkpoint, device=device, compute_type=compute_type,
                          settings=settings)
    print(f"engine: {prof['checkpoint']} / {prof['runtime']} / {device} / {compute_type}")

    # ---- which emission is the record
    mode = timing.mode_record()
    print(f"timing: {mode['mode']} — {mode['emissions']}")

    # ---- recognize
    print("\ntranscribing… (first use of a non-default checkpoint downloads it once)")
    model = engine.load(prof["checkpoint"], device, compute_type)
    raw, info = model.transcribe(
        args.audio,
        language=args.language,
        vad_filter=vad_on,
        beam_size=settings["beam_size"],
        condition_on_previous_text=args.condition_on_previous_text,
    )
    raw = list(raw)

    admitted = gate.admitted_record(
        segment_count=len(raw),
        admitted_seconds=sum((s.end - s.start) for s in raw),
        source_seconds=getattr(info, "duration", None),
    )
    gate_rec["outcome"] = admitted
    print(f"  admitted {admitted['segments_admitted']} segment(s), "
          f"{admitted['seconds_admitted']}s of {admitted['seconds_in_source']}s")
    if getattr(info, "language", None):
        print(f"  language: {info.language} (prob {getattr(info, 'language_probability', None)})")

    # ---- speaker basis: ABSENT, recorded as absent rather than defaulted
    basis = speaker.absent_record(
        reason="diarization deferred by the operator; not run in this build",
        channel_origin_available=False,
    )
    print(f"speaker: {basis['basis']} — no attribution attempted, none implied")

    # ---- J1: the envelope AND the designated emission, both in hand, then cut
    env = artifact.open_envelope(audio_path=args.audio, profile=prof, posture=post,
                                 gate=gate_rec, timing=mode, speaker_basis=basis,
                                 source_run=args.source_run)
    segs = segments.build(raw, speaker_basis=basis)
    summary = segments.summarize(segs)

    # ---- J2: all five bounds by name, or claim.py refuses
    the_claim = claim.claim_for_artifact(
        bounds={
            "engine_profile": prof,
            "accuracy_limit": segments.CONFIDENCE_LIMIT,
            "speaker_basis": basis,
            "timing_mode": mode,
            "segment_unit": {"model": "utterance", "handle": "artifact_id + segment_id",
                             "count": summary["segment_count"]},
        },
        channel=None,     # single mixed loopback — the absence is written, not filled
    )

    artifact.seal(env, segments=segs, summary=summary, claim=the_claim)
    out_dir = args.out_dir or os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_transcripts")
    json_path = artifact.write(env, out_dir)
    md_path = artifact.write_caption_view(env, out_dir)

    print(f"\nartifact: {json_path}")
    print(f"lossy view: {md_path}")
    print("\nclaim:")
    print(json.dumps(the_claim, ensure_ascii=False, indent=2))
    print("\nhand-forward to 통합 스킬 4 (purpose judgment): read the JSON, not the .md —")
    print("the .md has no field for the profile, the gate, or the confidence signals.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
