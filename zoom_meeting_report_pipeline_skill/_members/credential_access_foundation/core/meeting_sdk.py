"""Zoom Meeting SDK JWT signature — a credential operation of the foundation.

Given a meeting number + role, mints the signed SDK JWT (HS256) that the Web or
native Meeting SDK needs to JOIN a meeting. The SDK Key/Secret are drawn at call
time from the custody hub (secrets.py); never embedded or logged.

This module does NOT join a meeting — joining (browser/native client) is the
collection stage's job. Here we only mint the credential-derived join signature /
config, because signing is a credential operation and belongs in the credential
foundation. Standard library only.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import time

from . import secrets


def _b64(obj: dict) -> str:
    raw = json.dumps(obj, separators=(",", ":"), ensure_ascii=True).encode()
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()


def meeting_sdk_signature(
    meeting_number: str,
    role: int = 0,
    expiration_seconds: int = 7200,
    skew_seconds: int = 30,
) -> str:
    """Mint an HS256 Meeting SDK JWT for the given meeting number and role.

    role: 0 = attendee/participant (a recording bot joins as attendee), 1 = host.
    """
    sdk_key = secrets.draw("ZOOM_MEETING_SDK_KEY")
    sdk_secret = secrets.draw("ZOOM_MEETING_SDK_SECRET")
    issued_at = int(time.time()) - int(skew_seconds)
    expires_at = issued_at + int(expiration_seconds)
    header = {"alg": "HS256", "typ": "JWT"}
    payload = {
        "appKey": sdk_key,
        "sdkKey": sdk_key,
        "mn": str(meeting_number),
        "role": int(role),
        "iat": issued_at,
        "exp": expires_at,
        "tokenExp": expires_at,
    }
    signing_input = f"{_b64(header)}.{_b64(payload)}".encode()
    digest = hmac.new(sdk_secret.encode(), signing_input, hashlib.sha256).digest()
    signature = base64.urlsafe_b64encode(digest).rstrip(b"=").decode()
    return f"{_b64(header)}.{_b64(payload)}.{signature}"


def build_join_config(
    meeting_number: str,
    passcode: str,
    display_name: str,
    role: int = 0,
) -> dict:
    """The credential-derived config the Meeting SDK consumes to join.

    The actual join (Web SDK in a browser, or a native client) is performed by the
    collection stage, not here — this only supplies the signed credentials.
    """
    return {
        "sdkKey": secrets.draw("ZOOM_MEETING_SDK_KEY"),
        "signature": meeting_sdk_signature(meeting_number, role=role),
        "meetingNumber": str(meeting_number),
        "password": passcode,
        "userName": display_name,
    }
