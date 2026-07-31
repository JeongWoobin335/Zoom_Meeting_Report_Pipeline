---
name: ZOOM_MCP_CLIENT
description: "Settle claims about what this system can do over Zoom MCP - state what is actually being asserted, ground every 'we can call X' in a declaration read at the time of use (memory, docs, a previous run and your own account are NOT declarations), name which of the three live dependencies it leans on (availability, authentication, authorization - none of them yours) and what happens when that one says no, place components by DIRECTION rather than by the corpus's comparison table (which returns Yes/Sometimes/Sometimes for a client and therefore adjudicates nothing), classify every no as not-declared / not-authorized / not-authenticated / failed BEFORE any handler runs, hand the constraint upward intact, and date every concrete fact. Use when something claims a Zoom MCP tool is callable and nothing points at a declaration; when a tool list is about to be cached, pinned or hard-coded; when a component is described as an MCP 'client'; when a call comes back empty or refused and someone is about to catch it; when a constraint is about to be hidden from the layer above; or when an expired token makes refreshing it look like error handling. Refuses the neighbours' work: does not declare or curate the capability surface, does not mediate transport or auth, does not package workflows, does not store or refresh a token, does not choose endpoints or implement backends, and never asserts a Zoom MCP tool, host, scope or product name as current."
---

# ZOOM_MCP_CLIENT

The terminal capability of the `ZOOM_MCP_CLIENT` derivation chain: **settle what this system may
actually do over Zoom's MCP surface — and keep the client a client.**

A client is the **web browser** of the MCP stack — the corpus's own analogy, and the whole discipline in
one word. A browser owns no site, ships knowing no particular one, and is useful *because* the
capability is not its. The moment it hard-codes one site's structure it has stopped being a browser and
become that site's app.

This skill does not build a client. It performs the recurring act the chain identified: **taking one
claim about capability and establishing what actually grounds it** — because the failure this identity
exists to prevent is not a call that breaks, it is a client that **believes it knows what it is allowed
to do**.

## When to use

- Code, a prompt, a doc or a person says *"we can get the meeting summary"* — and **nothing points at a
  declaration that says so**.
- A **tool list** is about to be cached, pinned, hard-coded, or written into an interface.
- A component is proposed, adopted, or described as an **MCP "client"** — or as a plugin that looks
  like one.
- A call comes back **empty, refused, or unauthorized**, and someone is about to catch it.
- A **constraint** is about to be hidden from the layer above because it complicates the offer.
- An **auth step** is needed, or a token has expired, and refreshing it looks like error handling.
- An **endpoint choice** or a backend behaviour starts to feel like the client's business.
- A concrete fact — a tool name, a product, a transport mode, a registration rule — is written down.
- A boundary is questioned: *does this belong to the client, or to the plugin?*

## The three refusals that carry the skill

Everything else is procedure. These three are what the skill is for, and each refuses something that
looks like competence:

1. **Your own account is not a declaration.** Of the four things that impersonate one — memory,
   documentation, a previous run, and your own account — the last is the most dangerous **because it is
   true.** It is true for one tenant, with one plan, one license set, and the scopes you added yourself.
   Availability, authentication and authorization each resolve *per tenant*, and yours says yes to all
   three. That is precisely how a contingency gets compiled into an assumption, ships green, and fails
   for someone else — reported as a broken feature rather than a dependency nobody named.

2. **The table returns a tie — do not consult it.** The corpus's comparison table gives this role
   **User Facing: Yes · Handles Auth: Sometimes · Executes Workflows: Sometimes.** Two of three answers
   are "sometimes", and the one crisp answer is **shared with the plugin**. A test that nothing fails is
   not a test. This is where this skill **departs from `ZOOM_MCP_CONNECTOR`'s**, which could lean on
   that same table because a connector's row is three crisp answers. Inherit the connector's gate here
   and you will draw the client/plugin boundary with an instrument that says "sometimes".

3. **Feeling the failure is consumption; curing it is ownership.** This layer sends the request and
   receives the 401. The token lives about an hour, so any real session will watch a call fail for a
   reason it can see and could fix. Refreshing it "just to retry smoothly" is the precise moment the
   client stops being a client — it has taken the connector's mediation, the secret store's custody,
   and, because it decided to retry, a sliver of workflow's purpose. **Three boundaries, one
   convenience, and it looks like handling the error properly.**

