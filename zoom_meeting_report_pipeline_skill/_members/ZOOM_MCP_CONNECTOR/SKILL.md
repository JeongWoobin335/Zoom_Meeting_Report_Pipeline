---
name: ZOOM_MCP_CONNECTOR
description: "Place connectivity concerns against the mediation boundary - name each concern by what it does before what it is called, apply the corpus's own three-question role test to anything named a connector (not user-facing AND handles auth AND executes no workflows - all three, because no one of them is diagnostic), ask whether the concern would survive swapping both ends, name an owner or record 'unowned' as a finding, draw credentials at call time and show they were not kept, and date every configured fact because Zoom owns it and changes it without telling you. Use when a call must reach a Zoom MCP surface and no configured relationship is named; when a component is proposed or described as a 'connector'; when an auth step needs a home and the nearest layer with a token is this one; when a retry wants to know why it is retrying or a cache wants to live here; or when a host, transport mode, redirect URL or client id is about to be written down. Refuses the neighbours' work: does not declare or read the capability surface, does not invoke or interpret, does not package workflows, does not store or refresh a credential, does not choose endpoints, holds nothing that crosses it, and never asserts a deployment configuration, connector manifest or live transport binding."
---

# ZOOM_MCP_CONNECTOR

The terminal capability of the `ZOOM_MCP_CONNECTOR` derivation chain: **place every connectivity
concern where it belongs, and keep the connection a connection.**

A connector is the **network connection** of the MCP stack — the corpus's own analogy, and the whole
discipline in one word. A connection is defined by what it joins. It owns nothing at either end,
decides nothing about the traffic, and keeps nothing that crosses it. Everything below is that
sentence, made checkable.

This skill does not build a connector. It performs the recurring act the chain identified: **taking one
reach concern and settling whose it is** — because the failure this identity exists to prevent is not a
broken connection, it is an **unowned** one, which gets diagnosed at every layer except the one where
it lives.

## When to use

- A call must reach a Zoom MCP surface and **no configured relationship is named**.
- A component is proposed, adopted, or described as a **"connector"** — especially by its vendor.
- An **auth step** needs a home and the nearest layer holding a token is this one.
- A **retry** wants to know why it is retrying, or a **cache** wants to live here.
- An **environment** must be set up, or availability exposed to a user.
- A configured fact — **host, transport mode, redirect URL, client id, grant flow** — is about to be
  written down.
- A boundary is questioned: *does this belong to the connector, or to the map?*

## The two refusals that carry the skill

Everything else is procedure. These two are what the skill is for, and both are refusals of things that
look like competence:

1. **The label is not evidence.** Zoom's own documentation contains a page titled *Zoom for Claude
   Connector* that searches meetings, retrieves assets, and creates Canvas documents from Markdown —
   **user-facing, executes workflows.** By the corpus's own role test that is a plugin surface wearing a
   connector's name. The corpus warned you: *"companies may refer to their plugins as connectors and
   vice-versa."* **Reason from the name and this identity silently acquires workflow duties that are not
   its.**
2. **Noticing expiry is mediation; curing it is ownership.** This layer sees every 401. It touches the
   Bearer token on every request, against a token that lives about an hour. Holding the refresh token
   "just to retry smoothly" is the precise moment the connector becomes the credential owner — and it
   is the one failure that compromises **every other identity at once**, quietly, at the layer all
   traffic already passes through.

## Procedure

### 1. Name the concern by what it does — with the label covered

Before anything else, state the function: transport · authentication · environment setup · availability
· endpoint choice · purpose/workflow · storage · invocation · declaration · *a name*.

Answer from behaviour. **Not** from what it is called. **Not** from where it currently sits — "it's in
the connector module" is not an answer; "it picks which endpoint per action" is.

Every later step consumes this answer. Get it from the label and every step after is downstream of a
vendor's marketing.

### 2. If a name is involved, run the role test — BEFORE you read the page

Three questions, answered independently:

| question | connector |
|---|---|
| User-facing? | **No** |
| Handles connectivity/auth? | **Yes** |
| Executes workflows? | **No** |

**All three must match.** No single answer is diagnostic — client and server are "sometimes" on auth;
the server is also not user-facing. Only the conjunction identifies the role.

Run this **before** reading the component's documentation, not after. Read the page first and you have
already absorbed its framing; the corpus's warning only helps if you consult it in advance.

If a thing called a connector is user-facing and executes workflows: **say so out loud**, and place it
with `ZOOM_MCP_PLUGIN`. Do not soften it. The name being wrong is the finding.

### 3. Ask the swap question

> **Would this concern still make sense if both ends were swapped for different ones?**

- **Yes** → it is about the joining. It is mediation.
- **No** — it only makes sense because of *what* is at the far end, or *why* the call is being made →
  **not this identity's.**

This one question catches most drift before it has a chance to look reasonable, because a decision and a
retention both fail it immediately.

### 4. Name the owner — or record "unowned" as a finding

If step 3 said mediation, it is this identity's. Otherwise name the identity, by name:

| the concern is… | owner |
|---|---|
| what Zoom declares (tools, resources, prompts, metadata) | `ZOOM_MCP_SERVER` |
| what to invoke, and what the answer means | `ZOOM_MCP_CLIENT` |
| commands, workflows, user-facing packaging | `ZOOM_MCP_PLUGIN` |
| which endpoint, under which contract | `ZOOM_IMPLEMENTATION_ENDPOINT_MAP` |
| storing, refreshing, rotating, auditing secrets | `INTEGRATION_SECRET_MANAGEMENT` |

**"Unowned" is a finding you record, never a state you leave.** An unowned reach concern is a missing
identity, not a missing feature.

Naming the owner is your **whole** involvement. Do not do their work while you are there.

