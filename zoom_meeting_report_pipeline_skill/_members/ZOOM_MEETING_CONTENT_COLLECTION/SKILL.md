---
name: zoom_meeting_content_collection_skill
description: "Cross meeting content from Zoom's side to yours - establish the destination's demand backwards before touching a source, commit the one form and its five provenance slots while still arm-blind, record which of the two source arms delivered it BEFORE flattening destroys that evidence, quarantine the arms' asymmetry in the single step where it belongs, then prove the flattening from both sides (the arm must not leak into the meaning; it must not vanish from the record) and hand the result to the transcript artifact rather than to a report. Use whenever meeting content must be gathered from either a persisted recording or a live stream and arrive as one form that does not depend on which arm delivered it - and whenever a downstream evidence gap asks for re-collection and the answer depends on which arm it was."
---

# Zoom Meeting Content Collection

Collect meeting content across a boundary: **two source arms in, one form out, nothing lost in the
flattening** — and an answer, later, when something downstream asks for it again.

**Generated LAST**, from `_method/zoom_meeting_content_collection_method.md`,
as the terminus of a chain that begins at
`_identity/ZOOM_MEETING_CONTENT_COLLECTION.md`.
Every step below is the method's; nothing here is new.

## When to use

- Meeting content must be gathered from a persisted recording **or** a live stream, and downstream needs
  one form regardless of which.
- A downstream stage reports an evidence gap and asks for re-collection — and whether that request is
  even answerable depends on which arm it was.
- You are about to write a collector and the corpus offers you two conflicting state lists, an endpoint
  map that calls itself *"not a final contract"*, and a defining sentence that names five sources.

## The one rule that orders everything

> **The order in which things must be KNOWN is the reverse of the order in which they FLOW.**

Content flows *arm → collect → flatten → artifact*. Constraint flows *artifact → flatten → collect →
arm*. **So: establish backwards, perform forwards.** Beginning at the arm is not starting early — it is
reading the chain in the direction the requirements do not run.

## Procedure

### Phase I — establish, arm-blind

**1. Filter every document you are about to lean on: fixture or draft?** Cheapest test first.

   - **Does it say what it is?** `mvp_01`:
     *"not a final contract"*. `mvp_05`:
     *"not production code"*. `mvp_09`:
     *"**Suggested** Repository Structure"*. **Three of them declare themselves provisional in their own
     opening lines.**
   - **If it does not, does a second document disagree?** The collection states are written down twice,
     one day apart: **9 defined (12 named) vs 8 listed; 4 shared of 13; and the later list has no policy
     state.**
   - **Rename test.** Rename every state and every scope: *content still has to cross from either of two
     arms into one form.* Nothing moved. **What survives the rename is the identity; what does not is an
     entity.**

**2. Read the destination's demand — backwards.** The form is owed to `ZOOM_TRANSCRIPT_ARTIFACT` (16):
   *"the **stable** internal handoff format"*, *"input for AI judgment, **not the final report itself**"*,
   which *"should preserve source provenance and meeting linkage"*
   (identity_16).
   **Take that. Do NOT take its field list** — the fields are (16)'s and (17)'s to settle.

**3. Commit the form and the five slots. This step is IRREVERSIBLE.** *Normalized textual content*, plus
   **meeting reference · source type · collection time · consent reference · downstream artifact target**.

   > **Nothing after step 3 can repair step 3.** Leave the form open and the arm will supply one; it will
   > be plausible; the loss will be invisible. **A form that fits its source always looks correct.**

   Steps 1-3 must not know which arm will arrive. **The moment the arm is known, the form you commit is
   a form shaped by it.**

### Phase II — meet what varies

**4. Establish the arm and record `source type` NOW — before step 6.**

   Type it by **the two arms the chain gives** (a measured value of this run), **never** by the five
   names in the defining sentence. Of those five: two are arms; *transcripts* is fetched **inside** arm 1
   (*"Get a meeting transcript"* is filed under the **Cloud Recording API**, scope
   `cloud_recording:read:meeting_transcript`); *webhooks* is a **trigger**, by the same document's own
   next-but-one line; *meeting context* is two `ManualReview` records'. **A `source type` with five
   values would have three that cannot occur.**

   > Record it now because **step 6's success is what destroys the evidence.** After a correct
   > flattening the arm is, by design, unrecoverable from the content.