## Procedure

### 1. State what is actually being asserted

Name the claim as one of: *a tool exists* · *a call will be authorized* · *a response means X* · *this
component is a client* · *this constraint can be dropped* · *this fact is current*.

State it as **"X is true, because Y."** If no Y arrives, that is your finding — carry `Y = nothing` into
step 2.

Answer from what is asserted, **not** from the confidence it was said with. *"Obviously we can fetch the
transcript"* is a tone, not a claim.

### 2. Ground it in a declaration — or record "ungrounded"

A capability is callable **only** because the server declared it, **read at the time of use**. Discovery
is a round-trip, not a property of the client.

Refuse the four impersonators **by name**:

| offered ground | verdict |
|---|---|
| **Memory** — "it's been there for months" | Not a declaration. A recalled fact is indistinguishable from a checked one |
| **Documentation** — a tool list off a docs page | Not a declaration. A dated snapshot; the corpus itself says the tool set must be verified against current documentation |
| **A previous run** — "discovery worked yesterday" | Not a declaration. Yesterday's answer was about yesterday's tenant |
| **Your own account** — "it works locally" | **Not a declaration — and the one that will fool you, because it is true.** See refusal 1 |

**"Ungrounded" is a finding you record, never a state you leave.**

Watch the shape this failure actually takes: it never arrives as "let's own the catalog". It arrives as
caching, then pinning, then hard-coding, then documenting the tool list as your API. **Every step looks
like optimization**, and at the end MCP's whole premise — use tools dynamically *without* custom
integrations — has been spent building the custom integration it existed to remove.

### 3. Name the live dependency, and its refusal path

Which one is this leaning on? Name exactly one, and say what happens when it refuses:

| lean | owner | how it refuses |
|---|---|---|
| **Availability** | `ZOOM_MCP_SERVER` / Zoom product, plan, license | the tool is **not declared** |
| **Authentication** | `ZOOM_MCP_CONNECTOR` mediates · `INTEGRATION_SECRET_MANAGEMENT` holds | **rejected as unauthenticated** |
| **Authorization** | the account's granted scopes | **refused as unauthorized** — it exists; you may not |

**None of the three is yours.** *"It works on my account"* is not a refusal path.

### 4. Place it by DIRECTION — and do not look at the table

One question:

> **Does this thing READ capability from a declaration it does not own — or does it COMPOSE declared
> capability into what a user is offered?**

- **Reads capability it does not own** → client. Ours.
- **Composes it into offers** → `ZOOM_MCP_PLUGIN`'s. *"Plugins define what users can do"*; a plugin
  *"adds functionality or workflows to an MCP client."* **The plugin is added to the client** — the
  client is the thing being added to. A chat interface is the client; `/zoom:summary` is the plugin's.

Ask this **before** you read the component's own page — read it first and its framing is already in.
And do not reach for the comparison table at all (refusal 2): it returns a tie.

The name is not an input either. The corpus warns *"companies may refer to their plugins as connectors
and vice-versa"* — and demonstrates it in its own docs, where a page titled *Zoom for Codex **Plugin***
and a page titled *Zoom for Claude **Connector*** describe substantially the same behaviour.

### 5. Name the owner — or record "unowned" as a finding

Ours if it is *what to call*, *what the answer means*, or *how to behave when capability is absent*.
Otherwise name the identity:

| the concern is… | owner |
|---|---|
| what Zoom declares — tools, resources, prompts, metadata | `ZOOM_MCP_SERVER` |
| transport, auth mediation, environment setup | `ZOOM_MCP_CONNECTOR` |
| commands, workflows, user-facing packaging | `ZOOM_MCP_PLUGIN` |
| which endpoint, under which contract | `ZOOM_IMPLEMENTATION_ENDPOINT_MAP` |
| storing, refreshing, rotating, auditing secrets | `INTEGRATION_SECRET_MANAGEMENT` |

**"Unowned" is a finding you record, never a state you leave.** Naming the owner is your **whole**
involvement — do not do their work while you are there.

One boundary is already settled and is not yours to reopen: the scope catalog does **not** govern this
role by a structural edge. That edge was manufactured upstream and **rejected** — a bare "governs" label
with no evidenced capability handoff. Authorization is a live **dependency** (step 3); it is not a
promoted relation.

