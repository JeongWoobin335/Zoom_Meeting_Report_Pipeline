---
name: ZOOM_APP_SCOPE_CATALOG
description: "Hold a Zoom app to exactly the permissions its declared features require - close the feature list before opening the catalog, derive each scope downward from a concrete capability need (never upward by browsing the 760-term catalog), narrow it on all four axes of category:action:resource[:admin] until an axis move would break the feature, attach a three-part reason (feature reached, need, reviewer test) to every survivor, revalidate each term against the live vocabulary rather than a dated snapshot, and adversarially sweep out every term no feature reached. Use whenever Zoom scopes must be chosen, justified, reduced, migrated classic-to-granular, or defended at app review - and when an authorization failure or an overbroad-scope review objection needs tracing back to a derivation. Refuses the neighbours' work: does not create or configure the app, submit or answer a review packet, call an endpoint, hold or rotate a token, or maintain a scope inventory."
---

# ZOOM_APP_SCOPE_CATALOG

The terminal capability of the `ZOOM_APP_SCOPE_CATALOG` derivation chain: **walk each declared feature
down to its minimal justified scope set, leaving a checkable record at each step, and refuse every term
no feature reached.**

This governs what the app may do at all. Its failures are asymmetric — and the expensive direction is
the comfortable one. Requesting **too much** is rejected at review (where rebuilding costs most) and
over-permissioned against real meeting content until then. Requesting **too little** fails at call
time: loud, cheap, fixed in an afternoon. Everything below is built around that asymmetry.

## When to use

- Scopes must be chosen, reduced, justified, or migrated (classic → granular) for a Zoom app.
- Before any API capability is exercised downstream — scopes are what the app is permitted to do.
- When a review objection cites overbroad scopes or missing justification, or an authorization failure
  needs tracing back to which feature was supposed to reach that term.

## The unit of work is one FEATURE, not one scope

Everything here follows from this. The feature is the input; the scope is the output. Work organized by
scope has already inverted the derivation.

## Procedure

### 1. Close the feature list before you open the catalog

State each capability the system actually performs, **as a need, not as a scope**: "the report needs
the transcript of a completed meeting," not "we need `cloud_recording:read:meeting_transcript`."

**Then close the list.** This ordering is the whole skill. Open the catalog first and it writes your
requirements — a feature you thought of *because you saw the scope* is not a declared feature.

### 2. Map each feature to its surface and capability

One row per feature: which Zoom surface, and what capability it needs — meeting read, recording read,
transcript read, RTMS media access, webhook event, user/account administration.

No feature may skip this row. A term derived without one has no reason available at step 4, and step 6
will sweep it.

### 3. Derive candidates, then narrow on all four axes

Scope keys are structured — `category:action:resource[:admin]` — and **each position is an independent
narrowing axis.** That independence is why narrowing is derivable rather than a matter of taste, and
why one axis being tight tells you nothing about the others.

Walk the axes **in this order**, and stop only when no axis moves:

| # | axis | the move |
|---:|---|---|
| 1 | `:admin` | drop unless account-wide operation is genuinely required (user-installed app → non-admin) |
| 2 | `action` | prefer `read`; drop `write`/`update`/`delete` unless the implementation actually requires them |
| 3 | `resource` | prefer the specific resource over a broader sibling |
| 4 | `category` | confirm it is the family the feature touches — a recording read is not a `meeting` term |

**Admin first** — widest blast radius per character, and the easiest to inherit unnoticed. **Category
last** — a category error surfaces as "none of these resources fit", which means go back to step 2, not
widen.

**The stop rule:** narrow until an axis move would **break the feature**, then step back one. That
break is your evidence of the minimum. A term narrowed until it *felt* small is not minimal.

### 4. Attach the three-part reason — or the term does not survive

Say it, filling every blank:

