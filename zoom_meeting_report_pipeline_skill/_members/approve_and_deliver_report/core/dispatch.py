"""MEETING_OUTPUT_DELIVERY_DISPATCH's runtime — destinations, exactly once, per-destination state.

This module decides WHERE and holds the state. It **shapes and authenticates no channel** —
that is the adapter's, invoked once per target channel from inside this module's span. The
two are the outgoing and returning halves of one invocation: `dispatch()` delegates, and the
lines after the delegation consume the send result. Nothing here waits for a barrier at
entry; a wait-for-all here would deadlock on a payload this module has to run to produce.

The gate is **never bypassed**: `dispatch()` performs its own approval check rather than
inheriting one, by reading the record from disk.

Two states this module is careful to keep apart:

- a destination that was ATTEMPTED and got an answer -> a delivery outcome
- a destination NEVER ATTEMPTED for want of a credential -> **not** a delivery outcome. It has
  no `queued`/`sent`/`failed` value because nothing was ever queued. It is a continuity gap,
  and it is handed to the trail as one.
"""
from __future__ import annotations

from . import approval, channels, creds, sendkey


def select_destinations(recipient_set: dict, *, extra: list[dict] | None = None) -> dict:
    """Destination selection. Email addresses come from 2a's recipient set; Telegram and
    Discord targets are supplied by the caller and are optional by construction."""
    dests, gaps = [], []

    smtp_ok = creds.available("smtp")
    for row in recipient_set.get("recipients", []):
        d = {"channel": "smtp", "target": row["address"],
             "invitation_outcome": row.get("invitation_outcome")}
        if smtp_ok:
            dests.append(d)
        else:
            gaps.append({**d, "gap": "missing",
                         "why": "the primary channel has no credential injected"})

    for e in (extra or []):
        ch = e.get("channel")
        if ch not in ("telegram", "discord"):
            gaps.append({**e, "gap": "ambiguous", "why": f"unknown channel {ch!r}"})
            continue
        if creds.available(ch):
            dests.append({"channel": ch, "target": e.get("target")})
        else:
            gaps.append({
                "channel": ch, "target": e.get("target"), "gap": "missing",
                "why": (f"{ch} was named as a destination but its token is not injected — "
                        f"NOT ATTEMPTED. This is a continuity gap, not a delivery outcome: "
                        f"nothing was ever queued for it."),
            })

    return {"destinations": dests, "not_attempted": gaps,
            "counts": {"selected": len(dests), "unattemptable": len(gaps)}}


def dispatch(*, run_id: str, artifact: dict, recipient_set: dict,
             subject: str, body: str, attachment_path: str | None = None,
             extra_destinations: list[dict] | None = None,
             dry_run: bool = False) -> dict:
    """Deliver the approved artifact to each destination exactly once.

    Order per destination: check the persisted key -> reserve -> shape -> send -> settle.
    """
    gate = approval.preflight_or_stop(run_id)      # raises GateClosed; never advisory

    sel = select_destinations(recipient_set, extra=extra_destinations)
    artifact_id = artifact.get("artifact_id", "unknown")
    results, skipped = [], []

    for d in sel["destinations"]:
        k = sendkey.key(run_id=run_id, artifact_id=artifact_id,
                        channel=d["channel"], target=d["target"])
        prior = sendkey.already(run_id, k)
        if prior is not None:
            skipped.append({**d, "key": k, "state": prior["state"],
                            "outcome": prior.get("outcome"),
                            "why": ("already reserved or settled for this destination — "
                                    "exactly-once means this is not re-sent" if prior["state"]
                                    == "settled" else
                                    "RESERVED with no settled outcome: the send MAY have "
                                    "happened. Not retried blindly.")})
            continue

        plan = channels.shape(d["channel"], subject=subject, body=body,
                              attachment_path=attachment_path)
        if dry_run:
            results.append({**d, "key": k, "dry_run": True, "plan_strategy": plan["strategy"],
                            "parts": len(plan["parts"]), "truncated": plan["truncated"]})
            continue

        sendkey.reserve(run_id=run_id, k=k, channel=d["channel"], target=d["target"],
                        artifact_id=artifact_id)
        try:
            if d["channel"] == "smtp":
                out = channels.send_smtp(to_address=d["target"], subject=subject, plan=plan)
            elif d["channel"] == "telegram":
                out = channels.send_telegram(chat_id=d["target"], plan=plan)
            else:
                out = channels.send_discord(webhook_url=d["target"], plan=plan)
        except Exception as e:
            out = {"outcome": "failed", "provider_message_id": None,
                   "detail": f"{type(e).__name__}: {str(e)[:200]}"}

        row = sendkey.settle(run_id=run_id, k=k, outcome=out["outcome"],
                             provider_message_id=out.get("provider_message_id"),
                             detail=out.get("detail"))
        results.append({**d, "key": k, "outcome": row["outcome"],
                        "outcome_means": row["outcome_means"],
                        "provider_message_id": row["provider_message_id"],
                        "plan_strategy": plan["strategy"], "parts": len(plan["parts"]),
                        "truncated": plan["truncated"]})

    return {
        "run_id": run_id,
        "artifact_id": artifact_id,
        "gate": gate["why"],
        "attempted": results,
        "skipped_exactly_once": skipped,
        "not_attempted": sel["not_attempted"],
        "counts": {"attempted": len(results), "skipped": len(skipped),
                   "not_attempted": len(sel["not_attempted"])},
        "ceiling": ("the strongest value recorded per destination is `accepted` — a transport "
                    "answered and took on an OPEN two-branch obligation. `delivered` is not "
                    "representable here, the subject of every claim is an ADDRESS rather than "
                    "a person, and an HTTP 200 or SMTP 250 is the transport answering."),
        "not_attempted_note": ("destinations under `not_attempted` have NO delivery state — "
                               "nothing was queued for them. They are continuity gaps and are "
                               "handed to the audit trail as such."),
    }
