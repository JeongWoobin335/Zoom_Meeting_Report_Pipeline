---
name: transcript_segment_model
description: "Settle how finely meeting content must be cut so a claim can point at one piece of it and be checked - when no document says what the unit IS, its only defining sentence fixes its size by naming somebody else's need, and the field name you would reach for means three other things in the vocabulary next door. Read the grain off the field arity rather than off a sentence, mint a handle that is not a position in disguise, write the unknown out loud, keep the grain still because the reference format was built to move instead, state the classification without deciding it, and refuse to become the purpose you were defined by. Use when a unit of evidence must be sized, and the temptation is to size it to fit whoever is going to cite it."
---

# TRANSCRIPT_SEGMENT_MODEL

**Generated LAST from `_method/transcript_segment_model_method.md`**
— the method's eight steps and eight checks, performed. A skill is the end of a chain, never a
standalone file written from memory.

## What this skill is for

**Sizing a unit of evidence, when the size is not written down anywhere and the only sentence about it
names somebody else's need.**

The situation this skill is the shape of:

- **there is no definition** — the corpus carries a schema and one sentence, and the sentence is a
  constraint, not a predicate;
- **the constraint is unbounded** — *"small enough to support evidence references"* is satisfied by
  cutting the transcript into letters;
- **the beneficiary is downstream and unwritten** — the sentence names an evidence reference and a final
  report, owned by identities at positions 18, 24 and 27, none of which exist yet;
- **and the vocabulary is a trap** — the central field name occurs 30 times in the frozen catalogs next
  door, in three senses, none of them this one.

**The answer is not to ask what a segment is.** Nothing will tell you. **The answer is to read what the
shape cannot describe, and to notice that the thing downstream was built to move so that this thing
would not have to.**

## The move

> **Read the grain off the ARITY.**

Every field in the span is **singular** — one `speaker`, one `start_ms`/`end_ms` pair, one `sequence`,
one `language`, one `confidence`, one `text`. **A shape that cannot describe a two-speaker, two-moment
thing is telling you what it describes.**

**A thing with exactly one speaker, one contiguous moment, one position, one language and one
confidence is an UTTERANCE.** The document never says the word. **Its fields cannot describe anything
else.**

**So cut at exactly two boundaries — a speaker change, or a break in continuity — and let the arity
referee:** two speaker candidates in one segment means the cut is too coarse; a fragment with no
independent standing means it is too fine. **Do not fix an arity failure by adding a field.** That is
re-cutting the grain to fit a convenience.

## Why the grain must not move — and where the proof is

**The proof is in a unit this identity does not own** — `## Evidence Reference Format`, admitted to
**no identity in this run**:

```json
{ "evidence_ref_id": "ev_000001",
  "segment_ids": ["seg_000001", "seg_000002"],
  "excerpt": "optional short excerpt",
  "time_range_ms": { "start": 1200, "end": 9000 } }
```

| pressure | what wants it | how the reference already answers it |
|---|---|---|
| **coarser** — *"cite the discussion, not one sentence"* | topical claims | **`segment_ids` is a LIST** — it aggregates |
| **finer** — *"cite the exact five words"* | precision | **`time_range_ms` + `excerpt`** — it refines |

> **The reference format has a plural and a range because the grain has neither. Hop 2 was built to
> move so that hop 1 would never have to.**

**Declining to own a thing does not mean declining to read it.** This unit belongs to neither
neighbour — element 16 declined it (*"the format of one is not"*) and so does this. **If this file does
not record why it settles the boundary, nothing does.**

## The four checks that catch what does not error

**Every failure available to this work returns a plausible answer from the wrong place. None of them
errors.** These are run, never recalled:

### 1. The insertion test — is the handle a position in disguise?

`segment_id` names the utterance forever; `sequence` says where it sits. **The span carries both,
separately, which is the corpus saying they are two jobs.**

**Simulate inserting one segment near the front.** `sequence` values must shift; **`segment_id`s must
not.** If they move together, you have one field written twice — **and the one you lost was identity.**

