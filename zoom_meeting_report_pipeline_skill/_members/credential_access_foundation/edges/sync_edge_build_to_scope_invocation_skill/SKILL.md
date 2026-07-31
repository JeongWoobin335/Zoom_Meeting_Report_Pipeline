---
name: sync_edge_build_to_scope_invocation_skill
description: "Edge invocation caller for the sync edge ZOOM_BUILD_PLATFORM -> ZOOM_APP_SCOPE_CATALOG. Calls the producer to finalize the app foundation, then hands the scope registration point to the consumer before it derives scopes. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_build_to_scope_invocation_skill

Caller skill owning the sync calling behavior of edge `sync_edge_build_to_scope`. It does not modify the
atomic skills — it sequences them and preserves the finalize-then-read guarantee.

## Procedure (sync: finalize_then_read_before_proceed)

1. Invoke the producer [ZOOM_BUILD_PLATFORM](../../../ZOOM_BUILD_PLATFORM/SKILL.md) unchanged; let it
   finalize the decided/created/configured app foundation (app type + reason, scope registration point,
   operability envelope).
2. Read that finalized output.
3. Only then invoke the consumer [ZOOM_APP_SCOPE_CATALOG](../../../ZOOM_APP_SCOPE_CATALOG/SKILL.md)
   unchanged, deriving least-privilege scopes against the registration point the app now exposes.

## Guarantee

`finalize_then_read_before_proceed` — the consumer proceeds only after the producer's output is
finalized and read. Payload: app foundation + scope registration point + envelope.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- sourceInvocation -> credential_access_foundation_invocation.md
- producerSkill -> [ZOOM_BUILD_PLATFORM](../../../ZOOM_BUILD_PLATFORM/SKILL.md)
- consumerSkill -> [ZOOM_APP_SCOPE_CATALOG](../../../ZOOM_APP_SCOPE_CATALOG/SKILL.md)
- atomicSkillsUnchanged -> true
