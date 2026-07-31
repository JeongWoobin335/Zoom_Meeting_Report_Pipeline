"""Endpoint resolution for meeting_open_and_invite (통합 스킬 2a).

ZOOM_IMPLEMENTATION_ENDPOINT_MAP's whole point is that an action's endpoint and its
required scopes come from ONE map carrying a source URL and a freshness date — never from
a path typed inline at the call site. This module is how this composite honours that: it
asks `credential_access_foundation` (통합 스킬 1) for the row and builds the URL from it.

Why it matters here concretely: until 2026-07-26 the hub's map carried pre-granular scope
names (`meeting:write`) that no account grants today, so a scope gate built on it refused
calls the credential was authorized to make. A caller that had typed its own paths and its
own scope names would not have been fixed when the map was — it would have kept its own
private, wrong copy. One map, one correction, every caller fixed.

FALLBACK: when the hub is absent (this skill run standalone), a local copy of exactly the
rows this composite uses is used instead — same paths, same catalog-sourced scope names,
same discipline. It is a fallback, not a second source of truth: the hub wins whenever it
is present, and the local rows carry the same provenance note so a drift between them is
visible rather than silent.
"""
from __future__ import annotations

from . import creds

API_BASE = "https://api.zoom.us/v2"

# Local fallback rows — used ONLY when 통합 스킬 1 is not installed alongside this skill.
# Scope names quoted from this vault's frozen catalog
# (`_input/_document/zoom_scopes_catalog_2026_06_21.md`), never from memory. Zoom's scheme
# is granular; the pre-granular short forms do not appear in that catalog at all.
_FALLBACK: dict[str, dict] = {
    "get_meeting": {
        "method": "GET", "path": "/meetings/{meetingId}",
        "scopes": ["meeting:read:meeting"],
    },
    "create_meeting": {
        "method": "POST", "path": "/users/{userId}/meetings",
        "scopes": ["meeting:write:meeting"],
    },
    "update_meeting": {
        "method": "PATCH", "path": "/meetings/{meetingId}",
        "scopes": ["meeting:update:meeting"],
    },
    "add_registrant": {
        "method": "POST", "path": "/meetings/{meetingId}/registrants",
        "scopes": ["meeting:write:registrant"],
    },
    "list_registrants": {
        "method": "GET", "path": "/meetings/{meetingId}/registrants",
        "scopes": ["meeting:read:list_registrants"],
    },
}


class EndpointNotMapped(KeyError):
    """Requested action has no row in the endpoint map."""


def _hub_map():
    caf = creds._caf
    return getattr(caf, "endpoint_map", None) if caf is not None else None


def from_hub() -> bool:
    """True when rows are being read from 통합 스킬 1's map rather than the local fallback."""
    return _hub_map() is not None


def resolve(action: str) -> dict:
    """The endpoint row for an action — hub first, local fallback only if the hub is absent."""
    hub = _hub_map()
    if hub is not None:
        try:
            return hub.resolve(action)
        except Exception:
            # The hub is present but has no row for this action. Do NOT silently invent one
            # from the fallback — that is exactly how a private, divergent copy is born.
            raise EndpointNotMapped(
                f"통합 스킬 1's endpoint map has no row for '{action}'. Add it there (with "
                f"source URL + freshness date) rather than typing the path at the call site."
            ) from None
    if action not in _FALLBACK:
        raise EndpointNotMapped(f"No endpoint row for action '{action}' (standalone fallback).")
    return dict(_FALLBACK[action])


def url_for(action: str, **params) -> str:
    """Absolute URL for an action, filling any {placeholders} from params."""
    hub = _hub_map()
    if hub is not None:
        return hub.url_for(action, **params)
    row = resolve(action)
    path = row["path"]
    full = path if path.startswith("http") else API_BASE + path
    return full.format(**params) if params else full


def method_for(action: str) -> str:
    return resolve(action)["method"]


def scopes_for(action: str) -> list[str]:
    """The scopes the MAP says this action needs — the single source those names come from."""
    return list(resolve(action).get("scopes", []))


def missing_scopes_for(*actions: str) -> list[str]:
    """Which scopes the credential lacks for these actions, deduped in first-seen order.

    Both halves come from a governed source and neither is typed here: the scope NAMES come
    from the endpoint map, the GRANTS come from the custody hub's token response. That is
    what stops the two from drifting apart into a false refusal.
    """
    need: list[str] = []
    for a in actions:
        for s in scopes_for(a):
            if s not in need:
                need.append(s)
    return creds.missing_scopes(need)
