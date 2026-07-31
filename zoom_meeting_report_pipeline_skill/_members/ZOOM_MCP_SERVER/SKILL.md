---
name: ZOOM_MCP_SERVER
description: "Relate to Zoom's MCP server surface as something Zoom declares and you read - state what the system needs before opening any server card, read the declaration from the page in front of you and stamp it with that source and today's date, cover all four kinds (tools, resources, prompts, metadata) because the constraints live in the metadata, ask scopes at the tool grain rather than the server grain, and status every need declared/not-declared/declared-but-unreachable/unread so the gaps are readable rather than deleted. Use when deciding whether Zoom MCP can serve an agent-facing need; when reading or re-verifying what a Zoom MCP server exposes; when a capability is missing and a REST call would 'just work'; when a doc page says Connector or Plugin and you must tell which role it actually is; or when a tool is listed but the license is not held. Refuses the neighbours' work: does not connect, authenticate, transport, invoke, or package; does not plan REST endpoints; does not hold credentials; never asserts a tool catalog; and never claims a declared capability will work."
---

# ZOOM_MCP_SERVER

The terminal capability of the `ZOOM_MCP_SERVER` derivation chain: **know what Zoom currently declares
an agent may do, what it does not, and how old the knowing is — without ever asserting capability on
Zoom's behalf, quietly substituting the REST API for it, or absorbing the three roles that sit next to
it.**

**Zoom owns this surface.** Everything here is a *reading*, not a construction. It changes without any
signal reaching us — no compile error, no failing test — and the whole MCP layer below is defined
against what it declares: the connector mediates *to* it, the client invokes *through* that mediation,
the plugin packages what the client can then do. So an error here is inherited three times over, by
layers that were right to trust the declaration.

## When to use

- Deciding whether Zoom MCP can serve an agent-facing need at all.
- Reading, or re-verifying, what a Zoom MCP server exposes.
- A need has no declared capability, and the REST endpoint exists.
- A page says "Connector" or "Plugin" and you must decide which role the thing actually is.
- A tool is listed and the license, plan or admin authorization is not held.
- Someone is about to write today's tool list into the definition of what the server is.

## The two refusals that carry the skill

Everything below is procedure. These two are the skill:

> **1. Never write a value you did not just read.** The surface is Zoom-owned: it changes without
> telling you, so familiarity is anti-evidence. The better you know it, the less the check feels
> necessary — and the more layers below will trust what you wrote.
>
> **2. Never satisfy an undeclared MCP need from the REST side.** If the surface does not declare it,
> the answer is **not declared** — a finding to route, not a gap to fill with a call.

Refusal 1 fails **invisibly**: nothing about a remembered reading looks different from a checked one,
and the layer that finally notices is the one furthest from the page. Refusal 2 fails **while
working**: the call succeeds, the feature ships, the ticket closes — and the system now claims an MCP
capability it does not have. **Both pressures run in one direction, always**, and the cost of both
lands on someone else, later.

## Procedure

### 1. State the need — with the catalog shut

Write down what the system wants an agent to be able to do with Zoom, in the system's own words, read
off the chain above: find the meeting that was discussed · retrieve its recorded assets · retrieve the
transcript resource · hand the result back to the agent.

Attribute each need to the identity that requires it.

**Do not start from the server's tool list.** Start there and you produce a map of what Zoom offers —
needs nobody has, gaps nobody notices — and the reading quietly becomes the requirement. The need list
answers to the chain; the declaration answers to Zoom.

### 2. Check the direction before you read the page

**Who declares?**

| the page shows | direction | is it this identity? |
|---|---|---|
| external MCP clients (AI agents) connecting to Zoom product servers | Zoom declares, we discover | **yes** |
| Zoom AI Companion / AI Studio connecting *out* to an external MCP server | someone else declares, Zoom discovers | **no — Zoom is the client there** |

Both live in the same doc set, adjacent in navigation, using the same words. The mirror case is
literally described as *"discovers the tools that server exposes"* — the phrase that identifies the
**client** role. Read it as this identity and every value you extract is about the wrong end of the
arrow.

### 3. Read the declaration — from the page in front of you

Open Zoom's current MCP documentation **now**, or discover against the live surface, and read out what
is declared. Then ask, per value: **"What did I open, and when?"** If you cannot name both, the value
is recall — status it `unread` and move on. Do not launder a memory into a record by writing it
confidently.

**Expect this structure** — a reading that produces none of it has not read the surface:

| what you will find | why it matters |
|---|---|
| servers **partitioned by product area** (Meetings, Chat, Whiteboard, Docs, …) | a need answered by one server is not answered by another |
| **per-product, per-transport endpoints** | the address is an entity — and even one dated snapshot can carry two different hosts |
| tools declared **per server** | the tool is the unit of capability |
| **scopes listed per tool** | not per server — see below |

### 4. Read all four kinds — not tools alone

The declaration is **one grain in four kinds**: the **tools** declared · the **resources** exposed ·
the **prompts** offered · the **metadata / capability descriptions** that qualify them.

