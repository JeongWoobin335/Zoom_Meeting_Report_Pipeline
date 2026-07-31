"""The idempotent send key — COMPUTED, PERSISTED, and checked before every send.

`MEETING_OUTPUT_DELIVERY_DISPATCH` requires each approved artifact reach each destination
**EXACTLY ONCE**. That is a claim about the world, and the world outlives this process.

**ONE OWNING CONTEXT IS NOT ONE PERSISTENT STORE.** The composite runs in a single owning
context, and it would be easy to read that as permission to keep the key in memory. It is
not. A key that lives only in an inference context is not idempotent on a retry from a new
one: the second run computes the same key, finds nothing recorded, and sends again — to a
real person, irreversibly. So the record is written to disk BEFORE the send and read from
disk before the decision.

The order is deliberate and is the same order 2a used for its invitation:

    reserve (write intent)  ->  send  ->  settle (write outcome)

A crash between reserve and settle leaves a reservation with no outcome. That is the honest
state and it is what `status()` reports — **not** "unsent", because the send may well have
happened. A reservation without an outcome is a destination whose delivery is UNKNOWN, and
the only safe reading is that it must not be retried blindly.
"""
from __future__ import annotations

import hashlib
import json
import os
import time

RESERVED = "reserved"
SETTLED = "settled"

# What a settled row may say. Note what is NOT here: `delivered`. The subject of any claim
# this store holds is an ADDRESS, and acceptance is the receiving side's OPEN obligation.
OUTCOMES = {
    "accepted": ("a transport answered positively for this destination: it took on the "
                 "obligation to deliver OR to report failure. Both branches are in the "
                 "future; the second is OPEN as of the recorded time."),
    "refused": "a transport answered and declined this destination. Nothing was taken on.",
    "failed": "the hand-off itself did not complete. Nothing was taken on.",
    "unknown": ("a send was reserved and no outcome was ever settled — the process did not "
                "reach the settle write. The send MAY have happened. Do not retry blindly."),
}


def _root() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    return os.environ.get("DELIVERY_RUN_DIR") or os.path.normpath(
        os.path.join(here, "..", "_deliveries"))


# Places a store for this run may be standing that `_root()` will NOT look in. This is not a
# list of alternative defaults — it is a list of places to LOOK BEFORE CLAIMING NOTHING WAS SENT.
_ELSEWHERE = ("_delivery", "_deliveries")


def store_path(run_id: str) -> str:
    return os.path.join(_root(), f"{run_id}_sends.json")


