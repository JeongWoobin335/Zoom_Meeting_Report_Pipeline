---
name: INTEGRATION_SECRET_MANAGEMENT
description: "Govern the whole life of every integration credential the meeting AI report system uses — Zoom OAuth client id/secret and access/refresh tokens, the Zoom Meeting SDK Key/Secret, and the Discord and Telegram bot tokens — from ONE custody boundary: secure intake, encrypted-at-rest storage, refresh-before-expiry plus rotation/revocation, draw-and-release supply to a caller only at call time and scope-minimally, and an audit record per access. Use whenever the system takes a credential in (the first 'enter OAuth/key values' step), or any authenticated call/Meeting-SDK join/outbound send needs a credential drawn, or credentials must be rotated/revoked/audited. Records only pointers, NEVER secret values — forbids embedding or logging any secret and mandates runtime injection + draw-and-release. Refuses the neighbours' work: does not ACQUIRE tokens (ZOOM_OAUTH_AUTHENTICATION), build/config the app (ZOOM_BUILD_PLATFORM), govern content consent/retention (ZOOM_SECURITY_CONSENT_POLICY), or call/schedule/collect/deliver."
---

# INTEGRATION_SECRET_MANAGEMENT

The terminal capability of the `INTEGRATION_SECRET_MANAGEMENT` derivation chain: **govern every
integration credential from one custody boundary across its whole life — take it in, hold it encrypted,
keep it live, release it least-exposure at call time, audit every access — and never let a secret value
leave this boundary into a log, an artifact, or another identity.**

This is a cross-cutting hub, not a step in a sequence: it is where the pipeline's first step ("enter
OAuth/key values") lands, and the single place every authenticated action draws from. So its failure is
system-wide — a leaked or expired credential breaks, or compromises, every Zoom call, Meeting-SDK join,
and Discord/Telegram send at once.

## When to use

- The system takes a credential in — the first "input Zoom OAuth/key values" step — for any class:
  Zoom OAuth client id/secret + access/refresh tokens, Meeting SDK Key/Secret, Discord/Telegram bot
  tokens.
- Any authenticated action needs a credential drawn at call time: a Zoom API/MCP call, a Meeting-SDK
  join, an outbound Discord/Telegram send.
- Credentials must be refreshed, rotated, revoked, or their access audited.
- Any other identity is about to touch a secret — route it here instead, so that identity stays
  credential-free.

## The one rule that governs everything (hold it at every step)

**Record only pointers, never secret values.** A secret value transits *memory to the encrypted store
only*, and reaches a caller *only at call time*. It must **never** be:

- embedded in a skill, artifact, report, context package, delivery record, or config committed to the
  vault;
- written to a log line or echoed;
- placed in a URL or query string;
- handed to another identity to keep.

Secrets are **runtime-injected** into the store and **drawn-and-released** to callers — never hardcoded
and never persisted outside custody. Before writing anything anywhere, ask *is this a value someone
could authenticate with?* If yes, write the **handle/pointer**, not the value.

## Procedure

### 1. Intake through one surface — capture the value, keep only the handle