> **A handle rebuilt from position is not a handle. It is a coincidence that has been holding so far.**
> A citation minted downstream says `segment_ids: ["seg_000042"]`; insert one segment near the front and
> **every existing citation silently points at the wrong sentence.** Nothing errors. Every link
> resolves.

### 2. The rename test — is the field justified by a homonym?

**Do not ask "does Zoom use this word?"** Measured over the five frozen 2026-06-21 catalogs — **342,948
bytes**: *segment* **0**, *diarization* **0**, *utterance* **0** — and **`speaker`: 30.**

**Read the thirty:**

| Zoom's sense | what it denotes |
|---|---|
| `zoom_events:*:speaker` | **a presenter you add to an event** — a roster row |
| *"microphones and speakers"* · *"loudspeaker"* · *"virtual speaker"* | **an audio output device** |
| *"active speaker view"* | **which tile to enlarge right now** — live, presentational |

**None is this identity's `speaker`** — `{ speaker_id, display_name, role }` on an utterance: **who said
THIS, established after the fact, so a claim can be checked.** The third is the dangerous one: *"active
speaker"* sounds exactly like *who is talking*, but it is **a decision about the next frame**, not an
**attribution of recorded words**.

**Ask instead: what would a rename break?** Rename this `speaker` → `attributed_to`: **nothing of
Zoom's breaks.** Rename `zoom_events:read:speaker`: **an event-roster API breaks.** Different things.

> **A silence you can measure with `grep`. A homonym you have to read.** The naive count returns the
> right answer on *segment* by luck and the **wrong answer on `speaker` with confidence** — 30 real,
> correctly spelled hits, in the right files. **Reading them back confirms they exist. Only reading what
> they MEAN catches it.**

### 3. The inference audit — was a mouth invented for a sentence?

`role: "host|participant|unknown"` — **`unknown` is an enumerated VALUE, beside `host` and
`participant` as an equal.** So is the example's `"raw_start": null`.

**For every segment whose speaker the source does not state, the output must say `unknown`.** Never
infer from turn-taking, from who spoke before, or from the roster.

> **Omission is silence and a reader will fill it. `unknown` is an assertion: we looked, and we do not
> know.** It is what stops the next node from inventing a mouth and being right often enough to keep
> doing it.

**Same discipline for time:** where the source cannot time it, **do not synthesize.** An interpolated
timestamp in a measured field is the inferred speaker's twin. **And `confidence` must carry
`source_offsets` back to the raw — a confidence with no way back is an opinion.**

### 4. The authorship check — did this quietly write a policy?

`classification` is **three booleans** — `contains_sensitive_data`, `restricted`, `redacted`. **State
them. Route nothing, drop nothing, mask nothing, withhold nothing.**

The rule that acts on them is admitted to **nobody**; the policy behind it is
`ZOOM_SECURITY_CONSENT_POLICY`, a **`ManualReview`** record — **a human's question, still open.**

> **Three booleans are a report of fact. Acting on them is a judgment.** A segment that acts on its own
> `restricted` flag has authored a consent policy **in the one place nobody will look for one.**

## The rule this skill carries

> **Being FOR something is not being it. A purpose names its beneficiary, not its owner — and a
> constraint stated in terms of another's need is still your own constraint.**

The defining sentence gives this identity a **criterion** (*small enough*) and names a **beneficiary**
(*evidence references in the final report*). **The criterion is this identity's. The beneficiary is
not.**

- **Do** let *small enough to be cited* decide the grain — it is what produced the utterance.
- **Do not** let *what a report needs* decide it — a report needs topics, and topics are `segment_ids`,
  **hop 2**.

**This is the mirror of its predecessor's rule.** Element 16 was handed a versioned schema as its own
source span and had to refuse a **gift**: *"Being given something is not being it."* **This one has to
keep a duty without annexing the thing it is owed to.**

## What it does not do

- **Does not define the evidence reference.** Hop 2. The span ends at L131; the format begins at L132.
- **Does not define the artifact that contains it.** Element 16's span holds `"segments": []` — the
  slot. **L100 is the fence, and the corpus drew it before either identity was extracted.**
- **Does not reach back.** Stage 3 promoted **B18** `grounds` forward and **HardRejected its inverse as
  R4, `DuplicateInverseEdge`.** The citation does not re-cut the grain.