**5. Perform the arm's own act, on the arm's own terms — and quarantine the difference here.**

   | | arm 1 — ZOOM_CLOUD_RECORDING | arm 2 — ZOOM_REALTIME_MEDIA_STREAMS |
   |---|---|---|
   | the act | **wait, then fetch** | **take, or lose** |
   | its own words | *"sits still and can be asked again"* | *"offered once … there is nothing left to retrieve from. The meeting has ended."* |
   | silence means | **not yet** | **never — or nothing was there to say** |
   | retry | legal | **not a thing that exists** |

   Use each arm's **own sealed characterisation**, quoted — not your own. Do not choose the arm (that is
   upstream) and **do not rank them**: *premium* and *later* are dated build-order advice about two arms
   the sealed record calls **parallel alternatives**. A schedule is not a shape.

### Phase III — flatten and prove

**6. Flatten to the form committed at step 3** — not to a form derived from what arrived.

**7. The arm must not leak into the meaning.** *Can a reader of the **content** infer the arm?* → **NO.**

**8. The arm must not vanish from the record.** *Can a reader of the **provenance** infer the arm?* → **YES.**

   > **7 and 8 are one test with two halves, and running only one is worse than running neither** — each
   > is passed most easily by the other's failure. **Erase everything and 7 passes. Leak everything and 8
   > passes.** Neither failure raises an error; **both look like success.** Where effort is scarce it
   > goes to **8**, because 7's failure is repairable and 8's is permanent.

**9. Hand it to exactly one place** — the transcript artifact — *"rather than directly generating
   reports"*.

### Phase IV — the loop

**10. When a downstream evidence gap asks for re-collection, read `source type` and answer from it.**

   | recorded at step 4 | the answer |
   |---|---|
   | **arm 1** (persisted) | **possible.** The artifact sits still. Re-enter at step 4. |
   | **arm 2** (live) | **impossible.** The meeting has ended. And the gap **may be the truth** — that arm's own identity: *"a stream that delivers nothing for a modality has not failed; it may have nothing to deliver."* **Terminate the loop and report the gap as a gap.** |

   > **Step 10 is the whole reason step 4 exists**, and it is this skill's sharpest instance of its own
   > ordering rule: **the answer to a question asked at the end of the chain was fixed by a record taken
   > before the middle of it.** Omit step 4 as bookkeeping and you will meet the gap with no way to tell
   > *"we did not get it"* from *"it was never offered"* — and retry, forever, against a meeting that
   > ended.

## Worked instance — this run's corpus

| step | what it found |
|---|---|
| 1 | 3 documents self-labelled provisional; the state lists disagree **9 vs 8, 4 shared of 13**, later one has **no policy state** — **reported, not repaired** |
| 2 | one stable form, provenance-preserving; field list **declined** (16 not yet sealed) |
| 3 | form + 5 slots committed arm-blind |
| 4 | `source type` ∈ {arm 1, arm 2} — **two**, measured; **not** the defining sentence's five |
| 5 | wait-then-fetch **or** take-or-lose; neither ranked |
| 6-8 | one form; arm absent from meaning, present in provenance |
| 9 | → transcript artifact, not a report |
| 10 | answerable **only** on arm 1 |

## What this skill refuses

- **To enumerate the collection states.** They are ZOOM_COLLECTION_WORKFLOW_STATE_MACHINE's
  (12), and step 1's second test is the measurement of why. **Reported, not repaired**: this skill does
  not rule which list is right and does not invent the missing transition.
- **To decide consent.** Step 3 commits a slot for a *consent reference*; the noun is `reference`.
  `ZOOM_SECURITY_CONSENT_POLICY` is a `ManualReview` record that claims *"before collecting …
  recordings, transcripts, or live media"*
  (identity_13)
  **from its own side, first**.
