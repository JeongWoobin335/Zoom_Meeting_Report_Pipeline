"""Action -> Zoom endpoint map: the endpoint source of truth for this composite.

Per ZOOM_IMPLEMENTATION_ENDPOINT_MAP: every value carries its source URL, a freshness
date, its required scopes, and an honest status. `verified` never means "will work"
(entitlement is not documentation). Rows are `candidate` (not read live in this build);
re-verify against current official docs before production. Never invent or widen a
scope/endpoint outside this file.
"""
from __future__ import annotations

FRESHNESS = "2026-06-21"  # snapshot date of this vault's Zoom corpus; re-verify before production
API_BASE = "https://api.zoom.us/v2"

# SCOPE NAMING — read this before touching a `scopes` value.
#
# Zoom's scheme is GRANULAR: `<product>:<verb>:<object>`, with account-wide `:admin` and
# `:master` variants. The pre-granular short forms (`meeting:write`, `user:read`,
# `cloud_recording:read`) are NOT what an account grants today and do not appear anywhere
# in this vault's frozen scope catalog. A row carrying a short form makes
# `zoom_auth.missing_scopes()` report MISSING for a call the credential is perfectly
# authorized to make — a FALSE refusal, not a permission problem. That defect was live in
# this file until 2026-07-26 and made `verify_identity` report MISSING while its call
# returned 200.
#
# Every scope name below is quoted from this vault's frozen catalog
# (`_input/_document/zoom_scopes_catalog_2026_06_21.md`, descriptions in
# `zoom_scopes_catalog_with_desc_2026_06_21.md`) — never from memory. `has_scope()` accepts
# the `:admin` variant as satisfying the base name, so rows carry the BASE name.

# status: verified | candidate | unresolved | blocked
ENDPOINT_MAP: dict[str, dict] = {
    "authenticate": {
        "method": "POST", "path": "https://zoom.us/oauth/token", "scopes": [],
        "status": "candidate", "freshness_checked_at": FRESHNESS,
        "source": "https://developers.zoom.us/docs/internal-apps/s2s-oauth/",
        "note": "Server-to-Server OAuth, grant_type=account_credentials.",
    },
    "verify_identity": {
        "method": "GET", "path": "/users/me", "scopes": ["user:read:user"],
        "status": "verified", "freshness_checked_at": FRESHNESS,
        "source": "https://developers.zoom.us/docs/api/users/",
        "note": "Lightweight call to confirm the token works and read the operability envelope. "
                "Scope corrected 2026-07-26 from the pre-granular `user:read`; catalog row: "
                "`user:read:user` — View a user. Status raised to `verified` because this call "
                "was actually made and returned 200 — the one row here read live.",
    },
    "get_meeting": {
        "method": "GET", "path": "/meetings/{meetingId}", "scopes": ["meeting:read:meeting"],
        "status": "candidate", "freshness_checked_at": FRESHNESS,
        "source": "https://developers.zoom.us/docs/api/meetings/",
        "note": "Scope corrected 2026-07-26 from the pre-granular `meeting:read`; catalog row: "
                "`meeting:read:meeting`.",
    },
    "create_meeting": {
        "method": "POST", "path": "/users/{userId}/meetings", "scopes": ["meeting:write:meeting"],
        "status": "candidate", "freshness_checked_at": FRESHNESS,
        "source": "https://developers.zoom.us/docs/api/meetings/",
        "note": "Returns the meeting number + passcode a bot join is keyed to. Scope corrected "
                "2026-07-26 from the pre-granular `meeting:write`; catalog row: "
                "`meeting:write:meeting`.",
    },
    "update_meeting": {
        "method": "PATCH", "path": "/meetings/{meetingId}", "scopes": ["meeting:update:meeting"],
        "status": "candidate", "freshness_checked_at": FRESHNESS,
        "source": "https://developers.zoom.us/docs/api/meetings/",
        "note": "Used by 통합 스킬 2a to set `settings.meeting_invitees` — the WEAK invitation "
                "reach, kept for meetings created without registration. Whether Zoom actually "
                "mails anyone depends on the host account's notification settings, which the "
                "caller cannot see, so a 2xx here is not evidence a person was reached. "
                "Catalog row: `meeting:update:meeting`.",
    },
    "add_registrant": {
        "method": "POST", "path": "/meetings/{meetingId}/registrants",
        "scopes": ["meeting:write:registrant"],
        "status": "candidate", "freshness_checked_at": FRESHNESS,
        "source": "https://developers.zoom.us/docs/api/meetings/",
        "note": "Zoom issues the registrant a unique join URL and emails it — the invitation "
                "reach used by 통합 스킬 2a. Requires registration enabled AT MEETING CREATION; "
                "that is a scheduling-time fact and cannot be set from the send. Catalog row: "
                "`meeting:write:registrant` — Add a registrant to a meeting.",
    },
    "list_registrants": {
        "method": "GET", "path": "/meetings/{meetingId}/registrants",
        "scopes": ["meeting:read:list_registrants"],
        "status": "candidate", "freshness_checked_at": FRESHNESS,
        "source": "https://developers.zoom.us/docs/api/meetings/",
        "note": "The read-back that lets an invitation outcome be VERIFIED rather than asserted. "
                "Catalog row: `meeting:read:list_registrants` — View a meeting's registrants.",
    },
    "list_recordings": {
        "method": "GET", "path": "/meetings/{meetingId}/recordings",
        "scopes": ["cloud_recording:read:list_recording_files"],
        "status": "candidate", "freshness_checked_at": FRESHNESS,
        "source": "https://developers.zoom.us/docs/api/cloud-recording/",
        "note": "Scope corrected 2026-07-26 from the pre-granular `cloud_recording:read`. "
                "CAREFUL — this path is a MEETING's recordings, whose catalog row is "
                "`cloud_recording:read:list_recording_files` ('Returns all of a meeting's "
                "recordings'). It is NOT `cloud_recording:read:list_user_recordings` ('Lists all "
                "cloud recordings for a user'), which belongs to `GET /users/{userId}/recordings` "
                "— a different endpoint. Pairing them is an easy and load-bearing mistake.",
    },
}


class EndpointNotMapped(KeyError):
    """Requested action has no row in ENDPOINT_MAP."""


def resolve(action: str) -> dict:
    """Return a copy of the endpoint row for an action, or raise EndpointNotMapped."""
    if action not in ENDPOINT_MAP:
        raise EndpointNotMapped(
            f"No endpoint row for action '{action}'. Add it from the official doc "
            f"(with source + date) — never invent or widen an endpoint/scope here."
        )
    return dict(ENDPOINT_MAP[action])


def url_for(action: str, **params) -> str:
    """Build the absolute URL for an action, filling any {placeholders} from params."""
    row = resolve(action)
    path = row["path"]
    full = path if path.startswith("http") else API_BASE + path
    return full.format(**params) if params else full
