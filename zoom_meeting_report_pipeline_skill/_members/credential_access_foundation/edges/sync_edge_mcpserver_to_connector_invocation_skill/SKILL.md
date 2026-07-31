---
name: sync_edge_mcpserver_to_connector_invocation_skill
description: "Edge invocation caller for the sync edge ZOOM_MCP_SERVER -> ZOOM_MCP_CONNECTOR. Calls the producer to finalize the read MCP server declaration and access terms, then hands them to the consumer that mediates to that surface. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_mcpserver_to_connector_invocation_skill

Caller skill owning the sync calling behavior of edge `sync_edge_mcpserver_to_connector`. It does not
modify the atomic skills — it sequences them and preserves the finalize-then-read guarantee.

## Procedure (sync: finalize_then_read_before_proceed)

1. Invoke the producer [ZOOM_MCP_SERVER](../../../ZOOM_MCP_SERVER/SKILL.md) unchanged; let it finalize
   the read declaration (tools/resources/prompts/metadata) and the stated access terms (authorization,
   registration, account posture, rate limits).
2. Read that finalized output.
3. Only then invoke the consumer [ZOOM_MCP_CONNECTOR](../../../ZOOM_MCP_CONNECTOR/SKILL.md) unchanged,
   which mediates *to* that declared surface and performs the access terms the server only states.

## Guarantee

`finalize_then_read_before_proceed` — the consumer proceeds only after the producer's output is
finalized and read. Payload: read MCP server declaration + stated access terms.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- sourceInvocation -> credential_access_foundation_invocation.md
- producerSkill -> [ZOOM_MCP_SERVER](../../../ZOOM_MCP_SERVER/SKILL.md)
- consumerSkill -> [ZOOM_MCP_CONNECTOR](../../../ZOOM_MCP_CONNECTOR/SKILL.md)
- atomicSkillsUnchanged -> true
