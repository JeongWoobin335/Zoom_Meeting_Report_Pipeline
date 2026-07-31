"""Zoom Server-to-Server OAuth token acquisition.

Credentials are drawn at call time from the custody hub (secrets.py) and NEVER
embedded here. The token is held in memory only for its lifetime and re-fetched on
expiry; never written to disk or logged (draw-and-release). Refresh/rotation/audit
of the underlying secret is the custody hub's concern, not this module's.

Standard library only.
"""
from __future__ import annotations

import base64
import json
import time
import urllib.error
import urllib.parse
import urllib.request

from . import secrets

_TOKEN_URL = "https://zoom.us/oauth/token"
# In-memory only; never persisted. `scopes` rides along from the SAME token response —
# what a credential is ALLOWED to do is a property of the credential, so it belongs with
# the credential authority rather than being re-discovered by each consumer.
_cache: dict = {"token": None, "expires_at": 0.0, "scopes": ()}


class ZoomAuthError(RuntimeError):
    """Auth could not be established (missing creds or token request failed)."""


def get_access_token(force_refresh: bool = False) -> str:
    """Return a valid account-level access token, fetching a fresh one if needed."""
    now = time.time()
    if not force_refresh and _cache["token"] and now < _cache["expires_at"] - 60:
        return _cache["token"]

    try:
        account_id = secrets.draw("ZOOM_ACCOUNT_ID")
        client_id = secrets.draw("ZOOM_CLIENT_ID")
        client_secret = secrets.draw("ZOOM_CLIENT_SECRET")
    except secrets.SecretMissing as e:
        raise ZoomAuthError(str(e)) from None

    basic = base64.b64encode(f"{client_id}:{client_secret}".encode()).decode()
    data = urllib.parse.urlencode(
        {"grant_type": "account_credentials", "account_id": account_id}
    ).encode()
    req = urllib.request.Request(
        _TOKEN_URL,
        data=data,
        method="POST",
        headers={
            "Authorization": f"Basic {basic}",
            "Content-Type": "application/x-www-form-urlencoded",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            payload = json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        raise ZoomAuthError(f"Token request failed: HTTP {e.code}") from None
    except urllib.error.URLError as e:
        raise ZoomAuthError(f"Token request failed: {e.reason}") from None

    token = payload.get("access_token")
    if not token:
        raise ZoomAuthError("Token response contained no access_token.")
    _cache["token"] = token
    _cache["expires_at"] = now + float(payload.get("expires_in", 3600))
    # Scope names only — no secret value. Zoom returns the GRANTED scope list here.
    _cache["scopes"] = tuple(sorted((payload.get("scope") or "").split()))
    return token


def granted_scopes(force_refresh: bool = False) -> tuple[str, ...]:
    """The scopes this credential actually carries, as Zoom reports them.

    Read from the SAME token response as the access token — no extra request. Consumers
    ask the hub instead of guessing, which is what stops a caller from testing a scope
    name that does not exist. Zoom's granular scheme names them
    `<product>:<verb>:<object>` with an optional `:admin` suffix (e.g.
    `meeting:write:meeting:admin`); the pre-granular short forms like `meeting:write` are
    NOT what an account grants today. Returns scope NAMES only, never a secret value.
    """
    get_access_token(force_refresh=force_refresh)
    return _cache["scopes"]


def has_scope(name: str) -> bool:
    """True if `name` is granted, counting its `:admin` variant as satisfying it.

    `meeting:write:meeting:admin` is the account-wide form of `meeting:write:meeting` and
    permits the same call, so a consumer asking for the base name is satisfied by either.
    """
    scopes = granted_scopes()
    return name in scopes or f"{name}:admin" in scopes


def missing_scopes(required: list[str]) -> list[str]:
    """Which of `required` this credential does NOT carry (base-or-`:admin`)."""
    return [n for n in required if not has_scope(n)]


def clear_token() -> None:
    """Release the in-memory token (draw-and-release). Safe to call anytime."""
    _cache["token"] = None
    _cache["expires_at"] = 0.0
    _cache["scopes"] = ()
