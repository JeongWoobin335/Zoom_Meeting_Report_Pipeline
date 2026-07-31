"""Credential access for bot_join_and_capture (통합 스킬 2b).

REUSE: when the sibling skill credential_access_foundation (통합 스킬 1) is present, this
module REUSES its Meeting SDK signature primitive as the single source of truth. When it
is absent, it falls back to a self-contained copy so this skill still runs standalone.
Either way, credential custody discipline holds: every secret is read from the environment
AT CALL TIME, never embedded/logged/persisted.

Credential group THIS composite needs — exactly one:
  - zoom_meeting_sdk (bot join): ZOOM_MEETING_SDK_KEY, ZOOM_MEETING_SDK_SECRET

The Zoom OAuth credentials are deliberately NOT here. Creating/retrieving the meeting and
sending the invitations are the sibling composite meeting_open_and_invite's (통합 스킬 2a)
act, performed earlier — possibly days earlier. Joining is authenticated by a signed
Meeting SDK JWT, which is its OWN mechanism: **a Server-to-Server OAuth / REST token does
NOT authenticate a join**, and substituting one fails in a way that mimics a bug.

Standard library only.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import importlib.util
import json
import os
import sys
import time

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


REQUIRED: dict[str, list[str]] = {
    "zoom_meeting_sdk": ["ZOOM_MEETING_SDK_KEY", "ZOOM_MEETING_SDK_SECRET"],
}


class CredMissing(RuntimeError):
    """A required credential was not injected at runtime."""


def present(name: str) -> bool:
    return bool(_resolve(name))


def preflight() -> dict:
    groups = {g: {n: present(n) for n in ns} for g, ns in REQUIRED.items()}
    missing = [n for ns in REQUIRED.values() for n in ns if not present(n)]
    return {"groups": groups, "ok": not missing, "missing": missing}


def missing_for(group_names: list[str]) -> list[str]:
    names: list[str] = []
    for g in group_names:
        names += REQUIRED.get(g, [])
    return [n for n in names if not present(n)]


def _env(name: str) -> str:
    value = _resolve(name)
    if not value:
        raise CredMissing(f"Credential '{name}' is not injected at runtime.")
    return value


# ---- self-contained primitive (fallback) -----------------------------------------

def _local_meeting_sdk_signature(meeting_number: str, role: int = 0,
                                 expiration_seconds: int = 7200) -> str:
    key, sec = _env("ZOOM_MEETING_SDK_KEY"), _env("ZOOM_MEETING_SDK_SECRET")
    iat = int(time.time()) - 30
    exp = iat + int(expiration_seconds)

    def b64(obj: dict) -> str:
        raw = json.dumps(obj, separators=(",", ":"), ensure_ascii=True).encode()
        return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()

    header = {"alg": "HS256", "typ": "JWT"}
    payload = {"appKey": key, "sdkKey": key, "mn": str(meeting_number),
               "role": int(role), "iat": iat, "exp": exp, "tokenExp": exp}
    signing_input = f"{b64(header)}.{b64(payload)}".encode()
    digest = hmac.new(sec.encode(), signing_input, hashlib.sha256).digest()
    signature = base64.urlsafe_b64encode(digest).rstrip(b"=").decode()
    return f"{b64(header)}.{b64(payload)}.{signature}"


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
    def meeting_sdk_signature(meeting_number: str, role: int = 0,
                              expiration_seconds: int = 7200) -> str:
        return _caf.meeting_sdk.meeting_sdk_signature(
            meeting_number, role=role, expiration_seconds=expiration_seconds
        )
else:
    meeting_sdk_signature = _local_meeting_sdk_signature
