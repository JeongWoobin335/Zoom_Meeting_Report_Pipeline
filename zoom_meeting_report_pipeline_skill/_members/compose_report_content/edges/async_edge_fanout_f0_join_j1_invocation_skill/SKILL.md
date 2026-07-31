---
name: async_edge_fanout_f0_join_j1_invocation_skill
description: "Async fan-out/join caller for F0 -> J1 — this composite's ONLY fan-out and ONLY barrier. At composite entry it dispatches all THREE lanes INDEPENDENTLY — minutes-and-generation, education-form, development-form — and it OWNS the four-slot J1 wait-for-all ledger at ZOOM_REPORT_GENERATION over {E1 EDU, E2 DEV, E4 TDMD, E5 MMR}. The barrier DECOMPOSES: the delay-bearing subset {E1,E2,E4} is exactly maximum antichain A2, and {E5} is coverage-only YET INSIDE the barrier — narrowing it away would be a payload inference. J1 IS THE SINK: there is no interior join, no J2, the width never collapses before the final member, and no lane may be modelled as closing early. The consumer is invoked by whichever feeding caller finds the ledger COMPLETE, never by a caller on its own arrival. Calls the atomic skills unchanged; adds no async parameter to them."
---

# async_edge_fanout_f0_join_j1_invocation_skill

Caller skill owning **fan-out F0** — the composite's only fan-out point — and **join J1**, its only
wait-for-all barrier. It does not modify any atomic skill: it dispatches three independent lanes and it holds
the barrier those lanes reconverge at.

**Guarantee: `independent_dispatch_then_join`.**

## What F0 dispatches, and why the three dispatches are independent

F0 is a fan-out **by absence**: it has no producer. Three members have in-degree 0 — each fed only by the
composite's boundary inputs, the sealed transcript artifact with its stated ceiling and the judgment document
통합 4 emitted — so nothing ever ordered them against each other.

| lane opened | member | dispatched through |
|---|---|---|
| **Lane 1 — `minutes-and-generation`** | [MEETING_MINUTES_RECORD](../../../MEETING_MINUTES_RECORD/SKILL.md) | [sync_edge_record_to_draft_invocation_skill](../sync_edge_record_to_draft_invocation_skill/SKILL.md) |
| **Lane 2 — `education-form`** | [EDUCATION_MATERIAL_SCHEMA](../../../EDUCATION_MATERIAL_SCHEMA/SKILL.md) | [sync_edge_eduschema_to_generation_invocation_skill](../sync_edge_eduschema_to_generation_invocation_skill/SKILL.md) |
| **Lane 3 — `development-form`** | [DEVELOPMENT_DRAFT_SCHEMA](../../../DEVELOPMENT_DRAFT_SCHEMA/SKILL.md) | [sync_edge_devschema_to_generation_invocation_skill](../sync_edge_devschema_to_generation_invocation_skill/SKILL.md) |

Independence was verified pair by pair, not assumed. **All 5 of the poset's incomparable pairs are claimed as
concurrency and nothing else is** — `EDU ∥ DEV`, `EDU ∥ MMR`, `EDU ∥ TDMD`, `DEV ∥ MMR`, `DEV ∥ TDMD` — and
each is a relation the edge file examined and **refused on stated grounds** (R1 in both directions as
*parallel siblings*, R5 twice on the clock ground, R6 twice on route disjointness). **None is an unexamined
absence.** The two comparable cross-lane pairs are exactly E1 and E2 — which is what a join *is*. `5 + 2 = 7`
cross-lane pairs, all settled.

**This is the ONLY fan-out in the composite, and that was checked rather than assumed.** Exactly one member has
out-degree ≥ 2 — `MEETING_MINUTES_RECORD` (E3, E5) — and **it opens no lane**: both out-edges land inside
Lane 1, E3 as the lane's own next step and E5 as a forward skip past `TRANSCRIPT_DERIVED_MINUTES_DRAFT`.
**E5 is a payload carry, not concurrency.** The other three out-edges belong to out-degree-1 members. **No
member opens a lane after entry** — every lane that will ever exist already exists at F0.

**Width 3 is a CEILING, not an instruction.** Anything in flight together is an antichain, and the maximum
antichain is provably 3 (sink elimination · exhaustive 4-subset refutation · Dilworth, minimum chain cover
= 3). **No caller may ever dispatch a fourth concurrent member.** Equally, width 3 is *permitted, not forced*:
a schedule that runs the three sources one after another violates nothing, because none of them owes anything
to the others. This caller neither forces nor forbids overlap; it only forbids the consumer starting early.

