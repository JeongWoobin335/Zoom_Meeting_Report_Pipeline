---
name: ZOOM_APP_MARKETPLACE
description: "Bring a Zoom app to a state where it can be judged - decide the distribution posture as a dated decision rather than a default, gather the four surfaces review examines (scopes+reasons, behavior, test instructions, privacy/user-facing explanations) as claims, reconcile each against observed evidence rather than recollection, route every mismatch back to the layer that owns it instead of patching it here, write a participant-facing disclosure for every meeting-content access alongside the reviewer-facing justification, and record the verdict Zoom renders rather than predicting it. Use whenever a Zoom app must be made review-ready, submitted, or published; when a review objection cites overbroad scopes, missing justification, unclear test instructions or inconsistent behavior; when deciding whether marketplace review applies at all; or when distribution state must be tracked. Refuses the neighbours' work: does not create or configure the app, derive or widen scopes, call endpoints, author security policy, maintain the listing inventory, or claim an approval Zoom has not rendered."
---

# ZOOM_APP_MARKETPLACE

The terminal capability of the `ZOOM_APP_MARKETPLACE` derivation chain: **assemble the app's
review-defence — posture, claims, evidence, reconciliation, routing — and leave a record a stranger
could check, without ever repairing another layer's defect or claiming a verdict that has not been
rendered.**

This is a gate **controlled by someone else**. Every defect it catches was created upstream and is
discovered here, at the point where correction costs most and is no longer on your schedule. So the
value of the skill is not passing review — it is **pulling the discovery earlier**, and refusing the
two shortcuts that make the discovery worthless.

## When to use

- An app must be made review-ready, submitted, or published — or you must decide whether review applies.
- A review objection cites overbroad scopes, missing justification, unclear test instructions, or
  inconsistent behavior.
- Meeting content, recordings, transcripts, or realtime media are accessed and the access must be
  justified to a reviewer and explained to a participant.
- Distribution state must be tracked, or someone is about to act on an approval nobody has received.

## The two refusals that carry the skill

Everything below is procedure. These two are the skill:

> **1. Never author a scope's justification here.** A reason written by the layer being reviewed, at
> the time of review, to clear the review, is not a reason. Re-derive at `ZOOM_APP_SCOPE_CATALOG`.
>
> **2. Never claim a verdict Zoom has not rendered.** "Submitted, no verdict yet" is a complete state.
> "Expected to pass" is not a state.

Refusal 1 fails at 5pm the day before submission, where patching takes ten minutes and re-deriving
takes two days. Refusal 2 fails whenever someone downstream needs an answer now. **Both pressures run
in one direction, always.**

## Procedure

### 1. Decide the posture — or discover you never did

Ask: **"Who decided this, and when? Name them and show me the date."**

| answer | reading |
|---|---|
| a person and a date | decided — proceed, held to that standard |
| "it's internal" / "we've always been internal" | **defaulted** — the failure is already in progress |

The trigger is **distribution beyond private/internal use** — not revenue, not scale.

| posture | review gate | app-management + security expectations |
|---|---|---|
| private / internal-only | may not apply | **still apply** |
| distributed beyond internal use | applies; readiness is **core project work** | apply |

**The gate is conditional; the expectations are not.** So whenever "we're internal-only" is offered as
a reason to skip something, ask: **"is the thing being skipped the GATE, or the EXPECTATION?"** Skipping
the second because the first does not apply is deferral, and deferral re-enters at the moment
distribution becomes necessary with none of the work done.

The posture is step 1 because it is the only step that **changes what the rest of the work is**.

### 2. Inventory the four examined surfaces — as claims, before checking any

Review examines: **scopes, app behavior, test instructions, privacy/security information, and
user-facing explanations.** The named causes of review problems are: **overbroad scopes, missing
justifications, unclear testing instructions, inconsistent app behavior.**

That is the same list read twice — as what is looked at, and as what goes wrong:

| # | surface | its named failure | owner |
|---:|---|---|---|
| 1 | scopes | overbroad scopes | `ZOOM_APP_SCOPE_CATALOG` derives; you collect |
| 2 | justification per scope | missing justifications | derived there; **held to account here** |
| 3 | app behavior | inconsistent app behavior | implementation |
| 4 | test instructions | unclear testing instructions | **yours** |
| 5 | privacy/security + user-facing explanation | the amplifier (step 5) | policy + **your disclosure** |

**The failure list is published in advance.** That is what makes readiness derivable rather than a
matter of waiting to be told — you can clear all four before submitting. A team surprised by one of
these was not surprised by Zoom; it was surprised by its own packet.