### 6. Check the grain — all four, or none

When one act lands here, confirm the other three are here too: **invoke tools · read resources · use
prompts · interpret metadata.** They are one act at four points on one path, all governed by the same
clause — *according to MCP conventions* — because all four read the same declaration.

If invocation is here and interpretation was left to the callers, **stop**. That is not a leaner client
— it is a **tool call whose meaning nobody owns**, and the caller (the model, or the plugin) must now
guess. **Interpretation is not a downstream courtesy; it is the half of consumption that makes the other
half safe.**

### 7. Classify the no — BEFORE any handler runs

Every non-success is one of four, and they are not the same:

| answer | means | is it an error? |
|---|---|---|
| **Not declared** | the surface does not expose it, here, now | **no** — you learned where the boundary is |
| **Not authorized** | it exists; this caller lacks the scope | **no** — you learned it is a permissions question |
| **Not authenticated** | the connection is not (or no longer) authenticated | **no** — you learned it is the mediation's |
| **Failed** | declared, authorized, authenticated — and it broke | **yes** — the only fault of the four |

**Classify first. Handle second.** This ordering is the whole test: a `catch` that runs first has already
erased the distinction, and nothing downstream can recover it. The information does not survive the
handler — it is destroyed by it.

Never convert a no into an empty list, a retry, or a plausible fallback. **Not authorized does not
improve by asking again.**

You are the **only** layer that sees both the declaration and the response. So you are the only one who
can tell **a tool that failed from a tool that was never offered.** If that distinction dies here, it
dies permanently.

### 8. Hand the constraint upward, intact

Whatever conditions the capability — a scope not granted, a product not licensed, a tool not declared —
goes to the packaging layer whole.

A plugin's job is to *present clear actions and constraints to the user*. **It can only present the
constraints you hand it.** Suppress one and you have not simplified the offer — you have made an honest
offer **structurally impossible** one layer up, and the user is told they can do something they cannot.

### 9. Custody: draw nothing, hold nothing, refresh nothing

The mediation puts the Bearer on the request. You do not.

You will be the one who sees the 401 — and that is exactly the trap (refusal 3). **Noticing expiry is
consumption; curing it is ownership.** Refresh, rotation, revocation and audit belong to
`INTEGRATION_SECRET_MANAGEMENT`, mediated by `ZOOM_MCP_CONNECTOR`.

Then show it: if you cannot demonstrate no credential was drawn or kept, this step has not passed.
Intentions do not count — the whole point is that this failure is invisible from outside.

### 10. Decides nothing beyond what to call

- Deciding **what to call** → yours.
- Deciding **which endpoint serves it** → the map's.
- Deciding **why**, or sequencing calls toward an outcome → workflow's and the plugin's.
- Deciding **what runs behind the tool** → the backend's.

Keep invocation semantics separate from endpoint mapping and backend implementation. That separation is
what keeps this role **substitutable** — the only property that makes *"swap the client"* a sentence
anyone can say.

### 11. Entities are not the role

About to write a tool name, a product name, an endpoint host, a transport mode, a registration rule, a
grant flow or a scope string into what the client **is**?

**Stop — you have left the identity.** Those are configured, perishable entities. They go in the record.
The consuming role goes in the definition. Writing a tool name into the definition is step 2's failure,
one file further in.

### 12. Date every concrete fact

Source it was read from, and the date it was read. **No exceptions** — including facts that "obviously
won't change."

Zoom owns these facts and changes them without telling you. An undated entry is not a fact, it is a
memory — and **an undated entry and a checked entry look identical on the page.** That is why this record
rots *invisibly*: it never degrades loudly, and every reader downstream treats a memory as a reading.
Dating is the only thing that tells them apart.

### 13. Record the settlement — then stop

Which claim · grounded in what declaration, read when · which dependency, and its refusal path · placed
by direction as whose · owner named · the specific no if there was one · read when.

A settlement no one can audit is an opinion. Then stop: you have settled a claim, not built a client.

## The order is binding

**1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 13.**

- **Assertion first** — every step consumes it; settle a claim nobody stated and every answer after is
  about something else.
- **Ground before dependency** — asking "which dependency?" of an ungrounded claim invents a lean for a
  belief that has none.