## the width is SUSTAINED to the sink — no lane closes early

**This is what is new here, and it is the one thing a reader is most likely to get wrong.**

| window | Lane 1 | Lane 2 | Lane 3 | in flight | antichain |
|---|---|---|---|---:|---|
| **W0** — F0 → `MMR` finalizes | `MEETING_MINUTES_RECORD` | `EDUCATION_MATERIAL_SCHEMA` | `DEVELOPMENT_DRAFT_SCHEMA` | **3** | **A₁** = Kahn level 0 |
| **W1** — `MMR` finalized → J1 | `TRANSCRIPT_DERIVED_MINUTES_DRAFT` | still open — **owes E1 to J1** | still open — **owes E2 to J1** | **3** | **A₂**, straddling levels 0 and 1 |
| **W2** — J1 → end | `ZOOM_REPORT_GENERATION` | closed at J1 | closed at J1 | 1 | — |

The concurrency profile is **`3 → 3 → 1`**, not `3 → 1 → 1`. Width 3 occurs **twice**, and the second witness
is maximum antichain **A₂** — a *second, later instant* at which three members are genuinely runnable
together, reachable only because Lanes 2 and 3 are **consumed at no interior node**.

**There is no interior join in this composite.** The only in-degree-≥2 member is the terminal one. **Any later
step that closes Lane 2 or Lane 3 before `ZOOM_REPORT_GENERATION` begins has closed a lane that is still open
and still owes a payload.**

## J1 — the wait-for-all barrier this caller OWNS

**Consumer: [ZOOM_REPORT_GENERATION](../../../ZOOM_REPORT_GENERATION/SKILL.md). Producers: 4. Slots: 4.**

