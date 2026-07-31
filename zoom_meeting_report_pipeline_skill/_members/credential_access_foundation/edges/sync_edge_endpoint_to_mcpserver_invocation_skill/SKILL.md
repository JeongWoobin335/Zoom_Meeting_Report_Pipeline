---
name: sync_edge_endpoint_to_mcpserver_invocation_skill
description: "Edge invocation caller for the sync edge ZOOM_IMPLEMENTATION_ENDPOINT_MAP -> ZOOM_MCP_SERVER. Calls the producer to finalize the action-to-endpoint map, then hands the REST-side plan to the consumer so undeclared MCP needs route to a real owner. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_endpoint_to_mcpserver_invocation_skill

Caller skill owning the sync calling behavior of edge `sync_edge_endpoint_to_mcpserver`. It does not
modify the atomic skills — it sequences them and preserves the finalize-then-read guarantee.

## Procedure (sync: finalize_then_read_before_proceed)

1. Invoke the producer
   [ZOOM_IMPLEMENTATION_ENDPOINT_MAP](../../../ZOOM_IMPLEMENTATION_ENDPOINT_MAP/SKILL.md) unchanged; let
   it finalize the action-to-endpoint map (status per row, scopes carried from the catalog, the REST-side
   plan).
2. Read that finalized output.
3. Only then invoke the consumer [ZOOM_MCP_SERVER](../../../ZOOM_MCP_SERVER/SKILL.md) unchanged, which
   reads Zoom's MCP declaration and routes every *not-declared* need to this map as the API-side owner.

## Guarantee

`finalize_then_read_before_proceed` — the consumer proceeds only after the producer's output is
finalized and read. Payload: action-to-endpoint map (status rows, carried scopes, REST-side plan).

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- sourceInvocation -> credential_access_foundation_invocation.md
- producerSkill -> [ZOOM_IMPLEMENTATION_ENDPOINT_MAP](../../../ZOOM_IMPLEMENTATION_ENDPOINT_MAP/SKILL.md)
- consumerSkill -> [ZOOM_MCP_SERVER](../../../ZOOM_MCP_SERVER/SKILL.md)
- atomicSkillsUnchanged -> true