Accept every credential class through one secure input surface (the sole landing point for "enter
OAuth/key values"). As a value arrives it goes **straight into the encrypted store**; what leaves into
the concept layer is a **handle**. The value transits memory-to-store only — never a log, echo,
artifact, or URL. No class is exempt: Zoom OAuth id/secret, access/refresh tokens, Meeting SDK
Key/Secret, and Discord/Telegram bot tokens all use the same intake.

### 2. Store encrypted at rest — address by handle

Hold every credential **encrypted at rest** in the shared governed store; callers and artifacts refer
to it by **handle**, never value. The concrete store, cipher and key management are ENTITIES realized
against a real secret store and validated against current Zoom/Discord/Telegram requirements — this
skill requires *that* storage is encrypted-at-rest and handle-addressed, not a particular product.

**The test:** if a secret value can be read out of any log, artifact, report, delivery record, or URL,
this step has failed.

### 3. Keep credentials live — refresh before expiry, support rotation/revocation

Refresh an access token **before** it expires, using its refresh token — proactively, never waiting for
a call to fail. Support **rotation** (replace a credential) and **revocation** (kill it); because the
store is the single governed place, one rotation/revocation takes effect for every caller at once.

### 4. Release at call time — draw-and-release, scope-minimal, non-persisting

Supply a caller its credential **only at call time**, and only the **least** credential the call needs.
The caller receives it for that call and keeps **no durable copy**; the value's residence stays the
governed store. The value is **never persisted** into meeting content, context artifacts, reports, or
delivery records.

**The stop rule.** A caller asking to cache "for performance" is asking to breach draw-and-release —
decline, and supply again at the next call. If you are about to write a value into content/context/
report/delivery, write the **handle**, not the value.

### 5. Audit at the release seam

Every draw writes an audit record — *accessor identity*, *credential drawn*, *timestamp*. Because every
access passes the one governed store, the audit is complete by construction, including under concurrent
calls. An access that could occur without passing this seam (a cached copy) is exactly what step 4
forbids — steps 4 and 5 hold together.

## The order is binding

1 → 2 → 3 → 4 → 5, with the one-rule (pointers-not-values) held across all five. A value is taken in
before it is stored (1→2); refresh/rotation operate on a stored credential (2→3); a credential must be
current before release (3→4); the audit is written at the release seam (4 with 5). Custody is held
continuously or the secret is already out.

## Completion

Complete when: every credential class is taken in through one surface and held encrypted at rest;
access tokens are refreshed before expiry and rotation/revocation are supported; every caller is
supplied only at call time and scope-minimally with the value never persisted; every access is
auditable; and **not one secret value sits in the concept layer, any artifact, any log, any URL, or any
other identity** — each fact checkable from pointers alone, without ever seeing a secret.

## What this skill never does

- **Acquire** a token — the OAuth exchange / token caching is `ZOOM_OAUTH_AUTHENTICATION`'s; this owns
  custody of the credential once it exists (the operator adjudication that admitted this identity is
  precisely the ruling that custody is separable from acquisition).
- **Build or configure** the app — `ZOOM_BUILD_PLATFORM`, which holds no live credentials and defers
  here.
- **Govern consent/privacy/retention over meeting content** — `ZOOM_SECURITY_CONSENT_POLICY`; this
  governs credential storage, not content policy.
- **Call, schedule, collect, generate, or deliver** — it *supplies* `ZOOM_MEETING_SCHEDULING`, the
  collection surfaces, and `MEETING_OUTPUT_DELIVERY_DISPATCH` / `OUTBOUND_CHANNEL_ADAPTER` at call
  time; it does not do their work.
- **Embed, log, or persist a secret value** anywhere — pointers only; runtime injection and
  draw-and-release always.

## Derivation

Derivation path back to the identity — each stage READ and the next DERIVED from it, never written from
memory, no stage skipped:

- `_identity/INTEGRATION_SECRET_MANAGEMENT.md` — the
  concept this skill serves: the runtime credential custody/governance boundary for every integration
  credential
- `→ definesGoal` →
  `_goal/integration_secret_management_goal.md` —
  establish one governed custody boundary that takes every credential in, holds it encrypted, keeps it
  live, releases it least-exposure at call time, and audits access — with no secret in the concept
  layer
- `→ requiresTask` →
  `_task/integration_secret_management_task.md` —
  govern the whole life of every credential from one place: intake → encrypted storage → refresh/
  rotation/revocation → draw-and-release → audit, recording only pointers
- `→ requiresKnowledge` →
  `_knowledge/integration_secret_management_knowledge.md`
  — the credential classes; the token lifecycle (expiry/refresh/rotation/revocation); least-exposure/
  draw-and-release and where a value must never land; what makes an access auditable; the custody cut
- `→ appliedThrough` →
  `_method/integration_secret_management_method.md`
  — one intake surface, encrypted handle-addressed store, proactive refresh, call-time scope-minimal
  non-persisting release, audit at the release seam, the custody cut held throughout
- `→ developsSkill` → **this skill** (the terminus; no outgoing chain edge)

Chain source:
`_input/_document/zoom_identity_23_integration_secret_management_2026_07_15.md`
(`## Identity` L6-L9; `## Collected Facts` L16-L21; `## Boundary` L29-L31).

Provenance (resolvable into the run's sealed stage artifacts):
`Stage-1 § C0 Roster` row 8
← `Stage-2 § SettledRecords` row 8
· held in `Stage-2 § ManualReviewSet`
and admitted to Stage-4 by **operator adjudication (KEEP)** — not in the Stage-3
`CandidateSetForStage4`.
