---
name: zoom_transcript_artifact
description: "Fix what a normalized meeting-content artifact must hold still, when its own schema says v1 and every party who would enforce its stability is downstream and unwritten - find the one field a written pointer names, keep its role and drop its string, record the origin the flattening destroyed, make the constraints visible without deciding any, stop where the document stopped, and admit the rest wearing its version number. Use when a handoff format must be settled between two moving ends and the temptation is to settle it by adopting the schema you were handed."
---

# ZOOM_TRANSCRIPT_ARTIFACT

**Generated LAST from `_method/zoom_transcript_artifact_method.md`**
— the method's ten tests, performed. A skill is the end of a chain, never a standalone file written from
memory.

## What this skill is for

A handoff format sits between two parties. When both parties' vocabularies are explicitly provisional —
the upstream names carry a *"must be revalidated … not a final contract"* freshness rule, the downstream
shape carries a `.v1` — **the format is asked to be the fixed point between two moving ends, and the only
written expression of it is version one.**

The naive move is to adopt the schema you were handed. **It is the wrong move, and the reason is not that
the schema is bad.** The schema is careful, checksummed, and — here — the extraction pipeline's own
answer to *"what is this identity made of?"*

> **This skill separates, inside a span that was handed over whole, the part that must not move from the
> part that is expected to.**

## The principle it runs on

> ### A promise needs two parties, and only one is present.
>
> Stability is not visible in the object. It is visible in **what holds a pointer to the object** — and
> every such party is downstream and unwritten. **So the only admissible evidence of what must not move
> is a mark the corpus made about ITSELF. Never a guess about what a future reader will want.**

And the move the whole thing turns on:

> **Admission locates; it does not endorse. Non-admission excludes content; it does not destroy
> testimony.** The proof that a field is load-bearing may live in a span given to nobody — **and what it
> proves is admissible, because proof is not property.**

---

## Phase 1 — Find the pointers (steps 1-3)

### Step 1 — For each candidate invariant, find the written pointer, or concede there is none

The gate. It runs before everything.

- **PASS** — a written reference to it exists somewhere in the corpus.
- **FAIL** — none exists. **Then it is not stable, and asserting it will not make it so.** There is no
  fact of the matter about whether an unpointed-at field changed.

**Expect this to be negative almost every time. That is the point, not a shortfall.**

### Step 2 — Reject any pointer the corpus did not write

The absent-party guard, and **this is where a plausible invariant dies.**

| admissible | inadmissible |
|---|---|
| a reference written in a source document | *"a future consumer will presumably need X"* |
| a mark the extraction made (a `+`, a unit edge) | *"a judgment step would obviously want Y"* |
| a noun the document chose | an inference about a node that does not exist |

**It is very easy to argue that a quality score must be stable because something downstream will
threshold on it. No such reader exists and no such pointer is written. Step 2 refuses it.**

### Step 3 — Ask what a rename would break, not how old the name is

**When both ends are dated, "is this dated?" returns TRUE for everything and discriminates nothing.**

Rename the thing and follow the pointers:

| rename | breaks | verdict |
|---|---|---|
| the artifact's identifier | **every downstream claim** | **the ROLE is the identity; the string is not** |
| its id prefix | nothing | entity all the way down |
| the schema version | nothing, if the id held | entity — **and it announces itself** |
| a field nothing references | nothing | entity |

**The cut is made where a pointer stops.**

## Phase 2 — Fix the invariants, in order (steps 4-6)

### Step 4 — Fix the role, drop the string

Establish **one** identifier, stable for the artifact's life, as what a reference means by *"this
artifact"*. Fix that it exists, is single, and is the thing pointed at. **Do not fix its literal form** —
step 3 says renaming it breaks nothing.

### Step 5 — Record the origin, because after a correct flattening it is the act's only survivor

Carry which meeting, which source surface, which arm, when.

**And here is the test that this is not bookkeeping — it runs from inside your own span.** If a field
records *which source this came from*, ask why it would exist at all if the content still told you.
**A field recording a fact the content already carries is redundant.** If it is not redundant, **that is
the measurement, taken from your side, that the upstream flattening really happened** — and that the
record is now the only survivor of it.

**Record dated names; depend on none.** Recording `cloud_recording:read:meeting_transcript` is safe —
nothing breaks if Zoom renames it, because nothing depends on the string. **That distinction is what
makes recording a provisional name admissible at all.**

### Step 6 — Make the constraints visible, and decide none

Carry a **linkage** to the rule in force and a **representation** of the restricted/redacted state.

**The grammar test.** If the object stores `"policy_version": "…v1"` rather than the policy, **the
document has told you the rule lives elsewhere and is being cited.** A rule stored as a version number is
a citation.

