"""Credential access for meeting_open_and_invite (통합 스킬 2a).

REUSE: when the sibling skill credential_access_foundation (통합 스킬 1) is present, this
module REUSES its Zoom S2S OAuth primitive as the single source of truth. When it is
absent, it falls back to a self-contained copy so this skill still runs standalone.
Either way, credential custody discipline holds: every secret is read from the
environment AT CALL TIME, never embedded/logged/persisted.

Credential groups this composite CONSUMES — GOVERNED BY 통합 스킬 1, NONE OWNED HERE:
  - zoom_oauth (scheduling + invitation): ZOOM_ACCOUNT_ID, ZOOM_CLIENT_ID, ZOOM_CLIENT_SECRET
    (the OAuth app needs `meeting:write`; the registrant reach mechanism additionally needs
    `meeting:write:registrant` and `meeting:read:list_registrants`)
  - smtp (the invitation send this system composes itself): SMTP_HOST, SMTP_USER,
    SMTP_PASSWORD, SMTP_FROM. MECHANISM-DEPENDENT, not blocking: it is required only when
    the `smtp` reach mechanism is the one chosen.

The smtp group is declared in the HUB's own READINESS inventory
(`credential_access_foundation/core/secrets.py`) and its VALUES are drawn through the hub's
`secrets.draw()` — exactly the routing `get_zoom_token()` already uses. It is the hub's and
not this module's because it has TWO consumers: this invitation send and the email delivery
adapter at 통합 스킬 8. Whichever of the two declared it locally would become a second source
of truth for the other. `SMTP_PORT` is not a secret and is not a governed name; it defaults
to 587 (STARTTLS submission) and is read as ordinary configuration.

The Meeting SDK key/secret is deliberately NOT here — joining the meeting is the sibling
composite bot_join_and_capture's (통합 스킬 2b) act, not this one's. Different half of the
run, different credential.

Standard library only.
"""
from __future__ import annotations

import base64
import importlib.util
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

try:
    import winreg  # Windows only; read setx'd User-scope vars
except ImportError:
    winreg = None


def _reg_value(name: str) -> str | None:
    """Read a User-scope env var from HKCU\\Environment (Windows) — heals setx-after-launch
    (stale process env). None off-Windows or if absent; value never logged."""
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


# BLOCKING — nothing in this composite runs without it.
REQUIRED: dict[str, list[str]] = {
    "zoom_oauth": ["ZOOM_ACCOUNT_ID", "ZOOM_CLIENT_ID", "ZOOM_CLIENT_SECRET"],
}
# MECHANISM-DEPENDENT — blocking only for the reach mechanism that uses it. Declared in the
# hub's READINESS inventory; the names are repeated here as a lookup key, never as custody.
OPTIONAL: dict[str, list[str]] = {
    "smtp": ["SMTP_HOST", "SMTP_USER", "SMTP_PASSWORD", "SMTP_FROM"],
}
GROUPS: dict[str, list[str]] = {**REQUIRED, **OPTIONAL}


class CredMissing(RuntimeError):
    """A required credential was not injected at runtime."""


def present(name: str) -> bool:
    """Presence, asked of the HUB when the hub is present — same rule as the values."""
    if REUSED_FROM_FOUNDATION:
        return _caf.secrets.present(name)
    return bool(_resolve(name))


def preflight(groups: list[str] | None = None) -> dict:
    """Presence report over the credential groups this composite consumes.

    `ok` is computed over the BLOCKING groups only: a missing smtp credential is not a
    failed preflight, it is one reach mechanism being unavailable.
    """
    names = groups if groups is not None else list(GROUPS)
    checked = {g: {n: present(n) for n in GROUPS.get(g, [])} for g in names}
    missing = [n for g in names for n in GROUPS.get(g, []) if not present(n)]
    blocking = [n for g in names if g in REQUIRED
                for n in REQUIRED[g] if not present(n)]
    return {"groups": checked, "ok": not blocking, "missing": missing,
            "blocking_missing": blocking}


def missing_for(group_names: list[str]) -> list[str]:
    """Missing env vars for the given groups only."""
    names: list[str] = []
    for g in group_names:
        names += GROUPS.get(g, [])
    return [n for n in names if not present(n)]


def _env(name: str) -> str:
    value = _resolve(name)
    if not value:
        raise CredMissing(f"Credential '{name}' is not injected at runtime.")
    return value


# ---- self-contained primitive (fallback) -----------------------------------------

_local_scopes: tuple[str, ...] = ()