Collect all four **before** checking any. A surface checked while still being assembled is checked
against a moving claim.

### 3. Test every reason — cheaply first, then with a stranger

**First, the circularity test.** Delete the scope name from the sentence. Does it still say something?

| reason | with the term deleted | verdict |
|---|---|---|
| "`meeting:read:summary` is requested because the app reads meeting summaries" | restates the deleted term | **circular** |
| "`cloud_recording:read:meeting_transcript` because the report attributes each claim to evidence in the completed meeting" | a claim about the *system* | **survives** |

A reason must be in the **report system's** terms. The scope's own documentation is never a reason; it
is the thing being justified.

**Then, the stranger test** — the only real judge, because *you cannot evaluate your own
justification*: you supply the missing context unconsciously, and re-reading more carefully cannot find
a gap that is invisible by construction.

> **Hand the reason to someone with no build context. Ask them to say back what the app does and why it
> needs that term. Watch. Do not help.**

| what happens | reading |
|---|---|
| they say it back | survives |
| they ask one question | **that question is the gap** — the reviewer will ask it too |
| you start explaining | **already failed** — the reviewer gets no explanation |

**"Do not help" is the entire test.** The instinct to bridge the gap in conversation is exactly what
makes the packet unreviewable — the bridge is not in the packet. No stranger available? Read only the
packet, aloud, answering only from it; the moment you reach for something not on the page, that is the
gap.

Run circularity first — never spend a stranger on a reason that fails a ten-second check.

**A term with no reason is a finding, not a task.** It goes to step 6.

### 4. Reconcile claim against behavior — by observation

Ask: **"Did someone watch it do this, this version — or does someone remember it doing this?"**

Only the first is evidence. Inconsistent behavior is the named failure that is invisible from inside:
the builders confirm their own expectations and nobody lies, and the packet and the app drift apart
anyway. **Consistency is not a property either artifact has alone** — it exists only in the comparison,
so the comparison must be performed, against the version being submitted. "It did that last sprint" is
recollection about a different app.

Then run the **stranger test on the test instructions** — hand them over, watch, do not help. A test
that works only with unstated knowledge has already failed the reviewer who will run it.

### 5. Write the disclosure — a second artifact, not the same one

An app touching **meeting content, recordings, transcripts, or realtime media** needs *especially
clear* justifications **and** user-facing disclosures. For a meeting-report system all four are in play
at once, and all four touch content whose subjects **did not install the app**.

Ask of each piece of text: **"who is this for — the reviewer, or the person whose meeting it is?"**

| | scope justification | user-facing disclosure |
|---|---|---|
| audience | the **reviewer** | the **meeting participant** |
| language | the system's features | the person's meeting |
| example | "`cloud_recording:read:meeting_transcript` — the report needs the completed meeting's transcript to attribute each claim to evidence" | "This app reads the recording and transcript of meetings it is added to, to write a summary report. It does not listen when it is not in a meeting." |

**Then check both boxes are non-empty.** The characteristic failure is writing one excellent artifact
and believing it discharged both duties. It cannot — different audience, different success test.

**Disclosure smell test:** if it contains a scope string, an API name, or the word "endpoint", it is not
a disclosure yet. Say what is taken from their meeting, what it becomes, and what is **not** taken.

### 6. Route every finding — repair only what you own

Before fixing anything, ask: **"does this layer OWN this?"**

| finding | route |
|---|---|
| test instructions unclear | **fix here** — the test is this layer's output |
| distribution state unrecorded | **fix here** |
| disclosure missing | **write it here**; the policy it reflects is not yours to invent |
| scope has no reason / overbroad / circular | → `ZOOM_APP_SCOPE_CATALOG` — **re-derive there** |
| behavior ≠ claim | → implementation, or the claim; fix the wrong one at its layer, re-reconcile |
| app misconfigured (type, redirect URL, allow list) | → `ZOOM_BUILD_PLATFORM` |
| token/secret value | → `INTEGRATION_SECRET_MANAGEMENT` |
| endpoint contract | → `ZOOM_IMPLEMENTATION_ENDPOINT_MAP` |

This is where refusal 1 lives, and it needs to be a question rather than a principle **because the
pressure is real and always one-directional**. The question survives 5pm; a principle does not.

The worse sibling of authoring a reason here is **widening a scope to smooth the submission** — killing
least privilege at the exact moment it was about to be checked.

### 7. Record state as its own fact

Ask: **"where did this come from — Zoom's surface, or the repository?"**

