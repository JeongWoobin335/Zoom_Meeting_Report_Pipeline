---
name: sync_edge_marketplace_to_endpoint_invocation_skill
description: "Edge invocation caller for the sync edge ZOOM_APP_MARKETPLACE -> ZOOM_IMPLEMENTATION_ENDPOINT_MAP. Calls the producer to finalize the review-defence and distribution posture, then hands the defensible-app context to the consumer before it binds actions to endpoints. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_marketplace_to_endpoint_invocation_skill

Caller skill owning the sync calling behavior of edge `sync_edge_marketplace_to_endpoint`. It does not
modify the atomic skills — it sequences them and preserves the finalize-then-read guarantee.

## Procedure (sync: finalize_then_read_before_proceed)

1. Invoke the producer [ZOOM_APP_MARKETPLACE](../../../ZOOM_APP_MARKETPLACE/SKILL.md) unchanged; let it
   finalize the review-defence context — the dated distribution posture and the reconciled/defensible
   app whose scope requests are already judged.
2. Read that finalized output.
3. Only then invoke the consumer
   [ZOOM_IMPLEMENTATION_ENDPOINT_MAP](../../../ZOOM_IMPLEMENTATION_ENDPOINT_MAP/SKILL.md) unchanged,
   binding each action to a documented Zoom surface carrying the catalog's scopes — routing any scope
   gap upstream rather than inventing one.

## Guarantee

`finalize_then_read_before_proceed` — the consumer proceeds only after the producer's output is
finalized and read. Payload: distribution posture (dated) + reconciled/defensible app.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- sourceInvocation -> credential_access_foundation_invocation.md
- producerSkill -> [ZOOM_APP_MARKETPLACE](../../../ZOOM_APP_MARKETPLACE/SKILL.md)
- consumerSkill -> [ZOOM_IMPLEMENTATION_ENDPOINT_MAP](../../../ZOOM_IMPLEMENTATION_ENDPOINT_MAP/SKILL.md)
- atomicSkillsUnchanged -> true
