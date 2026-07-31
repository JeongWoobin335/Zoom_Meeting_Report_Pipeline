---
name: ZOOM_IMPLEMENTATION_ENDPOINT_MAP
description: "Build and maintain the action-to-endpoint map a Zoom integration is engineered against - enumerate the actions from the system's own chain before opening any catalog, open each row with every column present so the holes are visible, fill each value only from the official page in front of you and stamp it with that URL and today's date, carry the scopes the docs require without ever deriving or widening one, mark each row verified/candidate/unresolved/blocked so the map's gaps are readable rather than deleted, and version per row because a single document date is a lie that reads as precision. Use when planning which Zoom endpoints, events, scopes and payloads an implementation will call; when an existing endpoint map must be revalidated or is suspected stale; when a call needs a scope nobody derived; or when deciding between the post-meeting and RTMS collection paths. Refuses the neighbours' work: does not call, authenticate, retry or persist; does not derive or widen scopes; does not judge distribution readiness; does not hold credentials; and never claims a complete endpoint matrix or that any call will succeed."
---

# ZOOM_IMPLEMENTATION_ENDPOINT_MAP

The terminal capability of the `ZOOM_IMPLEMENTATION_ENDPOINT_MAP` derivation chain: **bind every
action the system intends to a real, currently-documented Zoom surface — and leave the map's age,
authority and holes readable off its own face, without ever making a call or spending another layer's
authority.**

This is **the last layer that can be wrong on paper.** Everything below is built against it: the MCP
server surface, the connector, the collection workflow. So its errors do not stay documentation
errors — they become code that calls something that is not there, discovered at the first real
request, in the layer least able to explain why.

## When to use

- Actions must be bound to Zoom endpoints, events, scopes and payloads before implementation starts.
- An endpoint map exists and must be revalidated, or is suspected stale.
- A call needs a scope nobody derived, or would "just work" with a broader one already held.
- Someone is choosing between the post-meeting cloud path and the RTMS live path.
- A row cannot be filled and someone is about to delete it.

## The two refusals that carry the skill

Everything below is procedure. These two are the skill:

> **1. Never fill a value you did not just read.** A path you recognize is not a path you checked.
> Recall is not a source — and the more familiar the API, the less the check feels necessary, which is
> exactly when it matters most.
>
> **2. Never add or widen a scope here.** If the doc requires a term the catalog has not derived, that
> is a finding to route, not a field to fill.

Refusal 1 fails **invisibly**: nothing about a remembered row looks different from a checked one.
Refusal 2 fails **while working**: the broader scope makes the call succeed, the row fills, the ticket
closes — and least privilege is now being decided by whoever writes endpoint rows. **Both pressures
run in one direction, always**, and the cost of both lands on someone else, later.

## Procedure

### 1. Enumerate the actions — with the catalog shut

List what the system must **do**, in the system's own words, read off the chain above: authenticate ·
discover a meeting · learn content is ready · poll as fallback · retrieve the recording manifest ·
retrieve transcript metadata · download the content · collect live media.

Attribute each action to the identity that requires it.

**Do not start from the endpoint list.** Starting from the catalog produces a map of what Zoom offers
— rows nobody asked for, and missing rows nobody notices. The action list answers to the chain; the
catalog answers to Zoom.

**One action per row, even under one tag.** Two actions are distinct when they **fail distinctly**:

| action | its distinct failure |
|---|---|
| authenticate | fails before everything, identically for everything |
| discover a meeting | fails on identity — wrong instance, wrong UUID encoding |
| learn content is ready | fails on delivery — duplicate, late, partial, missed |
| poll as fallback | fails on pagination and date range — the answer is a page, not a set |
| retrieve the manifest | fails on file-type assumptions |
| retrieve transcript metadata | fails on availability |
| download | fails on authorization shape — bearer vs. event download token |
| collect live media | fails on lifecycle and entitlement |

Merge any two and you hide a failure mode. They are separate because they break separately, not
because Zoom filed them apart.

### 2. Open every row as a grain with holes

Create each row with **all columns present and empty**: endpoint or event · required scopes · app type
· account context · payload shape and fields used · pagination · rate limits · error handling · output
artifact · official source URL · `freshness_checked_at` · verification status.

Write the empty row **before filling anything**. A row born as a path grows columns later — or ships
without them, invisibly. The empty row is a question you have written down; a bare path is a question
you have not.

### 3. Fill each value from the page in front of you

For each row, open the official documentation **now** and read out the values.

Then ask the provenance test, per value: **"What is the URL, and when did I open it?"** If you cannot
name both, the value is recall. Mark the row `candidate` and move on. Do not launder a memory into a
row by writing it confidently.

**Count your pages** — the grain spans documents, and this is how you know the row is really filled:

