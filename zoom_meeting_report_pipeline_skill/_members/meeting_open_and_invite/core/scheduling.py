"""Create/schedule a Zoom meeting via REST — the meeting number + passcode a bot
join is keyed to. Uses the Zoom S2S OAuth token (needs the meeting:write scope on
the OAuth app). Standard library only.
"""
from __future__ import annotations

import json
import urllib.error
import urllib.request

from . import creds, endpoints


def create_meeting(
    topic: str = "Meeting report test",
    meeting_type: int = 2,  # 2 = scheduled
    start_time: str | None = None,  # ISO 8601, e.g. "2026-07-25T14:00:00Z"
    duration: int = 60,
    timezone: str = "Asia/Seoul",
    registration: bool = True,
) -> dict:
    """Create a meeting under the account's 'me' user; return its join coordinates.

    `registration` decides — IRREVERSIBLY, at creation — whether the Zoom registrant
    mechanism is available for this meeting at all. It is the single most consequential
    setting this call makes, because it CANNOT be turned on later:

      True  (approval_type 1, auto-approve) -> registration ON. The invitation step can add
            each named person as a registrant, and ZOOM issues them a unique join URL by
            email. No mail credential is needed anywhere in the pipeline. Cost: attendees
            pass through a short registration form once instead of clicking straight in.
      False (approval_type 2, no registration) -> straight-in join, but the registrant
            mechanism is GONE for this meeting and the only remaining reach is
            `settings.meeting_invitees`, whose delivery depends on the host account's
            notification settings and guarantees nothing.

    Registration may be unavailable on some Zoom plans; if the create call rejects it,
    that is an account-entitlement fact, not a code fault — re-run with registration=False
    and accept the weaker reach.
    """
    token = creds.get_zoom_token()
    body: dict = {
        "topic": topic, "type": meeting_type, "duration": duration, "timezone": timezone,
        "settings": {"join_before_host": True, "waiting_room": False,
                     "approval_type": 1 if registration else 2},
    }
    if start_time:
        body["start_time"] = start_time
    # URL + method come from the endpoint map (ZOOM_IMPLEMENTATION_ENDPOINT_MAP), not typed
    # here — so a corrected map row reaches this call without editing this file.
    req = urllib.request.Request(
        endpoints.url_for("create_meeting", userId="me"),
        data=json.dumps(body).encode(), method=endpoints.method_for("create_meeting"),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            m = json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        detail = e.read().decode()[:300]
        needed = ", ".join(endpoints.scopes_for("create_meeting"))
        raise RuntimeError(
            f"create_meeting failed: HTTP {e.code}. {detail} "
            f"(the OAuth app may lack the scope(s) the endpoint map states for this action: "
            f"{needed} — or their :admin variant. Grant, then retry.)"
        ) from None
    return {
        "meeting_number": str(m.get("id")),
        "passcode": m.get("password", ""),
        "join_url": m.get("join_url", ""),
        "start_url": m.get("start_url", ""),
        "topic": m.get("topic"),
        "host_email": m.get("host_email"),
    }