> **"`<term>` is requested because `<feature>` needs `<access>` in order to `<collect content / generate
> the report>`, and a reviewer can test it by `<test>`."**

An empty blank diagnoses itself:

| empty | meaning | action |
|---|---|---|
| `<feature>` | nothing reached this term | it is not yours — step 6 sweeps it |
| `<access>` / `<in order to>` | you can name a feature but not the need | re-derive from step 2 |
| `<test>` | may be correct, but not review-ready | write the test, or drop it |

**Never fill a blank with the scope's own documentation.** "`meeting:read:summary` is requested because
the app reads meeting summaries" is the scope name in a circle. State the need in the *report system's*
terms.

Overbroad scopes, missing justifications and unclear testing instructions are each named causes of
review rejection. A term listed with only its name has none of the three parts — it fails wide **even
when the term is correct**.

### 5. State the granularity position; revalidate every term live

**Granular vs classic is stated, never inherited.** Granular scopes select more precisely — which is
what makes least-privilege achievable at all. If migrating, two things move: **token scope values** and
**review expectations**. Check both; code that inspects granted scopes is migration-sensitive.

**Every term from any snapshot is a hypothesis until confirmed live.** Snapshots make step 3 fast by
showing where to look; they are never the authority. Revalidate against the current official Zoom
scope documentation and the app build flow, and **record checked-against and checked-when per term**.

A revalidation you cannot date is one you did not do — and this is the failure that *looks like
success*: the derivation reads perfectly while the values are silently wrong or renamed.

### 6. Sweep adversarially — against your own set

> **For each term in the final set, name the feature that reached it. Not one that could use it — the
> one that reached it, in step 2.**

Any term you have to *think* about is a finding: inherited from an earlier config, added while you were
on the screen anyway, left over from a cut feature, or "we'll probably need it".

**"We'll probably need it" is the most expensive sentence here** — it fails in the asymmetric
direction. Add the term when the feature actually arrives; that costs one loud call failure.

**Record the removal, don't just delete it**: the term, and the fact that no feature reached it. That
record is what makes the sweep checkable and stops the term being re-added next quarter by the same
reasoning.

Steps 1–5 can be done correctly on every term you looked at and still leave a term nothing reached.
The sweep is what makes the produced set *exactly* the derived set rather than a superset.

## The layer cut — held throughout, not swept at the end

| the thing | in this layer? |
|---|---|
| scope term, narrowing decision, reason, test instruction, live-check date | **yes** |
| token/secret value, granted-scope list on a token | **no** → `INTEGRATION_SECRET_MANAGEMENT` |
| endpoint path, method, pagination, retry contract | **no** → `ZOOM_IMPLEMENTATION_ENDPOINT_MAP` |
| listing copy, review packet, submission verdict | **no** → `ZOOM_APP_MARKETPLACE` |
| app type, redirect URL, allow list, the scope registration point itself | **no** → `ZOOM_BUILD_PLATFORM` |

**The test:** *am I saying which permission and why — or how the call is made, who approves it, where
the secret lives?* Only the first is this layer.

**The trap is adjacency.** The scope field sits on the same configuration screen as the app foundation,
and the justification written here is read verbatim by review. Adjacency on a screen — or being the
input to someone else's step — is not ownership of their concern. Apply the cut **while** deriving: a
token value excluded only at the end has already been written down.

## The order is binding

1 → 2 → 3 → 4 → 5 → 6, with the layer cut held across all six. The list closes before the catalog opens
(1 before 3), or the catalog writes the requirements. Capabilities are mapped before terms are narrowed
(2 before 3), or there is nothing to narrow *against*. Reasons attach to survivors (3 before 4), or you
justify terms you are about to drop — and then keep them because you justified them. Revalidation
checks the finished set (5 after 4), or it drifts you back into reading the catalog. The sweep is last,
and it is not optional.

## Completion

Complete when every scope traces to a declared feature that needs it; no scope is present that no
feature reached; each is the narrowest term the vocabulary offers for that need, narrowed until an axis
move would break it; each carries a reason a reviewer could read without asking, and a test; the
granularity position is stated; every term names when it was checked live; and the unreached set is
empty **and recorded as swept** — such that a reader confirms the set **from those records alone,
without re-doing the derivation**.

## What this skill never does

Create or configure the app (`ZOOM_BUILD_PLATFORM`); submit, defend or answer for a review packet
(`ZOOM_APP_MARKETPLACE`); call an endpoint or subscribe an event
(`ZOOM_IMPLEMENTATION_ENDPOINT_MAP` and the collection identities); hold, refresh or rotate a token
(`INTEGRATION_SECRET_MANAGEMENT`); or maintain a scope inventory — the list is dated the moment it is
written, and this layer holds the category, not the instances. The five refusals carry as much of the
skill's value as the six steps.

## Derivation

Derivation path back to the identity — each stage READ and the next DERIVED from it, never written
from memory, no stage skipped:

- `_identity/ZOOM_APP_SCOPE_CATALOG.md` — the concept this
  skill serves: the Zoom app permission vocabulary and its least-privilege derivation
- `→ definesGoal` →
  `_goal/zoom_app_scope_catalog_goal.md` — hold the app to
  exactly the permissions its declared features require, each derived downward, each carrying its
  reason, each revalidated live
- `→ requiresTask` →
  `_task/zoom_app_scope_catalog_task.md` — walk each
  declared feature down to its minimal justified scope set in dependency order, leaving a checkable
  record at each step, and refuse every term no feature reached
- `→ requiresKnowledge` →
  `_knowledge/zoom_app_scope_catalog_knowledge.md`
  — the four narrowing axes of the term structure; the capability families; granular-vs-classic; what a
  review-grade reason contains; why the snapshot cannot be the authority; the worked precedent set
- `→ appliedThrough` →
  `_method/zoom_app_scope_catalog_method.md` — the
  derivation-direction test, the four-axis narrowing pass, the reason test, the
  snapshot-is-a-hypothesis rule, the adversarial sweep, the layer cut
- `→ developsSkill` → **this skill** (the terminus; no outgoing chain edge)

Chain source: `_input/_document/zoom_identity_03_zoom_app_scope_catalog_2026_06_30.md`
(`## Identity` L6-L9; `## Collected Facts` L19-L27).
