"""Execution layer for the credential_access_foundation composite.

The nine member skills stay deliberately code-free concept/governance artifacts.
This package is the runtime implementation that CARRIES OUT what they govern:

- secrets          : credential custody hub (INTEGRATION_SECRET_MANAGEMENT) — every
                     credential drawn from env at call time, never embedded/logged
- zoom_auth        : Zoom Server-to-Server OAuth token acquisition
- meeting_sdk      : Zoom Meeting SDK JWT signature (join-config minting; does NOT join)
- endpoint_map     : action -> Zoom endpoint resolver (the endpoint source of truth)
- setup            : the WHOLE pipeline's prerequisites in ONE pass — every credential
                     with what it is, where to obtain it and which stage breaks without
                     it; the runtime dependencies; the output locations. Reports only;
                     stores nothing unless `--from-file … --apply` is given
- zoom_mcp_connect : establish_foundation() — preflight + OAuth + verify + scope audit
                     + release

TWO documented entry points, and they answer different questions:

    python -m core.setup            # is this machine set up? START HERE when it is not
    python -m core.zoom_mcp_connect # does Zoom actually accept these credentials?

The first measures what is present; the second is the only one that proves access. A
present credential is not an accepted one, so neither substitutes for the other.

Governance honored: secrets are runtime-injected and NEVER embedded, logged, or
persisted; custody is draw-and-release; endpoints come only from endpoint_map;
`verified` != "will work". No Hugging Face / diarization credential is in scope.
"""

# `zoom_mcp_connect` and `setup` are DELIBERATELY NOT eagerly imported here. Each is a
# module a documented command runs as `__main__` (`python -m core.<name>`), and importing
# one from the package `__init__` makes the interpreter load it TWICE — once via this line,
# once as `__main__` — which emits a RuntimeWarning on the skill's own smoke test.
# `from core import setup` still works: that statement imports the submodule itself.
from . import secrets, zoom_auth, meeting_sdk, endpoint_map  # noqa: F401

__all__ = ["secrets", "zoom_auth", "meeting_sdk", "endpoint_map", "setup", "zoom_mcp_connect"]
