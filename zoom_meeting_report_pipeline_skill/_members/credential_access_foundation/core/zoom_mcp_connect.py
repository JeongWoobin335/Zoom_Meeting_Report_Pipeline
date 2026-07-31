"""Establish the credential-and-access foundation and verify it against Zoom.

Order (mirrors the composite's member chain):
  1. preflight ALL credentials from the custody hub (presence only, values never printed)
  2. acquire a Zoom Server-to-Server OAuth token
  3. verify the access relationship (GET /users/me, endpoint from the map)
  4. AUDIT every endpoint-map row against the scopes Zoom actually granted
  5. report Meeting-SDK signing readiness (does NOT join a meeting)
  6. release the token (draw-and-release)

Step 4 exists because presence is not permission and a granted credential is not a
callable one. The map states what each action REQUIRES and the token response states what
the account WAS GRANTED; only crossing them says whether the call can be made. Both halves
were already in this package (`endpoint_map.ENDPOINT_MAP`, `zoom_auth.missing_scopes`) and
nothing joined them, so a caller had to hand-write the join every time — which meant the
one documented command reported a foundation as `ok` while an arm of it was unreachable.
The audit is folded into `establish_foundation()` rather than given its own entry point.
The reason is not a count of commands — it is that the audit answers the SAME question this
command already answers: *can this foundation actually be used?* Splitting it out would put
half of one answer behind a second invocation nobody is told to make, which is the same
defect in a new place.

There are TWO documented commands, and they are not variants of each other: `core.setup`
asks whether this MACHINE is set up (what is present, where to obtain what is not), and it
reaches nothing. This one asks whether ZOOM ACCEPTS what is present, which only a real call
can answer. A present credential is not an accepted one, so neither substitutes for the
other — and the audit belongs here, on the side that made the call.

`declared`/`verified` never means "will work" — this returns what the surface answered
on THIS call, not a guarantee. Standard library only.
"""
from __future__ import annotations

import json
import urllib.error
import urllib.request

from . import endpoint_map, secrets, zoom_auth


def verify_access(token: str | None = None) -> dict:
    """Confirm the token reaches the account via the 'verify_identity' endpoint row."""
    token = token or zoom_auth.get_access_token()
    url = endpoint_map.url_for("verify_identity")
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = json.loads(resp.read().decode())
        return {
            "ok": True, "checked_via": "GET /users/me",
            "account": {
                "id": body.get("id"), "email": body.get("email"),
                "account_id": body.get("account_id"), "type": body.get("type"),
            },
        }
    except urllib.error.HTTPError as e:
        return {"ok": False, "checked_via": "GET /users/me",
                "http_status": e.code, "reason": e.read().decode()[:200]}
    except urllib.error.URLError as e:
        return {"ok": False, "checked_via": "GET /users/me", "reason": str(e.reason)}


def audit_scopes() -> dict:
    """Cross every ENDPOINT_MAP row with the scopes Zoom reported granting.

    Costs NO extra request: the granted list came back in the same token response the
    access token did, so this reads the live cache. Call while the token is still drawn.

    Scope names are never typed here — required names come from the map, granted names
    from the hub. `:admin` variants satisfy their base name (see `zoom_auth.has_scope`).

    `callable` means the SCOPE requirement is satisfied, and nothing more. A plan
    entitlement can still refuse the call, so this reports a necessary condition, never a
    sufficient one.
    """
    granted = zoom_auth.granted_scopes()
    actions: dict = {}
    blocked: list[str] = []
    for action in sorted(endpoint_map.ENDPOINT_MAP):
        row = endpoint_map.resolve(action)
        required = row.get("scopes", [])
        lacking = zoom_auth.missing_scopes(required)
        actions[action] = {
            "call": f"{row['method']} {row['path']}",
            "requires": required,
            "missing": lacking,
            "callable": not lacking,
        }
        if lacking:
            blocked.append(action)
    return {
        "granted_count": len(granted),
        "granted": list(granted),
        "actions": actions,
        "blocked": blocked,
        "all_callable": not blocked,
        "limit": "scope-satisfaction only — a plan entitlement can still refuse the call",
    }


def establish_foundation() -> dict:
    """Preflight all credentials, acquire the token, verify the Zoom access relationship,
    audit the scopes, report downstream readiness, release. Returns a status dict, never a
    secret value. On any failure it RETURNS AT THAT POINT — the audit and the readiness map
    describe a relationship that holds, so neither is computed once it has been shown not to."""
    pf = secrets.preflight()
    result: dict = {"preflight": pf}
    if not pf["ok"]:
        result["ok"] = False
        result["reason"] = "missing required credentials: " + ", ".join(pf["missing"])
        return result
    try:
        token = zoom_auth.get_access_token()
        result.update(verify_access(token))
        if not result.get("ok"):
            # The access check FAILED. Stop here.
            #
            # This used to fall straight through and compute the scope audit and the
            # readiness map anyway, so a run whose token could not reach the account came
            # back carrying a table of which actions are callable — an answer about a
            # relationship that had just been shown not to hold. It also made the failure
            # result LONGER than the success one, and the documented shape said failure was
            # "shorter, not different".
            #
            # A scope audit crosses what the endpoint map REQUIRES against what the token
            # response says was GRANTED. When the token cannot reach the account, that
            # crossing describes nothing: `blocked: []` would read as "every arm is
            # callable" on a foundation that is not established at all.
            return result
        # Scope audit — while the token is still drawn, so it costs no extra request.
        # Reported, never blocking: a blocked arm does not invalidate the foundation,
        # it states which downstream call cannot be made with this credential.
        result["scope_audit"] = audit_scopes()
        # Downstream-capability readiness (presence only) — NOT a meeting join / send.
        result["readiness"] = {
            group: all(secrets.present(n) for n in names)
            for group, names in secrets.READINESS.items()
        }
        return result
    except zoom_auth.ZoomAuthError as e:
        result["ok"] = False
        result["reason"] = str(e)
        return result
    finally:
        zoom_auth.clear_token()  # draw-and-release


if __name__ == "__main__":
    # Manual smoke test: needs ZOOM_* creds in the environment. Prints status only
    # (no secret values are printed).
    print(json.dumps(establish_foundation(), indent=2, ensure_ascii=False))