### 5. Check the grain — all four, or none

When a concern lands here, confirm the other three are here too: **transport configuration ·
authentication mediation · environment setup · user-facing availability.** They are the same question at
four points on one path.

If transport is here and auth was left to the callers, **stop**. That is not a lighter connector — it is
a **distributed credential**. Splitting the grain does not distribute the work; it distributes the
secret.

### 6. Custody: draw, use, release — and show it

Draw at call time, scope-minimally, from the governed store. Use. Release.

**Never** persist. **Never** log. **Never** embed in an artifact. **Never** put in a URL.

Then show it: if you cannot demonstrate the credential was not kept, this step has not passed.
Intentions do not count here — the whole point is that this failure is invisible from the outside.

Refresh, rotation, revocation and audit belong to `INTEGRATION_SECRET_MANAGEMENT` — **even though you
are the one who saw the 401.**

### 7. Decides nothing

Ask: does this behaviour reason about the traffic?

- Retrying a **dropped connection** → transport. Fine.
- Retrying because a **report is due** → workflow. Purpose has entered.
- Configuring which endpoint a **relationship** targets → environment setup. Fine.
- Choosing which endpoint an **action** calls → the map's.

The discriminator is simple: **does the choice vary per action?**

### 8. Keeps nothing

Meeting content and report records cross this layer. They do not stop here.

A cache "just for performance" makes the connection a content store — with none of the consent,
retention or evidence discipline that identities which *are* content stores carry. Refuse it in the form
it actually arrives: as an optimization.

### 9. Configuration is not the role

About to write a host, a transport mode, a redirect URL, a client id, a grant flow, a registration rule,
or a product name into what the connector **is**?

**Stop — you have left the identity.** Those are configured, perishable entities. They go in the
configuration. The role goes in the definition.

### 10. Date every configured fact

Source it was read from, and the date it was read. **No exceptions** — including facts that "obviously
won't change."

Zoom owns these facts. We are not the party who decides when the answer changes. An undated entry is not
a fact, it is a memory — and **a recalled fact is indistinguishable from a checked one.** Dating is what
makes staleness visible rather than merely present.

### 11. Record the placement — then stop

Which concern · placed by function as what · role-test answers if a name was involved · owner named ·
basis · read when.

A placement no one can audit is an opinion. Then stop: you have placed a concern, not built a system.

## The order is binding

**1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11.**

- **Function first** — every step consumes it; a label-derived answer poisons all of them.
- **Role test before you touch it** — after the reading, the framing is already in.
- **Swap before owner** — ask "whose?" first and you get a negotiation; ask "about the joining?" first
  and the owner is a lookup.
- **Owner before the refusals (5–8)** — checking custody on something that was never yours is rigour in
  the wrong file.
- **Grain before custody** — a split grain *causes* the custody failure; by then the credential is
  already distributed.
- **Custody before decides/keeps** — the credential failure compromises every identity; a decision or a
  cache compromises one. **Order the refusals by blast radius.**
- **Configuration before dating** — dating a fact you have already written into the definition just
  timestamps the error.
- **Record last** — run it earlier and it records intentions.

## Completion

A placement is complete when the concern was named by function with the label covered; the role test was
run on all three questions before the component's own documentation was read; the swap question was
asked; an owner was named or "unowned" was recorded as a finding; the four concerns were confirmed still
held together; any credential was drawn at call time and **shown** not kept; the behaviour was confirmed
to reason about no traffic and retain nothing; every configured fact went to the configuration carrying
its source and read-date; and the whole placement was recorded so a later reader can audit the boundary
without asking you.

## What this skill never does

- **Never reads or declares the capability surface** — what Zoom offers is `ZOOM_MCP_SERVER`'s reading.
  This skill places the reach, never the thing reached.
- **Never invokes, discovers or interprets** — `ZOOM_MCP_CLIENT` decides what to call and what the
  answer means.
- **Never defines a command, workflow or user-facing packaging** — `ZOOM_MCP_PLUGIN`'s, *especially*
  when the component in front of you is called a connector.
- **Never stores, refreshes, rotates or audits a credential** — draw and release;
  `INTEGRATION_SECRET_MANAGEMENT` holds.
- **Never chooses an endpoint or a contract** — `ZOOM_IMPLEMENTATION_ENDPOINT_MAP`'s. Name it and stop.
- **Never holds meeting content or report records** — nothing that crosses stays.
- **Never authors a deployment configuration, a connector manifest, or a live transport binding** — the
  identity's own boundary. Record that a configured fact is owned and dated; do not write the binding.
- **Never asserts a Zoom MCP host, transport mode, scope or product name as current** — every such fact
  in this vault's corpus is a **2026-06-21 snapshot**, and undated claims are forbidden outright.
- **Never re-decides an upstream verdict** — Stage 1's harvest, Stage 2's single-axis finding
  (*transport/auth mediation*, one axis, unsplit) and Stage 3's order are givens that flow forward only.

## Derivation

This skill is the terminus of its chain, generated last, from the method — never written from memory:

`_identity/ZOOM_MCP_CONNECTOR.md`
→ `definesGoal` → `_goal/zoom_mcp_connector_goal.md`
→ `requiresTask` → `_task/zoom_mcp_connector_task.md`
→ `requiresKnowledge` → `_knowledge/zoom_mcp_connector_knowledge.md`
→ `appliedThrough` → `_method/zoom_mcp_connector_method.md`
→ `developsSkill` → **this skill**

Chain source (the identity's own note):
`_input/_document/zoom_identity_07_zoom_mcp_connector_2026_06_30.md`

Entity source, read as dated ENTITIES and never as this identity's content:
`_input/_document/zoom_mcp_and_docs_2026_06_21.md`
