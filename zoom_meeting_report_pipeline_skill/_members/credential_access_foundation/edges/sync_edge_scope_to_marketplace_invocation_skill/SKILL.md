---
name: sync_edge_scope_to_marketplace_invocation_skill
description: "Edge invocation caller for the sync edge ZOOM_APP_SCOPE_CATALOG -> ZOOM_APP_MARKETPLACE. Calls the producer to finalize the justified scope set, then hands those reasons to the consumer for review-defence before it judges them. Calls the atomic skills unchanged; adds no sync parameter to them."
---

# sync_edge_scope_to_marketplace_invocation_skill

Caller skill owning the sync calling behavior of edge `sync_edge_scope_to_marketplace`. It does not
modify the atomic skills — it sequences them and preserves the finalize-then-read guarantee.

## Procedure (sync: finalize_then_read_before_proceed)

1. Invoke the producer [ZOOM_APP_SCOPE_CATALOG](../../../ZOOM_APP_SCOPE_CATALOG/SKILL.md) unchanged; let
   it finalize the minimal justified scope set (each term with its three-part reason and live-check
   date).
2. Read that finalized output.
3. Only then invoke the consumer [ZOOM_APP_MARKETPLACE](../../../ZOOM_APP_MARKETPLACE/SKILL.md)
   unchanged, which collects and judges those reasons — it never authors them here.

## Guarantee

`finalize_then_read_before_proceed` — the consumer proceeds only after the producer's output is
finalized and read. Payload: justified scope set + three-part reasons + live-check dates.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- sourceInvocation -> credential_access_foundation_invocation.md
- producerSkill -> [ZOOM_APP_SCOPE_CATALOG](../../../ZOOM_APP_SCOPE_CATALOG/SKILL.md)
- consumerSkill -> [ZOOM_APP_MARKETPLACE](../../../ZOOM_APP_MARKETPLACE/SKILL.md)
- atomicSkillsUnchanged -> true