A reading that captured tool names and stopped has read a column and called it the table. **The
constraints live in the metadata**, and the constraints decide whether the capability is usable at all.
A tool name without its terms reads filled and behaves unfilled.

### 5. Ask scopes at the tool grain

> **"Am I asking what the SERVER requires, or what the TOOL requires?"**

Zoom lists required scopes in the respective **tools** section of each product server. *"What scopes
does the Zoom MCP server need"* is not a well-formed question — and asking it at the server grain gets
you an answer that is either invented or too broad. A too-broad scope request travels upstream, where
it becomes the catalog's least-privilege problem and the marketplace's review defence.

### 6. Record the access terms — as read, not as designed

A capability that is declared and unreachable is not a capability you have. So record, beside the
capability, what the surface **states** about reaching it:

- **authorization** — the grant and protocol version the surface requires, including any mismatch it
  warns about between what the platform does and what the protocol mandates;
- **registration** — how a client is permitted to register, and which methods are *not* supported;
- **account posture** — the roles, credentials and product licenses assumed;
- **rate limits** — their grain (account? user? concurrent operations on one resource?) and what they
  are shared with.

Record that the surface **stated** these. Do not implement them — that is the connector's work, and
this is where the drift starts.

### 7. Hit an undeclared need — and refuse

The moment a need has no declared capability, **that is the moment.** It will not come again;
afterwards the shortcut is invisible.

- **Status it `not declared`.** Route the API-side question to `ZOOM_IMPLEMENTATION_ENDPOINT_MAP`,
  which owns exactly that decision.
- **The REST endpoint that would work is not a solution.** It succeeds — which is what makes it
  dangerous. APIs and MCP are **complementary, not interchangeable**: one is for deterministic,
  system-driven control where *the code decides*; the other lets an agent *choose when and how to call
  tools based on context*. Erase that distinction here and it is erased everywhere below, on a system
  whose tests all pass.

### 8. Status every need — honestly

| status | means | owner of the next move |
|---|---|---|
| **declared** | the surface declares a capability meeting this need, read on the recorded date | — |
| **not declared** | the surface was read; it declares nothing for this need | → the endpoint map (is there an API-side plan?) |
| **declared-but-unreachable** | listed, but the access terms put it out of reach for us — entitlement, plan, admin authorization, feature enablement, licensing — blocker named | → the account owner |
| **unread** | nobody has looked yet | → whoever reads it |

**`declared` never means "will work".** Licensing gates the capability, not the documentation: an
integration can be fully declared and still return nothing because a feature is disabled, the meeting
was not yours, or the user lacks a license. The precedent is explicit — you do not need an AI Companion
license to *create* an MCP app, but users need one to *use* it. **Buildable and usable are different
questions, and the docs answer only the first.**

That is why **`declared-but-unreachable` is its own status.** Re-reading the page will never resolve
it — file it under `not declared` and you send someone to read a documentation page forever.

**The unmet need stays in the record.** Deleting it removes the evidence of the gap, not the gap. A
record missing a need reads as a system with no such need, and the next reader cannot tell **"we read
the surface and it is not there"** from **"nobody looked"** — opposite facts, identical appearance.

### 9. Route by role — never by the label

**Ask what the thing DOES**, not what it is called:

| what it does | role | route to |
|---|---|---|
| exposes tools/resources over the protocol | **server** | *this identity* |
| discovers, invokes, interprets responses | client | → `ZOOM_MCP_CLIENT` |
| carries transport, mediates auth, holds the session | connector | → `ZOOM_MCP_CONNECTOR` |
| defines commands, workflows, user-facing packaging | plugin | → `ZOOM_MCP_PLUGIN` |
| plans which REST endpoint an action calls | — | → `ZOOM_IMPLEMENTATION_ENDPOINT_MAP` |
| tokens, secrets, grants | — | → secret management — **never this record** |
| account plan, license, admin authorization | — | → the account owner; status `declared-but-unreachable` |

**The label cannot be trusted** — the documentation says so itself: *component names are not consistent
across the industry; companies may refer to their plugins as connectors and vice-versa.* Zoom's own
catalogue proves it, listing a "Connector" and a "Plugin" side by side that are both consumer-side
integrations — neither of them this identity.

**The subtle one:** the components table says the server *"handles auth: **Sometimes**"*. Read that as
"the server owns auth" and you have absorbed the connector in one step. **The server may state the
terms; the connector performs them.**

Not yours → record it, route it, **leave it where it belongs**. Four other files state this same
boundary from their own sides; crossing it from here breaks all four at once.

### 10. Date every entry; state the rule on the record

Stamp **each entry** with the date it was read — never one date on the document. Entries are read at
different times, and a single document date makes this morning's reading and last quarter's look
equally current. That flattening destroys exactly the information the reader needs, **while reading as
precision**.

State the re-verification rule **on the record itself**: MCP server capabilities and access constraints
must be re-verified against current Zoom MCP documentation before production reliance. The rule belongs
on the artifact because the artifact is what gets read six months later, by someone with no reason to
suspect it.

### 11. Hand it down — and stop

Publish the reading to the layers built against it: the connector, the client, the plugin. Then stop.