- **Does not align modalities on a clock.** That is position 19, and it reaches this through 18.
- **Does not write the report it is defined by.** Positions 24 and 27 — **named by this identity's own
  sentence, owned by them.**
- **Does not import the rules about its own fields.** `## Validation Rules` is a page of rules about
  this grain, in this document, nineteen lines below this span — **and Stage 1 gave it to nobody.** The
  principles here are re-derived from arity and enumeration, **not cited as authority**, because the
  extraction did not grant that authority.
- **Does not settle what the corpus left open.** Four questions are explicitly open, one of them about
  `speaker.display_name` directly.
- **Does not carry content.** `"text": "normalized utterance text"` is a **slot with a placeholder** —
  never a word anyone said.

## Derivation

**The chain this skill is the end of** — each stage read its predecessor's finalized file and derived
the next; this skill was generated **last**:

1. identity — `_identity/TRANSCRIPT_SEGMENT_MODEL.md`
2. goal — `_goal/transcript_segment_model_goal.md`
3. task — `_task/transcript_segment_model_task.md`
4. knowledge — `_knowledge/transcript_segment_model_knowledge.md`
5. method — `_method/transcript_segment_model_method.md`

**The chain's source** (this identity's one admitted span):

6. `zoom_mvp_02_transcript_artifact_schema_2026_06_30.md` — the admitted span, `## Segment Model` **L101-L131**; and read as EVIDENCE (never content) at `## Evidence Reference Format` L132-L149, `## Validation Rules` L150-L159, `## Open Decisions` L160-L167, `## Required Fields` L38-L100 (element 16's)

**Name-drop citations** (where the corpus names this concept without defining it):

7. `zoom_mvp_11_multimedia_context_artifact_schema_v1_2026_07_05.md` — `## Artifact Identity` L12-L29, names `TRANSCRIPT_SEGMENT_MODEL` at L25 in a list of *"Related existing local concepts"*
8. `zoom_mvp_07_current_implementation_research_2026_07_01.md` — `## Existing Skill Alignment` L148-L166, names `transcript_segment_model` at L153; the source of the harvest row's `+` **alias**

**Dated entity sources** (read for what they date, never adopted):

9. `zoom_scopes_catalog_2026_06_21.md` — frozen catalog, measured (`speaker` × 5)
10. `zoom_scopes_catalog_with_desc_2026_06_21.md` — frozen catalog, measured (`speaker` × 10; the `zoom_events` speaker scopes with their descriptions)
11. `zoom_rest_api_core_catalog_2026_06_21.md` — frozen catalog, measured
12. `zoom_docs_index_2026_06_21.md` — frozen catalog, measured (`speaker` × 15; the audio-device and active-speaker-view senses)
13. `zoom_marketplace_categories_2026_06_21.md` — frozen catalog, measured

**Predecessors' sealed identity files** (read-only; not edited):

14. `_identity/ZOOM_TRANSCRIPT_ARTIFACT.md` — element 16, **B17** `structures` into this identity; its span ends at L100 on `"segments": []`, and it grades the diarization this one attributes
15. `_identity/ZOOM_MEETING_CONTENT_COLLECTION.md` — element 15, the act that hands normalized text toward this shape

**Sealed artifact sections** (the givens this closure does not overrun):

16. `stage3_knowledge_chain_ordering_artifact.md#relationedgetable` — **B17** `structures` · **B18** `grounds` · **R4** `DuplicateInverseEdge`
17. `stage3_knowledge_chain_ordering_artifact.md#s3-seq-transcript_segment_model` — this identity's ordered block, `SequenceOrder` 17
18. `stage2_identity_fragmentation_artifact.md#c1` — `§ C1` row **23**, settled **KEEP**/**KEEP**
19. `stage2_identity_fragmentation_artifact.md#manualreviewset` — the MANUAL records whose questions this closure does not answer, including `ZOOM_SECURITY_CONSENT_POLICY`
20. `20260717_132421_stage1_source_linked_identity_extraction_artifact.md#c0-roster` — `§ C0 Roster` row **30**, KEEP
