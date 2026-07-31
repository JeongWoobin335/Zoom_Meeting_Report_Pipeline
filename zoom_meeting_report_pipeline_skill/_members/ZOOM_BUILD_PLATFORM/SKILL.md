---
name: ZOOM_BUILD_PLATFORM
description: "Establish the Zoom app foundation before any Zoom capability work begins - decide the app type by the consent question (user-delegated OAuth vs. account-level Server-to-Server vs. marketplace-distributed) and record the reason, create the app of that decided type, configure it only as far as the round-trip test (a scope can be registered and an authorization can round-trip), confirm the operability envelope against the real developer account, and hold the value/configuration cut throughout so no secret ever lands in the concept layer. Use whenever a Zoom integration needs its app foundation decided, created, configured or verified - and before scope, marketplace, MCP, meeting, media or AI work is started or debugged. Refuses the neighbours' work: does not derive least-privilege scopes, prepare a listing or review submission, store/refresh/rotate secrets, or call any API."
---

# ZOOM_BUILD_PLATFORM

The terminal capability of the `ZOOM_BUILD_PLATFORM` derivation chain: **walk the Zoom app foundation
into existence in dependency order, leaving a checkable fact at each step, and refuse every secret and
every neighbour's concern along the way.**

This foundation heads the chain — nothing upstream produces it. So its failure is not local: a wrong
app type means the wrong authorization model for every downstream call, and an unbuilt app means
scopes have nothing to register against and the chain cannot start.

## When to use

- A Zoom integration is starting and needs its app foundation decided, created or configured.
- Before scope, marketplace, MCP, meeting, media or AI work — this is their precondition.
- When downstream Zoom work fails in a way that smells like the foundation: authorization model
  mismatch, an app that cannot register the scope it needs, a capability the account cannot exercise.

## Procedure

### 1. Decide the app type by the consent question — and record the reason

Ask **one** question first:

> **Whose authorization does a call carry — an end user's, or the account's?**

| answer | type |
|---|---|
| an individual user consents; the system acts on their behalf | **OAuth app** (delegated access to Zoom APIs) |
| the account authorizes; there is no end-user consent step | **Server-to-Server OAuth** (account-level authorization, for internal integrations) |
| plus: other accounts must install it | **marketplace-distributed** |

Decide by the consent model, **never** by which is faster to set up — these are genuinely different
consent models, and convenience is not one of them.

**State the type WITH its reason.** A type recorded without a reason has not been decided, only chosen.

**If the answer is not crisp, STOP.** That is a requirements gap, not a build step. Record the open
question. A foundation on a guessed consent model is worse than an unbuilt one — everything downstream
inherits the guess, and the type is a property of the app at creation, not reconfigurable afterwards.

### 2. Create the app — of the type you decided

Create it on the Zoom App Marketplace or the developer dashboard (the two creation surfaces), per the
build flow. Then **read the created app back and confirm its type matches step 1.** Creation is not
evidence of correct creation.

### 3. Configure to the round-trip test — and stop there

> Configuration is complete enough when **a scope can be registered against the app and an
> authorization can round-trip** — and no further.

Work the items against that test: redirect URLs, allow lists, app metadata, the scope registration
point, distribution settings.

**The stop rule.** The neighbours' concerns are visible on the same configuration screen — that is the
trap:

- At the **scope** field: register the point. Do **not** derive which scopes are least-privileged →
  `ZOOM_APP_SCOPE_CATALOG`.
- At **distribution settings**: configure the setting. Do **not** begin a listing or review submission
  → `ZOOM_APP_MARKETPLACE`.

**Adjacency on a surface is not ownership of a concern.** If you are justifying a scope, you have left
this skill.

### 4. Confirm the operability envelope against the real account — minimally

Account capabilities, app type, user role, account context and plan constraints **can** affect what
can be built and tested. *Can* — they are variable, so they are confirmed against the real developer
account, never assumed from documentation. Documentation says what is possible in general; the
envelope is what is possible **here**.

Confirm only what the downstream chain will actually exercise — the envelope answers "can this system
build and test what it intends to?", not "what could this account do?"

**A blocking constraint is a FINDING, not a failure**: record it as a constraint on the chain and
surface it. Do **not** work around it by silently changing the app type — that re-opens step 1, which
is a decision, not a workaround.

### 5. Hold the value/configuration cut — throughout, not at the end

| the thing | class | lands in the concept layer? |
|---|---|---|
| redirect URL, allow list, app metadata, distribution setting, app type | configuration | **yes** |
| client identifier, client secret, secret material, access/refresh tokens | secret | **no** → `INTEGRATION_SECRET_MANAGEMENT` |

**The rule:** record **that** a credential exists and **where** it is governed — never its value.

**The test:** before recording anything, ask *is this a value someone could authenticate with?* If
yes, record the pointer, not the thing.

Apply this at steps 1–4, **not as a final sweep** — a secret excluded only at the end has already been
written down.

## The order is binding

1 → 2 → 3 → 4, with 5 held across all four. The type is a property of the app at creation (1 before
2); configuration surfaces belong to an app that exists (2 before 3); an envelope confirmed against an
unconfigured app tests nothing real (3 before 4).

## Completion

Complete when each step has left its checkable fact — the type **and its reason**; the app exists and
its type matches; configuration passes the round-trip test; the envelope is confirmed against the real
account; zero secret values in the concept layer — such that a reader confirms the foundation **from
those facts alone, without re-doing the work**.

## What this skill never does

Grant or minimize a scope (`ZOOM_APP_SCOPE_CATALOG`); prepare a listing or review submission
(`ZOOM_APP_MARKETPLACE`); store, refresh or rotate a secret (`INTEGRATION_SECRET_MANAGEMENT`); call an
API, schedule a meeting, collect content, or generate a report. The four refusals carry as much of the
skill's value as the four steps.

## Derivation

Derivation path back to the identity — each stage READ and the next DERIVED from it, never written
from memory, no stage skipped:

- `_identity/ZOOM_BUILD_PLATFORM.md` — the concept this
  skill serves: the developer foundation for creating, configuring, testing and operating Zoom apps
- `→ definesGoal` → `_goal/zoom_build_platform_goal.md` —
  establish a decided, created, configured, operable, credential-free foundation, provably, before
  downstream work begins
- `→ requiresTask` → `_task/zoom_build_platform_task.md` —
  walk the foundation into existence in dependency order, recording a checkable fact at each step
- `→ requiresKnowledge` →
  `_knowledge/zoom_build_platform_knowledge.md` —
  the app types and their authorization models; the creation surfaces; the required configuration
  items; the account facts that constrain build/test; the secret/configuration distinction
- `→ appliedThrough` →
  `_method/zoom_build_platform_method.md` — the consent
  question, the round-trip test, the stop rule, minimal envelope confirmation, the value/configuration
  cut
- `→ developsSkill` → **this skill** (the terminus; no outgoing chain edge)

Chain source: `_input/_document/zoom_identity_01_zoom_build_platform_2026_06_30.md`
(`## Identity` L6-L9; `## Collected Facts` L20-L28).