Distribution state — private / internal / submitted / published, with a date — is a fact about the app
**on Zoom's surface**, separate from the implementation, moving on its own clock. A shipped
implementation is not a published app. State read off the surface is a fact; state inferred from a
deploy is a guess wearing a fact's clothes.

### 8. Submit, wait, record — never predict

If the posture says distributed: submit, then **wait**. Record what Zoom returns, as Zoom returned it.

| state | permitted |
|---|---|
| "submitted 2026-07-02, no verdict yet" | **yes** |
| "approved 2026-07-09 (verdict recorded)" | **yes** |
| "expected to pass" / "basically approved" / "approved pending formality" | **no** |

Until a verdict exists the standing is *submitted* — never approved, and **no downstream work proceeds
as though the verdict were in**. This is the one failure no downstream layer can correct: it has
already told everyone a falsehood about the app's standing. **A blank verdict field is not an
incomplete record — it is the correct record.**

## The snapshot rule

Ask of anything drawn from a marketplace listing dump: **"is this the surface, or a photograph of the
surface?"** The 2026-06-21 category snapshot and its listings are **entities** — evidence of the
shape, never the authority on the current state. Check live anything a decision rests on. And the
corollary: **this layer holds the category, not the instances.** A file here that starts listing apps
has become the snapshot.

## The order is binding

1 → 2 → 3 → 4 → 5 → 6 → 7 → 8, with step 6's question **held open from step 2 onward**. The posture
first, because it sets the standard everything else is held to. All four surfaces inventoried before
any is checked, or you check a moving claim. Circularity before the stranger, because one is free.
Reconciliation before routing, because routing needs a finding. And the verdict last — and again at
every downstream handoff.

**Step 6 is what keeps the order honest.** Without it every finding is repairable in place, and the
layer quietly becomes the thing it was supposed to check.

## Completion

Complete when the posture is a decision with a name and a date; every requested scope carries a reason
that survives the delete-the-term test and a stranger, and no term is present that no reason reaches;
claimed and actual behavior have been compared by observation, against the submitted version; a
stranger has run the test instructions unaided; every meeting-content, recording, transcript and
realtime-media access has a participant-facing disclosure carrying no API vocabulary, alongside its
reviewer-facing justification; every mismatch is recorded with the layer it went to and its resolution;
distribution state is read off the surface with a date; and the verdict is recorded **or explicitly
absent** — such that a stranger confirms all of it **from the record alone, without re-doing the work.**

## What this skill never does

Create or configure the app (`ZOOM_BUILD_PLATFORM`); derive, select, justify or widen scopes
(`ZOOM_APP_SCOPE_CATALOG` — it produces the reason, this skill is where the reason is judged); call an
endpoint or subscribe an event (`ZOOM_IMPLEMENTATION_ENDPOINT_MAP` and the collection identities); hold
or rotate a token (`INTEGRATION_SECRET_MANAGEMENT`); author the security/consent policy (review
*examines* it); maintain a marketplace listing inventory; or **create a listing, a review packet, a
policy decision, or an approval claim.** Zoom approves; this skill prepares.

## Derivation

Derivation path back to the identity — each stage READ and the next DERIVED from it, never written
from memory, no stage skipped:

- `_identity/ZOOM_APP_MARKETPLACE.md` — the concept this
  skill serves: the Zoom-controlled app management, review, distribution and listing surface, and the
  readiness it demands
- `→ definesGoal` →
  `_goal/zoom_app_marketplace_goal.md` — have the app be
  defensible to a reviewer before submission, and keep the distribution posture an explicit decision
- `→ requiresTask` →
  `_task/zoom_app_marketplace_task.md` — assemble the
  review-defence: posture, claims, evidence, reconciliation, routing, state, verdict
- `→ requiresKnowledge` →
  `_knowledge/zoom_app_marketplace_knowledge.md`
  — the gate trigger and the conditional/unconditional asymmetry; the four examined surfaces and their
  named failures; what a surviving reason contains; why meeting content raises the bar; the mutual
  layer-ownership map; state as its own fact; the verdict as Zoom's; the snapshot as a dated entity
- `→ appliedThrough` →
  `_method/zoom_app_marketplace_method.md` — the posture
  test, the stranger test, the circularity test, the two-audience test, the observation rule, the
  routing cut, the state rule, the verdict rule, the snapshot rule
- `→ developsSkill` → **this skill** (the terminus; no outgoing chain edge)

Chain source: `_input/_document/zoom_identity_04_zoom_app_marketplace_2026_06_30.md`
(`## Identity` L6-L9; `## Collected Facts` L19-L25).
