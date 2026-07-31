---
name: sync_edge_secret_to_build_invocation_skill
description: "Edge invocation caller for the sync edge INTEGRATION_SECRET_MANAGEMENT -> ZOOM_BUILD_PLATFORM. Calls the producer to finalize the credential custody boundary, then hands that finalized output to the consumer before it proceeds. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_secret_to_build_invocation_skill

Caller skill owning the sync calling behavior of edge `sync_edge_secret_to_build`. It does not modify
the atomic skills — it sequences them and preserves the finalize-then-read guarantee.

## Procedure (sync: finalize_then_read_before_proceed)

1. Invoke the producer [INTEGRATION_SECRET_MANAGEMENT](../../../INTEGRATION_SECRET_MANAGEMENT/SKILL.md)
   unchanged; let it finalize its output — the one-boundary credential custody (encrypted store +
   handles, draw-and-release supply, audit seam).
2. Read that finalized output.
3. Only then invoke the consumer [ZOOM_BUILD_PLATFORM](../../../ZOOM_BUILD_PLATFORM/SKILL.md) unchanged,
   passing the custody boundary so the app foundation holds no live credentials and defers every secret
   to the governed store.

## Guarantee

`finalize_then_read_before_proceed` — the consumer proceeds only after the producer's output is
finalized and read. Payload: established credential custody boundary / handles.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- sourceInvocation -> credential_access_foundation_invocation.md
- producerSkill -> [INTEGRATION_SECRET_MANAGEMENT](../../../INTEGRATION_SECRET_MANAGEMENT/SKILL.md)
- consumerSkill -> [ZOOM_BUILD_PLATFORM](../../../ZOOM_BUILD_PLATFORM/SKILL.md)
- atomicSkillsUnchanged -> true
