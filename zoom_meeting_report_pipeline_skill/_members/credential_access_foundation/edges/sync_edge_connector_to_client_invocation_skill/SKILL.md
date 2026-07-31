---
name: sync_edge_connector_to_client_invocation_skill
description: "Edge invocation caller for the sync edge ZOOM_MCP_CONNECTOR -> ZOOM_MCP_CLIENT. Calls the producer to finalize the placed mediation boundary, then hands it to the consumer that invokes through it. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_connector_to_client_invocation_skill

Caller skill owning the sync calling behavior of edge `sync_edge_connector_to_client`. It does not
modify the atomic skills — it sequences them and preserves the finalize-then-read guarantee.

## Procedure (sync: finalize_then_read_before_proceed)

1. Invoke the producer [ZOOM_MCP_CONNECTOR](../../../ZOOM_MCP_CONNECTOR/SKILL.md) unchanged; let it
   finalize the placed mediation boundary (transport configuration, authentication mediation, session —
   credentials drawn-and-released from the hub, never kept).
2. Read that finalized output.
3. Only then invoke the consumer [ZOOM_MCP_CLIENT](../../../ZOOM_MCP_CLIENT/SKILL.md) unchanged, which
   invokes *through* that mediation and names authentication as a live dependency it does not own.

## Guarantee

`finalize_then_read_before_proceed` — the consumer proceeds only after the producer's output is
finalized and read. Payload: placed mediation boundary (transport, auth mediation, session).

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- sourceInvocation -> credential_access_foundation_invocation.md
- producerSkill -> [ZOOM_MCP_CONNECTOR](../../../ZOOM_MCP_CONNECTOR/SKILL.md)
- consumerSkill -> [ZOOM_MCP_CLIENT](../../../ZOOM_MCP_CLIENT/SKILL.md)
- atomicSkillsUnchanged -> true