| column | the page that owns it |
|---|---|
| path, method, request/response fields, pagination | the API reference (Meetings / Cloud-Recording tags) |
| **required scopes** | the granular OAuth scopes page |
| event name, validation, signature, delivery rules | the webhooks docs |
| app type, account context, token grant | the app-type docs (e.g. Server-to-Server OAuth) |
| RTMS features, events, handshake | the RTMS docs |

**A row that cost one page is not a completed row** — it is a path with plausible-looking neighbours.
That is the natural output of a hurried check, which is why half a row is the default failure, not a
rare one.

**Family is not variant.** Record which variant this app will actually hold — user, admin, master —
or record that you do not yet know. A family alone reads filled and behaves unfilled. (Prefer
non-admin when the app is user-installed; but *that decision is the catalog's* — your row only has to
be precise enough to carry it.)

### 4. Fill the payload column properly — it is where the row's real knowledge lives

The payload is not detail. It carries the states the caller must treat as **normal**:

- **Availability is a payload fact.** Transcript metadata carries a downloadability flag and, when
  false, a restriction reason (deleted/trashed, unsupported, no transcript data, not ready). **False
  is a normal state to route on — retry, fallback, or blocked — not an error**, and the reason is
  evidence worth storing. A row that records only the path never warned anyone that the success case
  includes "no, and here is why".
- **Downloads have a credential shape.** A bearer token and a time-limited event download token are
  different things with different lifetimes; the download token is used inside the worker's window and
  not persisted beyond it.
- **Events are envelopes with rules.** Answer URL validation; verify the signature **before**
  processing; acknowledge fast and process asynchronously; store the raw envelope before normalizing;
  make handling idempotent on stable identifiers. **Duplicated, late and partial events are expected
  behaviour** — a row that omits this makes the layer below learn it in production.
- **Lists are pages**, over a date range.

### 5. Hit a scope gap — and refuse

The moment the doc names a scope the catalog has not derived, **that is the moment**. It will not come
again; afterwards the shortcut is invisible.

- Scope not derived → record the requirement, record the gap, route to `ZOOM_APP_SCOPE_CATALOG`.
- A broader scope you already hold would work → **that is not a solution.** It succeeds, which is what
  makes it dangerous. Take it and the catalog's derivation and the marketplace's justification both
  become fiction in the same instant, and neither layer knows it happened.

### 6. Route every finding — repair only what you own

You own **rows**. Name the owner before touching anything:

| the finding | owner |
|---|---|
| scope not derived; user/admin/master variant; anything about least privilege | → `ZOOM_APP_SCOPE_CATALOG` |
| the scope request is not defensible to a reviewer; distribution posture | → `ZOOM_APP_MARKETPLACE` |
| app type, redirect URLs, the app's configuration | → `ZOOM_BUILD_PLATFORM` |
| token values, client secret, webhook secret, download-token handling in code | → secret management — **never the map** |
| making the call, retrying, persisting | → `ZOOM_MCP_SERVER` and the collection identities |
| account plan, cloud-recording enablement, RTMS entitlement, admin role | → the account owner; surface as **blocked** |

Not yours → record it, route it, **leave it broken**. Leaving a known defect visible feels like
negligence and is the opposite: a defect repaired in the wrong layer is repaired *invisibly to the
layer that must defend it*.

### 7. Status every row — honestly

| status | means |
|---|---|
| **verified** | read from the current official doc on the recorded date |
| **candidate** | a plausible surface, not confirmed — a lead, and the map says so |
| **unresolved** | no surface found yet; columns empty, gap named |
| **blocked** | the surface exists but is unavailable to us — entitlement, plan, admin permission — blocker named |

**`verified` never means "will work".** Account plan, cloud-recording enablement, RTMS entitlement,
admin roles and actual scope grants can block a call **while the code is correct**. The map plans
against documentation; entitlement is not documentation. When asked "will this work?", the honest
answer is: *the plan matches the docs as of the date on the row; whether the account permits it is not
something a map can answer.*

That is why **blocked** is its own status. Re-reading the page will never resolve it — file it under
`unresolved` and you send someone to read a page forever.

**The unfilled row stays.** Deleting it removes the evidence of the gap, not the gap. A map missing a
row reads as a system with no such action, and the next reader cannot tell **"we checked and there is
nothing"** from **"nobody looked"** — opposite facts, identical appearance. Only the row preserves the
difference.

### 8. Version the map; date every row

Stamp the map with a version. Keep `freshness_checked_at` **per row** — rows are checked at different
times, and one document date makes this morning's row and June's copy look equally current. That
flattening is not a rounding error; it destroys exactly the information the reader needs, while
reading as precision.

State the freshness rule **on the map itself**: paths, scopes, event names and payloads must be
revalidated against the current docs before production implementation. The rule belongs on the
artifact because the artifact is what gets read six months later, by someone with no reason to suspect
it.

### 9. Hand it down — and stop

Publish to the layers built against it. Then stop.