def _local_get_zoom_token() -> str:
    global _local_scopes
    account, cid, csec = _env("ZOOM_ACCOUNT_ID"), _env("ZOOM_CLIENT_ID"), _env("ZOOM_CLIENT_SECRET")
    basic = base64.b64encode(f"{cid}:{csec}".encode()).decode()
    data = urllib.parse.urlencode(
        {"grant_type": "account_credentials", "account_id": account}
    ).encode()
    req = urllib.request.Request(
        "https://zoom.us/oauth/token", data=data, method="POST",
        headers={"Authorization": f"Basic {basic}",
                 "Content-Type": "application/x-www-form-urlencoded"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        payload = json.loads(r.read().decode())
    _local_scopes = tuple(sorted((payload.get("scope") or "").split()))
    return payload["access_token"]


# ---- REUSE 통합 스킬 1's primitive when present (single source of truth) ------------

def _load_caf_core():
    """Load the sibling credential_access_foundation/core as package 'caf_core'
    (submodule_search_locations makes its 'from . import …' relative imports resolve).
    Returns the module, or None if the sibling skill isn't present / fails to load."""
    if "caf_core" in sys.modules:
        return sys.modules["caf_core"]
    here = os.path.dirname(os.path.abspath(__file__))
    caf_dir = os.path.normpath(os.path.join(here, "..", "..", "credential_access_foundation", "core"))
    init = os.path.join(caf_dir, "__init__.py")
    if not os.path.isfile(init):
        return None
    try:
        spec = importlib.util.spec_from_file_location(
            "caf_core", init, submodule_search_locations=[caf_dir]
        )
        mod = importlib.util.module_from_spec(spec)
        sys.modules["caf_core"] = mod
        spec.loader.exec_module(mod)
        return mod
    except Exception:
        sys.modules.pop("caf_core", None)
        return None


_caf = _load_caf_core()
REUSED_FROM_FOUNDATION: bool = _caf is not None

if REUSED_FROM_FOUNDATION:
    def get_zoom_token() -> str:
        """The one credential-bearing call this composite makes, routed through the hub's
        own primitive — so there is exactly ONE governed intake for the whole pipeline."""
        return _caf.zoom_auth.get_access_token()

    def granted_scopes() -> tuple[str, ...]:
        return _caf.zoom_auth.granted_scopes()

    def missing_scopes(required: list[str]) -> list[str]:
        return _caf.zoom_auth.missing_scopes(required)
else:
    get_zoom_token = _local_get_zoom_token  # standalone fallback only — the hub is absent

    def granted_scopes() -> tuple[str, ...]:
        if not _local_scopes:
            _local_get_zoom_token()
        return _local_scopes

    def missing_scopes(required: list[str]) -> list[str]:
        have = granted_scopes()
        return [n for n in required
                if n not in have and f"{n}:admin" not in have]


# ---- the mail transport's settings, drawn the SAME WAY the Zoom token is ------------

DEFAULT_SMTP_PORT = 587  # STARTTLS submission. Configuration, not a credential.


def _draw(name: str) -> str:
    """One credential VALUE, routed exactly as get_zoom_token() is: through the HUB's own
    `secrets.draw()` when 통합 스킬 1 is present, and only through a local read when it is
    absent. Draw-and-release — the value is returned to the caller's immediate use and is
    never cached, logged or persisted here."""
    if REUSED_FROM_FOUNDATION:
        try:
            return _caf.secrets.draw(name)
        except Exception as e:  # the hub's SecretMissing, re-raised in this module's type
            raise CredMissing(str(e)) from None
    return _env(name)


def smtp_settings() -> dict:
    """The mail transport's connection settings, values drawn at call time.

    The four GOVERNED names come through the hub. `SMTP_PORT` does not: it is not a secret
    and is not in the hub's inventory, so it is read as ordinary configuration and defaults
    to 587. The password is returned as stored; normalising it (Gmail displays an app
    password in groups of four) is the sending call's business, not custody's.
    """
    port_raw = os.environ.get("SMTP_PORT") or _reg_value("SMTP_PORT") or ""
    try:
        port = int(port_raw) if port_raw.strip() else DEFAULT_SMTP_PORT
    except ValueError:
        port = DEFAULT_SMTP_PORT
    return {
        "host": _draw("SMTP_HOST"),
        "port": port,
        "user": _draw("SMTP_USER"),
        "password": _draw("SMTP_PASSWORD"),
        "from": _draw("SMTP_FROM"),
        "via_hub": REUSED_FROM_FOUNDATION,
    }


# NOTE — this module reports which scopes are GRANTED. It deliberately does NOT hold a
# table of which scopes each operation NEEDS: those names belong to the endpoint map
# (ZOOM_IMPLEMENTATION_ENDPOINT_MAP, governed by 통합 스킬 1), and a second copy here would
# be a second source of truth that drifts. Ask `core.endpoints.missing_scopes_for(...)`.