| slot | edge | producer | lane | delay? | filled by | payload finalized, then read |
|---|---|---|---|---|---|---|
| **J1.a** | E1 | [EDUCATION_MATERIAL_SCHEMA](../../../EDUCATION_MATERIAL_SCHEMA/SKILL.md) | **L2** | **yes** | [sync_edge_eduschema_to_generation_invocation_skill](../sync_edge_eduschema_to_generation_invocation_skill/SKILL.md) | the **ten-field welded shape**, the **Evidence Link Shape**, the `unsupported_claims` **exclusion act**, the **STRUCTURE/CONTENT split**, and the **version literal** — validation #3 **applies and runs** |
| **J1.b** | E2 | [DEVELOPMENT_DRAFT_SCHEMA](../../../DEVELOPMENT_DRAFT_SCHEMA/SKILL.md) | **L3** | **yes** | [sync_edge_devschema_to_generation_invocation_skill](../sync_edge_devschema_to_generation_invocation_skill/SKILL.md) | the **twelve-field welded shape**, **STATED-vs-IMPLIED as a writing-time rule**, the **non-emptiable `open_questions`**, and the **version literal** |
| **J1.c** | E4 | [TRANSCRIPT_DERIVED_MINUTES_DRAFT](../../../TRANSCRIPT_DERIVED_MINUTES_DRAFT/SKILL.md) | L1 | **yes** | [sync_edge_draft_to_generation_invocation_skill](../sync_edge_draft_to_generation_invocation_skill/SKILL.md) | the **object's level and name**, the **per-entry standing-on requirement** with its lifting test, the **four absences at three states, not two**, the **step-6 ungroundable marks**, the **standing declaration** (*official of nothing*), and the **absence of a version literal stated AS an absence** — validation #3 ***not-applicable*** |
| **J1.d** | E5 | [MEETING_MINUTES_RECORD](../../../MEETING_MINUTES_RECORD/SKILL.md) | L1 | **no — coverage only** | [sync_edge_record_to_generation_invocation_skill](../sync_edge_record_to_generation_invocation_skill/SKILL.md) | the **prohibition list welded to its ground** (including **do not summarize a speaker's remarks**), the **prescribed-acts field menu**, the **two instinct checks**, the **two measured non-derivables**, and the **recorded absence of any element ordering** |

### why this is a REAL barrier and not an ordinary precondition

In-degree 4 alone would not make a barrier. Four producers sitting one after another on a single chain satisfy
in-degree 4 for free — the last finalizing already implies the rest did, and the "wait" is a precondition
discharged at no cost.

**That is emphatically not the case here.** Of the `C(4,2) = 6` producer pairs, **exactly 1 is comparable**
(`MMR ~ TDMD`, by E3) and **5 are incomparable**. The largest antichain **inside the producer set** is **3**,
and it is a maximum antichain of the whole order in two ways at once — `{EDU, DEV, TDMD}` = A₂ and
`{EDU, DEV, MMR}` = A₁. **Three mutually incomparable producers cannot be covered by fewer than three chains
in ANY decomposition**, so the *different groups* clause is satisfied unconditionally, independently of which
minimum chain cover was written. **No producer's finalization tells you anything about `EDU`'s or `DEV`'s.**

**The fan-in is neither a chain nor an antichain, and both halves matter.** Not a chain ⇒ the barrier is real.
Not an antichain ⇒ the barrier is not uniform across its four edges.

### the barrier DECOMPOSES — and it is NOT narrowed

- **`MEETING_MINUTES_RECORD` is an ancestor of `TRANSCRIPT_DERIVED_MINUTES_DRAFT`** (E3, a direct edge), so
  waiting on `J1.c` **already entails** that `MMR` finalized. **`J1.d` adds NO DELAY** — exactly the sense in
  which E5 is reachability-redundant.
- **`EDU`, `DEV` and `TDMD` are ancestors of nothing but the consumer.** Each of `J1.a`, `J1.b`, `J1.c` adds
  **genuine delay**.
- **So the DELAY content of J1 is the wait on `{E1, E2, E4}` — precisely maximum antichain A₂ — and `{E5}` is
  COVERAGE-ONLY.** `3 + 1 = 4`. ✓

**`J1.d` STAYS INSIDE THE BARRIER, and this caller refuses to remove it.** A wait that dropped `J1.d` as
*"implied by `J1.c`"* would be an inference about **payload**, and payload is not inferable from reachability:
the intermediate member refuses **both** of E5's payloads **by name** — *"The prohibition list is not
re-derived here"* and *"Not a schema. No field list, no ordering, no file format."* **A payload the middle node
declines to transport does not arrive at the end of the chain, however well the arrow reaches. A barrier over
three edges is a failure, not a simplification.**

**This is a strictly STRONGER barrier than 통합 4's second one**, where a single producer was a descendant of
all the others and the whole temporal content collapsed onto one edge. Here **no producer dominates the rest**
and **three separate finalizations must actually be waited for**. The barrier delays as well as covers.

**And `J1.d` is the slot whose loss would be invisible.** The evidence that E5 fired is an **absence** —
speech left unsummarised.

### the barrier rule, binding on all four feeding callers

1. A feeding caller discharges its own `finalize_then_read_before_proceed` guarantee: the producer's output
   must be **FINALIZED**, and the caller must **READ** it. Nothing else fills a slot.
2. The caller marks its slot **discharged**, carrying the payload it read.
3. The caller then **evaluates the whole ledger**.
   - **If any slot is outstanding → the caller STOPS.** It does not invoke `ZOOM_REPORT_GENERATION`. It does
     not partially start it. It does not hand its payload to another lane to carry.
   - **If and only if ALL FOUR slots are discharged → that caller invokes the consumer exactly once**, passing
     all four payloads together.
4. Fill-mark, ledger-evaluate and invoke are **one indivisible step** per caller, so exactly one caller can
   observe the transition to complete, and the consumer is invoked **exactly once**.

**Arrival is not the trigger. Completeness is.** Four bad inferences are named and refused:

- *"my producer has finalized, so the consumer may start"* — refused at all four feeding callers;
- *"`J1.c` entails `MMR` finalized, so `J1.d` is implied"* — refused at E4 and E5. It entails the **ordering**;
  it delivers **no payload**. This is the single most tempting error in this composite;
- *"the sequence file's recorded linear extension puts all four producers at positions 1–4, so the wait is
  already discharged"* — refused everywhere. That extension is **one of exactly 12** and a property of an
  arbitrary choice; **the structure orders `EDU`, `DEV` and `TDMD` against each other by nothing at all**;
- *"only 1 or 2 edges ever deliver at runtime, so a four-slot wait can never clear"* — refused; see below.

**The static-designation pattern is NOT imported here.** `meeting_open_and_invite` designated in advance which
of two callers would invoke a shared consumer while the other discharged-and-stopped. That was sound there
because its producers were **mutually comparable**, so arrival order was known. It is unsound at J1, where 5 of
6 producer pairs are incomparable and arrival order is genuinely undetermined.

### the route table is a DELIVERY fact and does not weaken the barrier

| route | edges that fire | delivering producers | runtime **delivery** fan-in |
|---|---|---|---:|
| education material | E1 | `EDU` | **1** |
| development draft | E2 | `DEV` | **1** |
| plain minutes | **E3 → E4, and E5** | `TDMD` and `MMR` | **2** |

`1 + 1 + 2 = 4` accounts for the consumer's four static in-edges exactly once each, with E3 the one fired edge
that does not land on the consumer. **So J1's runtime delivery fan-in is 1, 1 or 2 — never 4** — and on the
fan-in-2 route the two delivering producers are comparable, so *within that route considered alone* the wait
is vacuous. **That does not make the node join-shaped-only, and the barrier stands at full width over all four
slots.** Three independent grounds:

1. **The clause's inputs are all static.** In-degree is a degree fact; *from different groups* reduces to
   producer incomparability, a fact about the order. Neither predicate has a runtime argument. **`EDU`, `DEV`
   and `MMR` remain pairwise incomparable on every route, including routes where two of them deliver nothing.
   A selection made upstream does not install an edge.**
2. **The disjunction sits at the CONSUMER's fan-in, not at any fan-out.** F0 is unconditional — all three
   in-degree-0 members open at entry with no producer to gate them, and the selected kind is not observable at
   F0. **The composite cannot know, at F0, which lane will turn out to be the populated one, so the guarantee
   must cover all four edges.**
3. **Finalize-then-read is a FINALIZATION barrier, not a DELIVERY barrier.** A producer whose route was not
   selected **still finalizes** — its shape is fixed; it simply is not the shape being filled. **The barrier
   clears on four finalizations; the route decides how many of the four carry content the consumer fills
   from.** Flattening *finalized with nothing to deliver* into *did not finalize* is a two-states-for-three
   error — the same one this composite already refused when it required validation #3 to be
   ***not-applicable*** on the minutes route rather than *skipped*.

## Procedure

1. **Dispatch F0.** Start Lane 1 through
   [sync_edge_record_to_draft_invocation_skill](../sync_edge_record_to_draft_invocation_skill/SKILL.md),
   Lane 2 through
   [sync_edge_eduschema_to_generation_invocation_skill](../sync_edge_eduschema_to_generation_invocation_skill/SKILL.md),
   and Lane 3 through
   [sync_edge_devschema_to_generation_invocation_skill](../sync_edge_devschema_to_generation_invocation_skill/SKILL.md).
   Dispatch them **independently**: no dispatch consumes another's output and none waits on another. Each lane
   opener is invoked UNCHANGED and **exactly once**, by the caller named above.
2. **Open the J1 ledger** with all four slots outstanding: `J1.a` (E1), `J1.b` (E2), `J1.c` (E4), `J1.d` (E5).
3. **Accept slot fills** only from the four named callers, and only on a finalized-and-read discharge.
4. **Hold the barrier.** `ZOOM_REPORT_GENERATION` may not begin while any slot is outstanding — regardless of
   which lane arrived first, how late another lane is, which route was selected upstream, or where any producer
   sits in any reading order.
5. **Release exactly once.** The caller that completes the ledger invokes
   [ZOOM_REPORT_GENERATION](../../../ZOOM_REPORT_GENERATION/SKILL.md) UNCHANGED, passing all four payloads
   together. Only on the strength of all four does it fill the selected shape — and it *"does not invent
   fields."*
6. **Do NOT close Lane 2 or Lane 3 before this point.** They are consumed **exactly once each, here, at the
   composite's terminal member**. Until then they are open and owe E1 and E2 respectively.
7. **Register the one unbarriered edge, and do not give it a ledger.** E3 (`MMR → TDMD`) is an intra-Lane-1
   sequential handoff into an **in-degree-1** consumer; it crosses no lane boundary and reconverges nothing.
   **Barrier accounting: `{E1, E2, E4, E5}` at J1 + `{E3}` unbarriered = 4 + 1 = 5** — the edge file's row
   count, **not** the four-edge transitive reduction.
8. **Lane 1 closes when the consumer completes.** J1 **is** the sink; nothing follows it inside this composite.
   The consumer's `precedes` target is 통합 7's review gate, which is not a member and is held outside.

## what this caller does NOT do

- **It does not weaken any of the five edges.** Every edge in this composite, including the cross-lane ones
  (E1, E2), remains a **sync finalize-then-read handoff**. Concurrency lives in the gaps *between* lanes,
  never on a handoff. **No edge here is "async instead of sync".**
- **It does not invent parallelism.** Concurrency is claimed for exactly the 5 incomparable pairs and for
  nothing else — and each of those five is a pair the edge file examined and refused (R1 in both directions,
  R5 twice, R6 twice). All five edges remain dependencies and remain ordered.
- **It does not own a second fan-out.** There is none — checked against every member's out-edges. The sole
  out-degree-2 member sends both into its own lane.
- **It does not invent a second barrier, and there is no J2.**
  `TRANSCRIPT_DERIVED_MINUTES_DRAFT` has **in-degree 1** and is **not even join-shaped**. Exactly one member
  has in-degree ≥ 2, and the accounting `4 + 1 = 5` locks it. **No interior join exists in this composite.**
- **It does not narrow J1 to its delay-bearing subset.** `J1.d` is coverage-only **and inside** the barrier.
- **It does not use the route table to shrink anything.** The route table is a delivery fact; the barrier is
  over finalizations.
- **It does not model any lane as closing at an interior point.** There is no interior point at which one
  could.
- **It does not add an async parameter to any member.** `MEETING_MINUTES_RECORD`, `EDUCATION_MATERIAL_SCHEMA`,
  `DEVELOPMENT_DRAFT_SCHEMA`, `TRANSCRIPT_DERIVED_MINUTES_DRAFT` and `ZOOM_REPORT_GENERATION` are invoked
  UNCHANGED. The barrier lives here, in the caller.

## Links

- identity -> INVOCATION
- producedBy -> edge_invocation_authoring_skill
- usesSkill -> edge_invocation_authoring_skill
- sourceInvocation -> compose_report_content_invocation.md
- reads -> compose_report_content_async.md, compose_report_content_sync.md, compose_report_content_edge.md, compose_report_content_mode.md, compose_report_content_sequence.md
- fanOutPoint -> F0 (composite entry, fan-out by absence; opens Lanes 1, 2 and 3 — the composite's ONLY fan-out; no member opens a lane after entry)
- join -> J1 (wait-for-all over 4 producers; 5 of 6 producer pairs incomparable; producer-set antichain 3; JOIN-BEHAVED) — and J1 IS THE SINK
- barrierSlots -> J1.a (E1, delay) · J1.b (E2, delay) · J1.c (E4, delay) · J1.d (E5, COVERAGE-ONLY, inside)
- barrierDecomposition -> delay-bearing {E1,E2,E4} = maximum antichain A2; coverage-only {E5}; 3 + 1 = 4
- barrierAccounting -> {E1,E2,E4,E5} at J1 + {E3} unbarriered = 4 + 1 = 5 (the edge file's row count, NOT the 4-edge reduction)
- interiorJoin -> none; there is no J2, and no second barrier is to be invented at any other node
- consumerSkill -> [ZOOM_REPORT_GENERATION](../../../ZOOM_REPORT_GENERATION/SKILL.md)
- laneOpeners -> [MEETING_MINUTES_RECORD](../../../MEETING_MINUTES_RECORD/SKILL.md), [EDUCATION_MATERIAL_SCHEMA](../../../EDUCATION_MATERIAL_SCHEMA/SKILL.md), [DEVELOPMENT_DRAFT_SCHEMA](../../../DEVELOPMENT_DRAFT_SCHEMA/SKILL.md)
- feedingCallers -> [sync_edge_eduschema_to_generation_invocation_skill](../sync_edge_eduschema_to_generation_invocation_skill/SKILL.md), [sync_edge_devschema_to_generation_invocation_skill](../sync_edge_devschema_to_generation_invocation_skill/SKILL.md), [sync_edge_draft_to_generation_invocation_skill](../sync_edge_draft_to_generation_invocation_skill/SKILL.md), [sync_edge_record_to_generation_invocation_skill](../sync_edge_record_to_generation_invocation_skill/SKILL.md)
- unbarrieredCaller -> [sync_edge_record_to_draft_invocation_skill](../sync_edge_record_to_draft_invocation_skill/SKILL.md) (E3; consumer in-degree 1; no ledger, none may be created)
- consumerInvokedHere -> by the caller that COMPLETES the ledger, never on a caller's own arrival
- lanesClosedHere -> Lanes 2 and 3 close HERE, at J1, the composite's TERMINAL member — and not one step earlier
- concurrencyProfile -> 3 -> 3 -> 1 (width SUSTAINED across the whole prefix; witnesses A1 at F0 and A2 after MEETING_MINUTES_RECORD finalizes)
- atomicSkillsUnchanged -> true
