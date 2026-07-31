"""Credential custody hub — execution layer for INTEGRATION_SECRET_MANAGEMENT.

The single runtime secure-handling boundary for every integration credential the
pipeline uses. Reads secrets from the environment / secret manager AT CALL TIME,
supplies them scope-minimally (draw-and-release), and NEVER embeds, logs, or
persists a value. This is where the pipeline's "enter OAuth/key values" step lands;
every authenticated call and every Meeting-SDK signature draws from here.

Standard library only.
"""
from __future__ import annotations

import os

try:
    import winreg  # Windows only; lets us read setx'd User-scope vars
except ImportError:  # non-Windows platforms
    winreg = None


def _reg_value(name: str) -> str | None:
    """Read a User-scope env var from HKCU\\Environment (Windows).

    Heals the common case where a credential was set via `setx` AFTER the current
    process started, so it never entered os.environ (the process holds a stale env
    snapshot). Returns None off-Windows or if the var is absent. The value is never
    logged; this only lets presence checks and draws see it. No process restart needed.
    """
    if winreg is None:
        return None
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as key:
            value, _ = winreg.QueryValueEx(key, name)
            return value or None
    except OSError:
        return None


def _resolve(name: str) -> str | None:
    """Credential value: process env first, then the Windows User registry (setx)."""
    return os.environ.get(name) or _reg_value(name)


# REQUIRED = the foundation's core access relationship. The composite is "established"
# once these are present and the Zoom access verifies.
REQUIRED: dict[str, list[str]] = {
    "zoom_oauth": ["ZOOM_ACCOUNT_ID", "ZOOM_CLIENT_ID", "ZOOM_CLIENT_SECRET"],
}
# READINESS = downstream-capability credentials the custody hub also governs. Their
# absence does NOT block the foundation; preflight reports them so a later stage
# (bot join, delivery) knows what still needs injecting.
READINESS: dict[str, list[str]] = {
    "zoom_meeting_sdk": ["ZOOM_MEETING_SDK_KEY", "ZOOM_MEETING_SDK_SECRET"],  # bot join (통합 스킬 2b)
    "telegram": ["TELEGRAM_BOT_TOKEN"],  # delivery (통합 스킬 8)
    "discord": ["DISCORD_BOT_TOKEN"],    # delivery (통합 스킬 8)
    # smtp — the mail transport. It is here, in the HUB, because it has TWO CONSUMERS:
    #   1. the invitation send (통합 스킬 2a) — this system composes and sends the invitation
    #      itself, the one reach mechanism that works on any Zoom plan;
    #   2. the email delivery adapter (통합 스킬 8) — the report going back out.
    # Two consumers is exactly why NEITHER of them owns it. A group owned by one consumer
    # and read by another is a second source of truth waiting to drift; the custody boundary
    # is the hub's, and both consumers draw the VALUES through secrets.draw() below.
    # The earlier note here said no mail group was needed because Zoom's own registrant
    # mechanism reaches attendees. That holds only on plans where registration can be
    # enabled at creation; the smtp path was verified working on 2026-07-26 and does not
    # depend on the Zoom plan at all.
    "smtp": ["SMTP_HOST", "SMTP_USER", "SMTP_PASSWORD", "SMTP_FROM"],
}
# SMTP_PORT is deliberately NOT a governed name: it is not a secret, it is a dated
# configuration VALUE (587 for STARTTLS submission), and putting it in the inventory would
# make a preflight report a missing port as a missing credential. Consumers default it.


class SecretMissing(RuntimeError):
    """A required credential was not injected at runtime."""


def present(name: str) -> bool:
    """True if the credential is set (process env OR Windows User registry). Never
    reads/returns the value."""
    return bool(_resolve(name))


def draw(name: str) -> str:
    """Draw one credential value at call time (process env, else Windows User registry).
    Caller uses it immediately and does NOT persist it; it is never logged here.
    Raises SecretMissing if absent."""
    value = _resolve(name)
    if not value:
        raise SecretMissing(
            f"Credential '{name}' is not present. Inject it at runtime "
            f"(environment / secret manager); never embed it in code or artifacts."
        )
    return value


def preflight() -> dict:
    """Report PRESENCE of every credential group (values never read or printed).

    Returns {"required": {...}, "readiness": {...}, "ok": bool, "missing": [...]}
    where ok = all REQUIRED credentials are present. READINESS groups are reported
    but do not affect ok — their absence just flags what a later stage still needs.
    """
    req = {g: {n: present(n) for n in names} for g, names in REQUIRED.items()}
    ready = {g: {n: present(n) for n in names} for g, names in READINESS.items()}
    missing = [n for names in REQUIRED.values() for n in names if not present(n)]
    return {"required": req, "readiness": ready, "ok": not missing, "missing": missing}
