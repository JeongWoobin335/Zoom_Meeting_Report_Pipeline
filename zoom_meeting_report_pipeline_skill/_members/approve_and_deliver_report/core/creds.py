"""Credential access — resolved AT CALL TIME, never held.

Both delivery credential groups are governed by `credential_access_foundation` (통합 스킬 1)
and neither is owned here. The hub declares them and says why:

    "telegram": ["TELEGRAM_BOT_TOKEN"],   # delivery (통합 스킬 8)
    "discord":  ["DISCORD_BOT_TOKEN"],    # delivery (통합 스킬 8)
    "smtp":     [...]                     # TWO CONSUMERS: 2a's invitation, and this delivery

`smtp` is in the hub rather than in either consumer precisely because it has two — this send
and 2a's invitation. Either consumer declaring it locally would become a second source of
truth for the other.

TWO RULES THIS MODULE ENFORCES

1. **Never hold.** `draw()` returns a value to the caller for the duration of one send and
   the caller must not stash it. There is no module-level cache here and that is deliberate —
   a cache is a place a credential lives, and the members forbid holding.
2. **Absence is a NAMED GAP, not a block.** A missing Telegram token does not stop the run.
   It removes a destination and produces a gap category the audit trail can carry. The
   difference matters: `queued`/`sent`/`failed` are per-destination DELIVERY states and have
   no value for a destination never attempted for want of a credential.
"""
from __future__ import annotations

import os

# Group -> the names the hub governs. Mirrors credential_access_foundation's READINESS and
# is not a second source of truth: if the hub is importable its list wins (see below).
GROUPS: dict[str, list[str]] = {
    "smtp": ["SMTP_HOST", "SMTP_USER", "SMTP_PASSWORD", "SMTP_FROM"],
    "telegram": ["TELEGRAM_BOT_TOKEN"],
    "discord": ["DISCORD_BOT_TOKEN"],
}

# The one channel the operator treats as primary, and the only one verified end-to-end.
PRIMARY = "smtp"

# SMTP_PORT is NOT a governed name: not a secret, a dated setting with a default.
DEFAULT_SMTP_PORT = 587


_HUB = None
_HUB_TRIED = False


def _hub():
    """The custody hub module (통합 스킬 1), when installed beside us.

    Loaded once per process. This caches the MODULE, never a credential value — the hub's
    own `draw()` is called afresh at each use, so nothing here holds a secret.
    """
    global _HUB, _HUB_TRIED
    if _HUB_TRIED:
        return _HUB
    _HUB_TRIED = True
    import importlib.util  # noqa: PLC0415
    import sys  # noqa: PLC0415
    here = os.path.dirname(os.path.abspath(__file__))
    hub = os.path.normpath(os.path.join(here, "..", "..",
                                        "credential_access_foundation", "core", "secrets.py"))
    if not os.path.isfile(hub):
        return None
    try:
        spec = importlib.util.spec_from_file_location("_hub_secrets", hub)
        mod = importlib.util.module_from_spec(spec)
        sys.modules["_hub_secrets"] = mod
        spec.loader.exec_module(mod)
        _HUB = mod
    except Exception:
        _HUB = None
    return _HUB


def _hub_groups() -> dict | None:
    h = _hub()
    return dict(getattr(h, "READINESS", {}) or {}) if h else None


def governed(group: str) -> list[str]:
    hub = _hub_groups()
    if hub and group in hub:
        return list(hub[group])
    return list(GROUPS.get(group, []))


def from_hub() -> bool:
    """True when the names came from 통합 스킬 1's own declaration rather than the fallback."""
    return _hub_groups() is not None


def present(name: str) -> bool:
    """Presence only. The VALUE is never returned by this function and never logged.

    **Delegates to the hub's own resolver when the hub is installed.** That matters on
    Windows: `setx` writes to the User registry and does NOT populate an already-running
    process's environment, so a bare `os.environ` check reports a credential missing that the
    hub can plainly see. Reading it ourselves would make this module a second, weaker source
    of truth about what is injected.
    """
    h = _hub()
    if h is not None and hasattr(h, "present"):
        try:
            return bool(h.present(name))
        except Exception:
            pass
    return bool(os.environ.get(name))


def missing(group: str) -> list[str]:
    return [n for n in governed(group) if not present(n)]


def available(group: str) -> bool:
    return not missing(group)


def draw(name: str) -> str:
    """Draw one credential AT CALL TIME. The caller uses it for one send and drops it.

    Deliberately not cached. A cache would be a place the value lives, and both delivery
    members state they hold no credential.

    Delegates to the hub's `draw()` when the hub is installed, for the same reason `present`
    does — the hub resolves process env AND the Windows User registry, and it is the declared
    custody boundary. Falling back to `os.environ` only when no hub is beside us.
    """
    h = _hub()
    if h is not None and hasattr(h, "draw"):
        try:
            return h.draw(name)
        except KeyError:
            raise
        except Exception:
            pass
    v = os.environ.get(name)
    if not v:
        raise KeyError(f"{name} is not injected — draw it only where it is used")
    return v


def posture() -> dict:
    """What can be attempted, and what cannot — with the reason, not a bare boolean.

    The un-attemptable channels are reported so the trail can name a gap rather than record
    a delivery state that never applied.
    """
    out: dict = {"source": "통합 스킬 1's hub" if from_hub() else "local fallback list",
                 "channels": {}}
    for group in GROUPS:
        lack = missing(group)
        out["channels"][group] = {
            "attemptable": not lack,
            "missing": lack,
            "primary": group == PRIMARY,
            "note": None if not lack else (
                "NOT ATTEMPTED for want of a credential — this is a continuity gap, not a "
                "delivery outcome. It has no `queued`/`sent`/`failed` value because nothing "
                "was ever queued."
            ),
        }
    out["blocking"] = (not out["channels"][PRIMARY]["attemptable"])
    out["blocking_reason"] = (
        f"the primary channel `{PRIMARY}` has no credential; there is no destination this "
        f"run can reach" if out["blocking"] else None
    )
    return out