**And read the validation rules' grammar before enforcing them.** *"Restricted segments must not be sent
to judgment unless policy allows"* **binds the SENDER.** This artifact makes the constraint knowable and
**obeys nothing.** Where the policy is a `ManualReview` record, its question is a human's and stays one.

## Phase 3 — Stop, and admit the rest (steps 7-9)

### Step 7 — Stop where the document stopped

**Not deference — testimony.** When the author marks a boundary twice from the same hand — a heading that
says *"a new topic starts here"*, and, a few lines earlier, **an empty array that says "and its contents
are not mine to state"** — that is as good as a boundary gets.

**Do not fill the slot. Do not sketch it. Do not describe "roughly what one will be".**

**And accept the consequence:** if a citation is a two-hop pointer and hop 2's target is across the fence,
**hop 2 is not yours to guarantee.** Record the gap. Do not close it.

### Step 8 — Admit the versioned object, wearing its number

Everything else is admitted as the schema version's, recorded with its version, never as the identity's
content.

**And do not overcorrect.** The schema is not wrong. **It is dated, and it says so** — which is more
honesty than most objects offer. **It is still the only place the form is written down.**

### Step 9 — Report what the corpus left open; repair nothing

Where the document records its own unsettled questions, **record them and answer none.**

**Note their shape:** an open question **passes step 2** (the corpus wrote it) and **fails step 1**
(nothing points at its answer yet). **An open question is not an invariant. It is the absence of one,
honestly marked** — and a document that writes its holes down next to its object is telling you where its
line is.

## Phase 4 — Check yourself (step 10)

### Step 10 — Re-run step 1 over the finished artifact, and expect a very small number

**After phases 2-3 the artifact looks like a schema, and a schema invites the belief that all of it
matters.**

**If step 10 returns more than the pointers you found in phase 1, something was admitted on plausibility
rather than on a pointer — and step 2 is where it should have died.**

> **An identity can be one field wide and still hold a whole chain up. The smallness is the finding.**

---

## Worked instance — `ZOOM_TRANSCRIPT_ARTIFACT`, element 16 of this run

**The span the extraction handed over:**
`zoom_mvp_02_transcript_artifact_schema_2026_06_30.md`
`## Required Fields` **L38-L100** — 63 lines, `transcript_artifact.v1`, 28 keys across 8 nested groups —
admitted as this identity's **second source span**, alongside four lines of its own note
(`zoom_identity_16_…`
L6-L9).

**Step 1-2 (find the pointers, refuse the guesses).** The single written pointer into this artifact:

> **L140** — `{"evidence_ref_id": "ev_…", "artifact_id": "trn_…", "segment_ids": [...]}` — inside
> `## Evidence Reference Format`, **a unit admitted to NO identity in this run.**

**The evidence for the one invariant inside this identity's span sits in a span given to nobody.** Read
for what it proves; nothing taken from it.

**Step 3 (what breaks).** Every name here is dated — Zoom's by
`mvp_01`'s Freshness Rule
(*"must be revalidated … not a final contract"*), ours by `v1`. **The naive test reads flat.** The rename
test: `artifact_id` → every claim breaks. Everything else → nothing.

**Steps 4-6 (fix, in order).** The role of the name, fixed; `"trn_"` dropped. Origin recorded — and
`"source_type"` at **L49**, *in this identity's own span*, is the proof it is not bookkeeping: the field
would be redundant if the content still told you which arm delivered it. **It is not redundant.** Consent
carried as **linkage** (L21), redaction as **represented** (L28) — both nouns the document chose, and the
span keeps them by storing `security_consent_policy.v1` and `redaction_policy.v1`: **pointers, not
policies.**

**Step 7 (stop).** **L85** — `"segments": [],` — **empty**, four lines from the span's end.
`## Segment Model` begins at **L101** and is
TRANSCRIPT_SEGMENT_MODEL's
(17, **B17** `structures`). **The boundary between element 16 and element 17 runs through a single JSON
object and was drawn by the author before either identity was extracted.** Hop 2 of every citation is
across that fence and is recorded as a gap, not closed.

**Step 8-9.** The 28 keys admitted as `v1`'s. `## Open Decisions` (L160-L167, admitted to no identity)
records four unsettled questions — **two of them about this artifact's own span** (retention class at L95;
whether speaker names are stored, hashed or role-only). **Recorded. Unanswered.**

**Step 10 (re-run).**

| | count |
|---:|---|
| keys in the admitted span | **28 across 8 groups** |
| keys a written pointer names | **1** |

> **This artifact's identity is one field wide, and the whole citation chain rests on it.**

### The measurements this instance rests on