- **To answer any `ManualReview` question** — the webhook receiver's boundary, the event subscription's
  two claimants, `ZOOM_MEETING_SDK`'s *"named-and-declined collection path"*, or meeting context's
  component-vs-identity (identity_09
  L27 already refuses this neighbourhood from its own side).
- **To generate a report.**
- **To fill a gap with a plausible guess.** Where the corpus is silent or self-contradicting, step 1
  calls it a draft and step 3 declines to commit to it.

## The two facts worth carrying out of this chain

**1. An enumeration is not a title deed.** This identity's defining sentence lists five things it gathers
   *from*; the chain gives it two arms. **The list is not wrong** — a boundary is named by saying what
   lies on the far side of it, so the list is a description of what the identity is NOT, written from the
   inside. **The word "from" is the fence.**

**2. Zoom has no opinion about this concept, and that is the correct shape.** Across five frozen
   2026-06-21 catalogs — **~340,000 characters**:
   scopes (24,798),
   scopes with descriptions (51,338),
   REST core (10,614 — 155 operations,
   103 paths, 16 tags), docs index (240,559),
   marketplace categories (12,137) —
   **the words *collection* and *gather* occur ZERO times**; the three hits for *collect* are a chat
   feedback button and a vendor's product name. Zoom offers recordings and streams. **Going and getting
   them, from either, and turning both into one form, is a thing this system does.** The `ZOOM_` prefix
   says what the content is about, not whose the concept is.

## Derivation

The full chain this skill terminates, back to the Identity — each file derived by reading the one before
it, this skill generated last:

- identity — `_identity/ZOOM_MEETING_CONTENT_COLLECTION.md`
- goal — `_goal/zoom_meeting_content_collection_goal.md`
- task — `_task/zoom_meeting_content_collection_task.md`
- knowledge — `_knowledge/zoom_meeting_content_collection_knowledge.md`
- method — `_method/zoom_meeting_content_collection_method.md`

Chain source (the admitted spans):

- `zoom_identity_15_zoom_meeting_content_collection_2026_06_30.md`
  — L6-L9 (`## Identity`) · L18-L24 (`## Collected Facts`) · L25-L29 (`## Relevance…`) · L31-L33 (`## Boundary`)

Dated entity sources (read as entities, never as this identity's content):

- `zoom_mvp_05_collection_workflow_2026_06_30.md` — the nine-of-twelve state table, the error classes, the job record, the two workflow sketches
- `zoom_mvp_09_implementation_gap_backlog_2026_07_01.md` — the eight "Core states", the suggested modules
- `zoom_mvp_01_mvp_endpoint_scope_map_2026_06_30.md` — the endpoint/scope candidates and the binding Freshness Rule
- `zoom_scopes_catalog_2026_06_21.md` · `zoom_scopes_catalog_with_desc_2026_06_21.md` · `zoom_rest_api_core_catalog_2026_06_21.md` · `zoom_docs_index_2026_06_21.md` · `zoom_marketplace_categories_2026_06_21.md` — the five frozen catalogs measured for fact 2

Neighbour notes (read for the boundaries the neighbours themselves state):

- `zoom_identity_10_zoom_cloud_recording_2026_06_30.md` — arm 1's own note
- `zoom_identity_11_zoom_realtime_media_streams_2026_06_30.md` — arm 2's own note
- `zoom_identity_16_zoom_transcript_artifact_2026_06_30.md` — the destination's own note (B16)
- `zoom_identity_13_zoom_security_consent_policy_2026_06_30.md` — a **`ManualReview`** record's own note
- `zoom_identity_09_zoom_meeting_system_2026_06_30.md` — a **`ManualReview`** record's own note

Predecessors' sealed identity files (read-only):

- `_identity/ZOOM_COLLECTION_WORKFLOW_STATE_MACHINE.md` (12)
- `_identity/ZOOM_CLOUD_RECORDING.md` (13)
- `_identity/ZOOM_REALTIME_MEDIA_STREAMS.md` (14)

Structure:

- Stage-3 `§ RelationEdgeTable` — B14 · B15 · B16 · F2 · R1