- **Dependency before placement** — a claim whose failure mode is unknown gets filed as safe.
- **Direction before owner** — ask "whose?" first and you get a negotiation; ask "does it read, or does
  it compose?" first and the owner is a lookup. And ask it **before you read anything**, table included.
- **Owner before the refusals (6–9)** — checking grain or custody on something that was never yours is
  rigour in the wrong file.
- **Grain before classify** — a split grain *causes* the handling failure: if interpretation went to the
  callers, nobody here can classify the no.
- **Classify before hand-up** — you cannot pass a constraint you never distinguished; run it backwards
  and the plugin receives "an error".
- **Classify before custody** — sharper, and the reason the order matters most: **the retry that steals
  the token is what a misclassified *not authenticated* looks like from the inside.** Classify first and
  the cure is obviously someone else's; handle first and it is obviously yours.
- **Custody before decides** — the credential failure compromises **every** identity; a decision
  compromises one. **Order the refusals by blast radius.**
- **Entities before dating** — dating a fact you already wrote into the definition just timestamps the
  error.
- **Record last** — run it earlier and it records intentions.

## Completion

A settlement is complete when the claim was stated as what it actually asserts; grounded in a
declaration read at the time of use or recorded as **ungrounded**; the live dependency named with its
refusal path; the placement made by **direction**, with the table and the label left unconsulted; an
owner named or "unowned" recorded; the four acts confirmed still held together; every no classified as
one of the four **before** any handler ran; the constraint confirmed handed upward intact; no credential
drawn, held or refreshed — and **shown** so; no endpoint chosen and no backend implemented; every
concrete fact written where entities live, carrying its source and read-date; and the whole settlement
recorded so a later reader can audit the boundary without asking you.

## What this skill never does

- **Never declares, curates or evaluates the capability surface** — what Zoom offers is
  `ZOOM_MCP_SERVER`'s reading. This skill settles claims **about** the declaration; it reads it, it
  never writes it.
- **Never defines the server tool catalog** — the identity's own boundary. Step 2 names the four
  impersonators of a catalog in order to refuse each; it supplies none.
- **Never configures transport, mediates authentication, or sets up an environment** —
  `ZOOM_MCP_CONNECTOR`'s. Name authentication as a dependency and stop.
- **Never stores, refreshes, rotates or audits a credential** — `INTEGRATION_SECRET_MANAGEMENT`'s,
  **even though you are the one who saw the 401.**
- **Never defines a command, workflow or user-facing packaging** — `ZOOM_MCP_PLUGIN`'s, *especially*
  when the component in front of you is called a client. Hand the constraint up; do not design the
  offer.
- **Never chooses an endpoint or a contract, and never implements what runs behind a tool** —
  `ZOOM_IMPLEMENTATION_ENDPOINT_MAP`'s and the backend identities'. Name them and stop.
- **Never implements an MCP client** — the identity's own boundary. This skill settles *claims about
  consumption*; it does not author the program that consumes.
- **Never asserts a Zoom MCP tool, host, transport mode, scope or product name as current** — every such
  fact in this vault's corpus is a **2026-06-21 snapshot**, and undated claims are forbidden outright.
- **Never promotes the scope-catalog governance edge that was rejected upstream** — a bare "governs"
  label with no evidenced capability handoff. Authorization is a dependency, not a relation.
- **Never re-decides an upstream verdict** — Stage 1's harvest (*"client role explicitly separated from
  the server"*), Stage 2's single-axis finding (*client-side consumer role*, one axis, unsplit) and
  Stage 3's order are givens that flow forward only.

## Derivation

This skill is the terminus of its chain, generated last, from the method — never written from memory:

`_identity/ZOOM_MCP_CLIENT.md`
→ `definesGoal` → `_goal/zoom_mcp_client_goal.md`
→ `requiresTask` → `_task/zoom_mcp_client_task.md`
→ `requiresKnowledge` → `_knowledge/zoom_mcp_client_knowledge.md`
→ `appliedThrough` → `_method/zoom_mcp_client_method.md`
→ `developsSkill` → **this skill**

Chain source (the identity's own note):
`_input/_document/zoom_identity_06_zoom_mcp_client_2026_06_30.md`

Entity source, read as dated ENTITIES and never as this identity's content:
`_input/_document/zoom_mcp_and_docs_2026_06_21.md`
