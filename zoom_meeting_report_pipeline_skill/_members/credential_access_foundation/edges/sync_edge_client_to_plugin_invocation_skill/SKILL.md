---
name: sync_edge_client_to_plugin_invocation_skill
description: "Edge invocation caller for the sync edge ZOOM_MCP_CLIENT -> ZOOM_MCP_PLUGIN. Calls the producer to finalize the settled capability claims and constraints, then hands them to the consumer that composes user offers. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_client_to_plugin_invocation_skill

Caller skill owning the sync calling behavior of edge `sync_edge_client_to_plugin`. It does not modify
the atomic skills — it sequences them and preserves the finalize-then-read guarantee.

## Procedure (sync: finalize_then_read_before_proceed)

1. Invoke the producer [ZOOM_MCP_CLIENT](../../../ZOOM_MCP_CLIENT/SKILL.md) unchanged; let it finalize
   the settled capability claims — grounded declarations, no's classified as not-declared /
   not-authorized / not-authenticated / failed, and every constraint handed upward intact.
2. Read that finalized output.
3. Only then invoke the consumer [ZOOM_MCP_PLUGIN](../../../ZOOM_MCP_PLUGIN/SKILL.md) unchanged, which
   composes declared capability into user offers and carries those constraints into the wording a person
   reads.

## Guarantee

`finalize_then_read_before_proceed` — the consumer proceeds only after the producer's output is
finalized and read. Payload: settled capability claims + classified no's + constraints handed upward.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- sourceInvocation -> credential_access_foundation_invocation.md
- producerSkill -> [ZOOM_MCP_CLIENT](../../../ZOOM_MCP_CLIENT/SKILL.md)
- consumerSkill -> [ZOOM_MCP_PLUGIN](../../../ZOOM_MCP_PLUGIN/SKILL.md)
- atomicSkillsUnchanged -> true