Do not authenticate, call, retry, or persist a token. The drift is gradual and reasonable at every
step — a row gains a snippet, the snippet gains a retry, the retry needs a token — and then the map is
a client with a table at the top, carrying responsibilities its own boundary disclaims, and the layers
below are built against an implementation nobody reviewed as one.

> If it authenticates, requests, retries or persists, it is not this artifact any more.

## The parallel-paths rule

Post-meeting cloud collection and RTMS are **alternatives, not stages**. Post-meeting is the
recommended first path; RTMS is the later/premium path — and the difference is **kind**, not maturity:
one is a request, the other is a session with a lifecycle, an entitlement and live consent.

The ordering above refused a direction between the two collection sources as **ambiguous** — neither
feeds the other. Lay them out as phase 1 → phase 2 and you have asserted a relation that was
explicitly rejected, telling every layer below that finishing one leads to the other. It does not.

## The snapshot rule

The map's **shape** and its **discipline** are what this identity is. Every value — a path, a scope
string, an event name, a whole matrix dated to a day — is an **entity**, true as of a moment.

So never write a path into the definition of the map, and never mistake a dated matrix for the map's
content. The 155 REST operations and 16 tags catalogued in a snapshot are content this identity
*holds*, not what it *is*. Confuse the two and you have put a perishable fact into the one artifact
whose job is to explain why facts perish.

## The order is binding

1. **Provenance** first, per value — an unchecked value poisons everything downstream and no later
   step detects it.
2. **Count the pages** — one-page rows are incomplete whatever they look like.
3. **Refuse the scope** at the moment the gap appears — the only moment it is visible.
4. **Route** before touching.
5. **Status** — `verified` ≠ works; the empty row stays.
6. **Date per row; publish.**
7. **Stays-a-map** and **parallel-paths** continuously — both are drifts, not events.

Steps 1 and 3 are load-bearing. Everything else is recoverable by re-reading; those two fail
**silently and permanently**.

## Completion

The map is done — *for now, which is the only way it is ever done* — when:

- every action from the chain has its own row, attributed to the identity that requires it;
- every row carries all its columns, filled or explicitly empty;
- every filled value carries the URL it was read from and the date it was read;
- every scope is a term carried from the catalog, with every gap routed and none invented or widened;
- every row carries a status a stranger can act on, and `verified` is not read as "will work";
- the map carries a version, each row its own date, and the freshness rule on its face;
- the unresolved, candidate and blocked rows are present and counted;
- nothing in the map executes anything.

## What this skill never does

- Never calls an endpoint, subscribes an event, authenticates, retries, or persists anything.
- Never derives, selects, widens or narrows a scope (`ZOOM_APP_SCOPE_CATALOG`); never judges
  distribution readiness or answers a reviewer (`ZOOM_APP_MARKETPLACE`); never creates or configures
  the app (`ZOOM_BUILD_PLATFORM`); never holds a token, client secret, webhook secret or download
  token (secret management).
- Never decides what the system should do — the action list is read off the chain, not invented here.
- **Never claims a complete endpoint matrix.** The identity's own boundary: it defines the map shape
  and the source locations, and does not itself assert a complete matrix. A partially-filled map that
  says so is correct; a fully-filled map whose rows were never checked is a fabrication wearing the
  map's form.
- **Never claims a call will succeed.** It claims a row matches the documentation on a stated date —
  a smaller claim, honestly made.

## Derivation

This skill is the terminus of a chain, not a file written from memory. It was generated last, from the
method, after every upstream stage was read and written in order:

- `→ definesGoal` →
  `_identity/ZOOM_IMPLEMENTATION_ENDPOINT_MAP.md`
  — the planning artifact that maps actions to real Zoom surfaces; a mapping table is one grain.
- `→ requiresTask` →
  `_goal/zoom_implementation_endpoint_map_goal.md`
  — trace every action to a verified surface, or mark it visibly untraced (G1–G7).
- `→ requiresKnowledge` →
  `_task/zoom_implementation_endpoint_map_task.md`
  — enumerate, open the grain, fill from the doc, carry-and-route, status, version, hand down and stop.
- `→ appliedThrough` →
  `_knowledge/zoom_implementation_endpoint_map_knowledge.md`
  — the eight actions and their distinct failures; the column authorities; documented ≠ works; payload
  states; the layer-ownership map; why the artifact rots invisibly.
- `→ developsSkill` →
  `_method/zoom_implementation_endpoint_map_method.md`
  — the ten tests and their binding order.
- `→ developsSkill` → **this skill** (the terminus; no outgoing chain edge).

Chain source:
`_input/_document/zoom_identity_14_zoom_implementation_endpoint_map_2026_06_30.md`
(`## Identity` L6-L9, `## Official Sources` L10-L18, `## Collected Facts` L19-L24, `## Relevance`
L25-L30, `## Boundary` L31-L33).