| measured | value |
|---|---|
| this identity's two admitted spans | **4 lines** (its own note, L6-L9) + **63 lines** (a versioned schema in another document, L38-L100) |
| units in the schema document | **10** — and **exactly 2** are cited by any harvested candidate: this identity's (`-06`) and element 17's (`-07`), **adjacent** |
| units feeding no identity at all | **8** — including the 7-state `## Artifact Lifecycle`, sitting **twelve lines above** this identity's span |
| harvested candidates carrying a `.v1` in their extraction row | **5 of 52** — and **4 are ordered identities** (SequenceOrder 16, 21, 23, 24). **This is the first** |
| *transcript* across the 5 frozen 2026-06-21 catalogs (~343,000 chars) | **72** — across **8 distinct scopes on 7 product surfaces** |
| *segment* / *diarization* / *redaction* across the same | **0 / 0 / 0** |

> **Zoom names this thing from seven directions at once and never once says what is inside one. The noun
> is Zoom's; the interior is ours. Both halves are dated, from opposite sides — and the crossing between
> them is the part that is not.**

## What this skill does not do

- **Does not define a segment.** The span stops at L100.
- **Does not shape an evidence reference.** L27 says *support* references; this makes them possible and
  formats none.
- **Does not adopt or re-decide the lifecycle.** Its seven states were **not admitted to this identity**,
  and the *neighbouring* state list was measured by sealed element 15 to drift **8 states in one day,
  losing a consent gate**.
- **Does not judge, summarize, conclude or deliver.** L22: *"inputs to AI judgment, not the final report
  itself."*
- **Does not decide consent or redaction.** L21's *linkage*; L28's *represented*.
- **Does not speak for a downstream reader.** Sixteen are unwritten.
- **Does not edit the corpus, and does not fill its holes with a plausible guess.**
- **Does not carry raw content.** L32: *"no actual transcript text, raw recordings, or AI-generated
  conclusions."*

## Derivation

**The chain this skill is the end of** — each stage read its predecessor's finalized file and derived the
next; this skill was generated **last**:

1. identity — `_identity/ZOOM_TRANSCRIPT_ARTIFACT.md`
2. goal — `_goal/zoom_transcript_artifact_goal.md`
3. task — `_task/zoom_transcript_artifact_task.md`
4. knowledge — `_knowledge/zoom_transcript_artifact_knowledge.md`
5. method — `_method/zoom_transcript_artifact_method.md`

**The chain's sources** (this identity's two admitted spans):

6. `zoom_identity_16_zoom_transcript_artifact_2026_06_30.md` — span 1, `## Identity` L6-L9
7. `zoom_mvp_02_transcript_artifact_schema_2026_06_30.md` — span 2, `## Required Fields` L38-L100; and read as EVIDENCE (never content) at `## Evidence Reference Format` L132-L149, `## Validation Rules` L150-L159, `## Open Decisions` L160-L167, `## Artifact Lifecycle` L26-L37

**Dated entity sources** (read for what they date, never adopted):

8. `zoom_mvp_01_mvp_endpoint_scope_map_2026_06_30.md` — the endpoint/scope rows and the binding Freshness Rule
9. `zoom_scopes_catalog_2026_06_21.md` — frozen catalog, measured
10. `zoom_scopes_catalog_with_desc_2026_06_21.md` — frozen catalog, measured
11. `zoom_rest_api_core_catalog_2026_06_21.md` — frozen catalog, measured
12. `zoom_docs_index_2026_06_21.md` — frozen catalog, measured
13. `zoom_marketplace_categories_2026_06_21.md` — frozen catalog, measured

**Neighbours' own notes** (read for the boundaries they state from their own side):

14. `zoom_identity_15_zoom_meeting_content_collection_2026_06_30.md` — the predecessor's note (L29 names this artifact as collection's one destination)
15. `zoom_identity_10_zoom_cloud_recording_2026_06_30.md` — arm 1's note
16. `zoom_identity_11_zoom_realtime_media_streams_2026_06_30.md` — arm 2's note
17. `zoom_identity_13_zoom_security_consent_policy_2026_06_30.md` — a **`ManualReview`** neighbour's note (cited at its source, never through an identity file)

**Predecessors' sealed identity files** (read-only; not edited):

18. `_identity/ZOOM_MEETING_CONTENT_COLLECTION.md` — element 15, B16 `produces` into this identity
19. `_identity/ZOOM_CLOUD_RECORDING.md` — element 13 (*"what the system normalizes it into is that identity's"*)
20. `_identity/ZOOM_REALTIME_MEDIA_STREAMS.md` — element 14 (*"defines none of its shape"*)
21. `_identity/MEETING_REPORT_JOB_STATE.md` — element 11 (**R9**: *"it points at the transcript artifact, and it has no relation to the transcript artifact"*)

**Sealed artifact sections** (the givens this closure does not overrun):

22. `stage3_knowledge_chain_ordering_artifact.md#relationedgetable` — B16 · B17 · B18 · R1 · R9 · F2
23. `stage2_identity_fragmentation_artifact.md#manualreviewset` — the MANUAL records whose questions this closure does not answer