def stores_elsewhere(run_id: str) -> list[str]:
    """Send stores for this run that exist SOMEWHERE THIS PROCESS IS NOT GOING TO READ.

    WHY THIS EXISTS, AND WHY IT IS NOT A FALLBACK. The exactly-once guarantee is only as good as
    this process's ability to find what a previous one wrote. If it cannot, it does not fail — it
    reads an absent store as *nothing has been sent*, and sends again. A duplicate report to a
    real person, from a system whose whole claim is exactly once.

    That has already nearly happened here. A run's approval record, send store and closed trail
    were written into `_delivery` (singular) while every module in this package resolves
    `_deliveries` (plural); a redeploy then moved them out of the package entirely. Nothing warned,
    because nothing looked.

    **THIS FINDS AND REPORTS. IT NEVER READS, MERGES, OR SENDS FROM WHAT IT FINDS.** Silently
    adopting another directory's store would be this process deciding, on its own, which record of
    an irreversible act to believe. The operator points `DELIVERY_RUN_DIR` at the right one, or
    says the store is genuinely absent. Both are answers; guessing is not.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.normpath(os.path.join(here, ".."))
    mine = os.path.normpath(store_path(run_id))
    found: list[str] = []
    for name in _ELSEWHERE:
        candidate = os.path.normpath(os.path.join(package, name, f"{run_id}_sends.json"))
        if candidate != mine and os.path.isfile(candidate) and candidate not in found:
            found.append(candidate)
    return found


def key(*, run_id: str, artifact_id: str, channel: str, target: str) -> str:
    """Stable across processes. Derived only from things that do not vary between runs —
    no timestamp, no pid, no object id."""
    h = hashlib.sha256()
    for part in (run_id, artifact_id, channel, target):
        h.update(str(part).encode("utf-8"))
        h.update(b"\x1f")
    return "sk_" + h.hexdigest()[:20]


def _load(run_id: str) -> dict:
    path = store_path(run_id)
    if not os.path.isfile(path):
        return {"run_id": run_id, "sends": {}}
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        # An unreadable store is not an empty store. Refusing here is safer than sending.
        raise RuntimeError(
            f"send store at {path} exists but could not be read — refusing to proceed, "
            f"because treating it as empty would resend to every destination")


def _write(store: dict) -> dict:
    os.makedirs(_root(), exist_ok=True)
    path = store_path(store["run_id"])
    with open(path, "w", encoding="utf-8") as f:
        json.dump(store, f, ensure_ascii=False, indent=2)
    with open(path, encoding="utf-8") as f:      # an unread write is not persisted
        return json.load(f)


def already(run_id: str, k: str) -> dict | None:
    """Checked BEFORE every send. Returns the stored row, or None if this destination has
    never been reserved."""
    return _load(run_id)["sends"].get(k)


def reserve(*, run_id: str, k: str, channel: str, target: str, artifact_id: str) -> dict:
    """Write the intent BEFORE the send. Returns the row; raises if it already exists —
    exactly-once means a second reservation is a bug, not a retry."""
    store = _load(run_id)
    if k in store["sends"]:
        raise RuntimeError(f"send key {k} already exists ({store['sends'][k]['state']}) — "
                           f"exactly-once forbids a second reservation")
    store["sends"][k] = {
        "key": k, "channel": channel, "target": target, "artifact_id": artifact_id,
        "state": RESERVED, "reserved_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "outcome": None, "provider_message_id": None,
        "note": ("reserved before the send. If this row is still RESERVED later, the send "
                 "may have happened and its outcome was never written."),
    }
    _write(store)
    return store["sends"][k]


def settle(*, run_id: str, k: str, outcome: str, provider_message_id: str | None = None,
           detail: str | None = None) -> dict:
    """Write the outcome AFTER the send. `delivered` is not an accepted value."""
    if outcome not in OUTCOMES:
        raise ValueError(
            f"{outcome!r} is not a recordable outcome. Recordable: {list(OUTCOMES)}. "
            f"`delivered` is deliberately absent — the strongest honest value is `accepted`, "
            f"whose subject is an ADDRESS and whose second branch is OPEN."
        )
    store = _load(run_id)
    row = store["sends"].get(k)
    if row is None:
        raise RuntimeError(f"cannot settle {k} — it was never reserved")
    row["state"] = SETTLED
    row["outcome"] = outcome
    row["outcome_means"] = OUTCOMES[outcome]
    row["settled_at"] = time.strftime("%Y-%m-%dT%H:%M:%S")
    row["provider_message_id"] = provider_message_id
    row["provider_id_note"] = (
        "the provider's identifier for what it ACCEPTED. It is not evidence of arrival — "
        "an HTTP 200 or an SMTP 250 is the transport answering, not the person reading."
    )
    row["detail"] = detail
    _write(store)
    return row


def status(run_id: str) -> dict:
    store = _load(run_id)
    rows = list(store["sends"].values())
    unresolved = [r for r in rows if r["state"] == RESERVED]
    for r in unresolved:
        r["outcome"] = "unknown"
        r["outcome_means"] = OUTCOMES["unknown"]
    return {
        "run_id": run_id,
        "store_path": store_path(run_id),
        "total": len(rows),
        "settled": len([r for r in rows if r["state"] == SETTLED]),
        "reserved_without_outcome": len(unresolved),
        "rows": rows,
        "persistence_note": ("this store is on disk, not in a process. One owning context is "
                             "NOT one persistent store — a key held only in memory is not "
                             "idempotent on a retry from a new context."),
    }