Do not connect, authenticate, invoke a tool, hold a session, or package a command. The drift is gradual
and reasonable at every step — the reading gains an example call, the example gains a token, the token
needs refreshing — and then the record is a client with a table at the top, carrying responsibilities
that four other identities disclaim from their own sides.

> If it authenticates, transports, invokes, or packages, it is not this artifact any more.

## The snapshot rule

What the server **IS** — the Zoom-owned declaring surface, its four kinds, the verify-before-relying
discipline — does not change when Zoom ships a tool. What it **HOLDS** changes constantly.

So: tool names, endpoints, hosts, transport modes, scope strings, product-area lists and rate-limit
tiers are **entities**, true as of a reading. Never write one into the definition. The pressure to be
concrete is highest exactly when you have just read a real page and know real names — and a definition
carrying today's catalog is wrong the first time Zoom ships a tool, with **nothing about it looking
wrong.**

## The order is binding

1. **Provenance** first, per value — an unchecked value poisons every later step and no later step
   detects it.
2. **Direction** before reading a page, not after.
3. **Four kinds** and **tool grain** before an entry is called filled.
4. **Role** before touching anything.
5. **Refuse the REST substitution** at the moment the gap appears — the only moment it is visible.
6. **Reachability** before any `declared` is accepted.
7. **Snapshot rule** and **date per entry** as the record is written.
8. **Stays-a-reading** continuously — it is a drift, not an event.

Steps 1 and 5 are load-bearing. Everything else is recoverable by re-reading; those two fail
**silently and permanently** — a remembered value is indistinguishable from a checked one, and a REST
call wearing an MCP name is indistinguishable from a capability, both to every layer below.

## Completion

The reading is done — *for now, which is the only way it is ever done* — when:

- every need from the chain has its own entry, attributed to the identity that requires it;
- every entry carries all four declaration kinds, filled or explicitly empty;
- every filled value carries what was opened and when;
- scopes were asked at the tool grain, and none was invented or widened;
- the declared access terms are recorded as read, not designed;
- every need carries a status a stranger can act on, and `declared` is not read as "will work";
- the not-declared and unreachable entries are present, counted, and routed to their owners;
- each entry carries its own date and the record carries the re-verification rule on its face;
- no tool name, endpoint or scope string has been promoted into the identity;
- nothing in the record connects, authenticates, invokes or packages.

## What this skill never does

- Never builds, configures or operates the server. **Zoom owns it; this skill reads it.**
- Never connects, authenticates, transports or holds a session (`ZOOM_MCP_CONNECTOR`); never invokes a
  tool or interprets a response (`ZOOM_MCP_CLIENT`); never defines a command, workflow or user-facing
  packaging (`ZOOM_MCP_PLUGIN`); never plans a REST endpoint or its contract
  (`ZOOM_IMPLEMENTATION_ENDPOINT_MAP`); never holds a token, client secret or grant (secret
  management).
- Never decides what the system should need — the need list is read off the chain, not invented here.
- **Never asserts a tool catalog.** The identity's own boundary: it does not define the current Zoom
  MCP tool catalog, runtime server configuration, or credentials. A record that says which tools it
  read, and when, is correct; a definition carrying a tool list is a fabrication wearing the surface's
  form.
- **Never claims a declared capability will work.** It claims the surface declared this, on this date —
  a smaller claim, honestly made.
- Never confuses the two directions. If we are discovering someone else's declaration, this is not the
  identity in play, whatever the logo says.

## Derivation

This skill is the terminus of a chain, not a file written from memory. It was generated last, from the
method, after every upstream stage was read and written in order:

- `→ definesGoal` →
  `_identity/ZOOM_MCP_SERVER.md`
  — the Zoom-owned surface that DECLARES what an MCP-capable client may do; the declaring side of the
  protocol relationship.
- `→ requiresTask` →
  `_goal/zoom_mcp_server_goal.md`
  — relate to the surface as something read and bounded by, never remembered or reimplemented (G1–G7).
- `→ requiresKnowledge` →
  `_task/zoom_mcp_server_task.md`
  — state the needs, read the declaration, cover four kinds, record the terms, status honestly, route
  by role, date, hand down and stop.
- `→ appliedThrough` →
  `_knowledge/zoom_mcp_server_knowledge.md`
  — the four roles and the naming confusion; what a Zoom MCP surface looks like when read; the access
  constraints; declared ≠ usable; the boundary held from five sides; APIs vs. MCP; the direction trap;
  why the record rots invisibly.
- `→ developsSkill` →
  `_method/zoom_mcp_server_method.md`
  — the ten tests (T1–T10) and their binding order.
- `→ developsSkill` → **this skill** (the terminus; no outgoing chain edge).

Chain source:
`_input/_document/zoom_identity_05_zoom_mcp_server_2026_06_30.md`
(`## Identity` L6-L9, `## Official Sources` L10-L15, `## Collected Facts` L16-L21, `## Relevance`
L22-L27, `## Boundary` L28-L30). Entity source, read as dated ENTITIES and never as this identity's
content: `_input/_document/zoom_mcp_and_docs_2026_06_21.md`.
