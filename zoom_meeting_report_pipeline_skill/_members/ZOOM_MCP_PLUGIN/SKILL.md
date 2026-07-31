---
name: ZOOM_MCP_PLUGIN
description: "Settle what this system offers a person over Zoom MCP - state the promise in the words a user will hear, trace every action to a validated implementation service that really performs it (a declared tool, a plan, an adjacent capability that almost fits, and a demo are NOT backing), carry every constraint that arrived with the action into the wording a person reads, confirm this surface TRIGGERS a run rather than waiting on, polling, retrying, assembling or remembering one, place components by DIRECTION rather than by a vendor's label or the corpus's comparison table (whose row for this role is Yes/Usually no/Yes and whose one distinctive-looking column teaches the plugin to absorb the pipeline), and run the four refusals - meeting records, credentials, transcript storage, AI model policy - literally against behaviour. Use when a command, action, button or menu entry is being named; when a prompt or demo script says 'you can generate a meeting report'; when an action is about to ship greyed out or stubbed; when a constraint is about to be cut because it complicates the UI; when the surface is about to wait on a run it triggered; when a transcript or token is about to be cached here because the user asked this surface for it; or when a component is described as an MCP 'plugin'. Refuses the neighbours' work: does not declare or curate the capability surface, does not mediate transport or auth, does not consume capability as a client, does not run or resume the pipeline, does not hold records, secrets, transcripts or model policy, authors no manifest or install flow, and never asserts a Zoom MCP command, product name or environment as current."
---

# ZOOM_MCP_PLUGIN

The terminal capability of the `ZOOM_MCP_PLUGIN` derivation chain: **settle what this system tells a
person it can do over Zoom's MCP surface — and keep the plugin a plugin.**

A plugin is the **browser extension** of the MCP stack — the corpus's own analogy, and the whole
discipline in one word. An extension owns no browser and no site. It exists only inside a host it did
not write, adds a small number of things a person can now *do*, and is defined entirely by what it adds
and to what.

This skill does not build a plugin. It performs the recurring act the chain identified: **taking one
thing this system is about to tell a person it can do and establishing what actually backs it** —
because the failure this identity exists to prevent is not a broken feature. It is **a person who
believed us**.

**This is the first link in this chain whose output is addressed to a human being.** Everything below it
can be wrong in a way that produces an error someone debugs. This layer can be wrong in a way that
produces someone who tried.

## When to use

- A **command, action, button or menu entry** is proposed, named, or written down.
- A prompt, help text, README or demo script says *"you can generate a meeting report"*.
- An action is about to ship **greyed out, stubbed, or wired to something adjacent** that almost does it.
- A **constraint** is about to be cut from the wording **because it complicates the UI**.
- The surface is about to **wait on, poll, retry, or assemble** a run it triggered.
- A **transcript, meeting record, credential or judgment rule** is about to be cached, held or decided
  here — **because the user asked this surface for it**.
- A component is proposed, adopted, or described as an MCP **"plugin"** — or as a connector that looks
  like one.
- Someone reaches for the **comparison table** to settle whether something is a plugin.
- A concrete fact — a command string, a product name, an install path, a host environment — is written
  down.
- A boundary is questioned: *does this belong to the plugin, or to the client? to the plugin, or to the
  run?*

## The three refusals that carry the skill

Everything else is procedure. These three are what the skill is for, and each refuses something that
looks like competence:

1. **A demo is not backing — and it is the dangerous one precisely because it is real.** Of the four
   things that impersonate backing — a declared tool, a plan, an adjacent capability, and a demo — the
   last convinces teams because something *actually ran and produced the report, in front of witnesses.*
   What the demo cannot show is that it ran **once, on one meeting, with one account, with the features
   enabled.** It is an existence proof for a **configuration**. The menu is offered to everyone. And
   note the sibling shape: the predecessor `ZOOM_MCP_CLIENT`'s most dangerous impersonator was *"your
   own account is not a declaration"* — the same failure, one layer down, for the same reason. **The
   thing that convinces a team is always a sample of one.**

2. **The table returns a tie here too — and its best-looking answer is the trap.** The corpus's
   comparison table gives this role **User Facing: Yes · Handles Auth: Usually no · Executes Workflows:
   Yes**, which reads far crisper than the client's *Yes / Sometimes / Sometimes* and is therefore more
   tempting. It still fails, and it fails **worse**. *"Sometimes"* is a **superset** of yes, so the
   client's row swallows this one — a user-facing component that executes workflows satisfies **both**.
   The one crisp shared column, *user-facing*, separates us only from the connector and the server, a
   boundary nobody struggles with. And the column that looks uniquely ours — *Executes Workflows:
   **Yes*** — is **a false description of this role**: Stage 3's edge out of here is *invokes*, and the
   source says this identity creates no runtime workflow. For the client the table was **useless**. Here
   it is **worse than useless**: followed confidently, it produces a specific wrong identity — a surface
   that believes executing workflows is what makes it a plugin.

3. **Being asked for it is not owning it — and this is the only role that gets asked.** Nobody asks a
   network connection for a transcript. They ask the menu. So the pressure to cache the meeting record
   "for speed", hold the token "since we prompt for it anyway", keep the transcript "so the command is
   instant", or adjust what counts as an action item "so the summary is better" lands **here and
   nowhere else** — every one disguised as a UI improvement. This is why Stage 2 kept this identity on
   its refusals rather than on a contrast with its siblings, and why *"no, obviously"* is the wrong
   answer: a team asked *"do we own the transcript store?"* answers **no, honestly**, while holding a
   transcript cache.

## Procedure

### 1. State the promise, in user words

Write what the person will actually hear — *"generate meeting report"*, not `POST /report`, not the
ticket title. Every gate below tests **the promise**. Test the implementation instead and you will
confirm that what you built works, which was never in question; the question is whether what you
**said** is true.

If it cannot be written in user words, it is not an offer yet and this skill does not apply.

### 2. Place it by DIRECTION — not by the label, not by the table

Ask: does this thing **read capability from a declaration it does not own** (client), or **compose
declared capability into what a user is offered** (plugin)?

**This gate is inherited from `ZOOM_MCP_CLIENT`, on purpose and with the argument shown.** That chain
derived it and **refused** to inherit `ZOOM_MCP_CONNECTOR`'s table gate, because that instrument was
broken for a client. The test for inheriting is not *"did it work upstream"* — it is **"does it answer
from this end"**. It does: the corpus's own prose says a plugin *"adds functionality or workflows to an
**MCP client**"*, so the plugin is what is **added** and the client is what it is added **to**. Both
ends name the same axis independently. **An instrument built for exactly this cut, agreeing from both
sides, is one to inherit.**

**The vendor's label is not an input.** The corpus warns *"companies may refer to their **plugins** as
connectors and vice-versa"* — this role is named in the warning's own example — and then publishes *Zoom
for Codex **Plugin*** and *Zoom for Claude **Connector*** describing substantially the same behaviour.
A page called "Plugin" is not evidence; a page called "Connector" is not counter-evidence.

### 3. Do not consult the comparison table

Stated as its own step because it is what people reach for when step 2 feels abstract. See refusal 2.
If someone has already reasoned from it, the tell is a claim that **executing workflows** is what makes
this thing a plugin. Discard the conclusion and redo step 2.

### 4. Trace the backing — or record UNBACKED

Name what **actually performs** this promise. A service backs it only when **all three** hold:

- **(a) it exists now** — not designed, not ticketed;
- **(b) it performs what the promise says** — not something adjacent;
- **(c) it has been validated** as doing so.

The source admits no partial credit: *"if backed by validated implementation services."*

Reject the four impersonators by name:

| impersonator | why it is not backing |
|---|---|
| a **declared tool** exists | capability is not a promise — the gap between them is where this role lives |
| a **plan** to build it | backs a roadmap; the menu does not display the ticket |
| an **adjacent capability** that almost does it | **an action is a promise, and promises are not 90% true** — they are false for the people who find out |
| a **demo** | refusal 1 |

**UNBACKED is a finding, not a resting state — and an unbacked action does not ship greyed out.**
Greying out is still an offer: it claims *"this exists and is unavailable to you"*, a different and
usually false claim from *"this does not exist"*. **Greying out is how an unbacked action survives
review while staying on the menu.** Remove it.

### 5. Carry every constraint into the wording — BEFORE anyone polishes it

For each constraint that arrived with this action, check it is **present in the words the person will
read**.

What arrives: **availability** (the tool may not be declared), **authentication** (no valid token),
**authorization** (scopes may not permit it), plus the distinct negative answers *not declared* / *not
authenticated* / *not authorized* / *failed*. These are not error strings — **they are the conditions
under which the promise is true.**

**Run this before polishing.** *"You can generate a meeting report"* is a better sentence than the same
one with four conditions on it, and that instinct is **real and correctly aimed at the wrong object**.
The constraint is not clutter around the offer; **it is part of what the offer says.** The source writes
both under one verb — *"present clear actions **and constraints** to the user"* — one duty, not two.
After polishing, the thing being defended is the sentence, and the constraint is already gone.

**Why this is the load-bearing one:** there is **nothing above this layer**. Upstream, a dropped
constraint is a **bug** — recoverable, someone else's chance to catch it. Here the next reader is the
user, so it is a **lie**: already believed by the time anyone could notice.

### 6. Confirm you TRIGGER — and check for memory, not for calls

Does this surface **name** the work, or **do** it?

**The tool call is not the test** — calling MCP tools is one of this role's six acts. The line is Stage
3's predicate: *invokes*. A trigger is a **single, complete, outbound act**; after it, this surface's
involvement in that run is over.

The gradient nobody decides to cross:

> trigger → **wait** (now holds run state) → **poll** (a scheduler) → **retry** (job state's policy) →
> **assemble** (generation's) → **cache** (the meeting record)

No step is unreasonable and each is one step from the last. The terminus has a name: **the pipeline,
wearing a menu** — the run's state now living in a UI never built to be resumed or audited, and the
person asking "why did this fail" with nowhere to look.

**The tell is memory.** The instant this role needs to **remember something about a run** — that one is
in progress, what stage it reached, whether to retry — it has taken another identity's duty. Ask about
state, not about calls.

### 7. Name the owner — or record "unowned" as a finding

If it is **what a person may ask for, how it is worded, and what conditions it**, it is this identity's.
Otherwise name the owner:

| concern | owner |
|---|---|
| declaring tools, resources, prompts, metadata | `ZOOM_MCP_SERVER` |
| transport, auth mediation, session, environment | `ZOOM_MCP_CONNECTOR` |
| discovering and consuming capability | `ZOOM_MCP_CLIENT` |
| running, sequencing, resuming, auditing the pipeline | `ZOOM_MEETING_SCHEDULING` · `MEETING_REPORT_PIPELINE_ORCHESTRATION` · `MEETING_REPORT_JOB_STATE` |
| meeting records; transcript storage | the collection / artifact identities |
| credentials, tokens, refresh, rotation | `INTEGRATION_SECRET_MANAGEMENT` |
| what an AI may conclude, and how | `AI_MEETING_JUDGMENT_POLICY` |
| which endpoint serves an action | `ZOOM_IMPLEMENTATION_ENDPOINT_MAP` |
| distribution, review, manifest, install | `ZOOM_APP_MARKETPLACE` |

**"Unowned" is a finding.** A concern with no owner does not become this identity's by default — that
is precisely how a user-facing surface accretes.

### 8. Run the four refusals — literally, one at a time, against BEHAVIOUR

Does this settlement leave the plugin holding:

1. a **meeting record**?
2. a **credential**?
3. **transcript storage**?
4. **AI model policy**?

Four separate questions. Not one gestalt. **Ask them of the behaviour, not of the intent** — see
refusal 3.

These four are what Stage 2 kept this identity **on**: *"owns no records, credentials or model policy —
boundary stated and clean"* — a **negative-ownership** ground it gave none of the three sibling roles.
The identity is sound because of what it declines to hold.

### 9. Assert no edge back to the platform

Check the settlement claims nothing running from this role **back to the platform foundation**. Stage 3
manufactured that edge and **HardRejected** it (`StageContradiction` — *"a user-facing consumer surface
back to the platform foundation"*); it is the only rejected edge naming this candidate. **Sitting
downstream of the platform, the scopes and the marketplace is not a relation to them.**

### 10. Check the grain — all six, or none

Are **define commands · coordinate workflows · call MCP tools · format responses · add automation logic ·
extend AI behavior** all still here? They are **columns of one packaging**, not six identities. A surface
that defines commands but leaves response formatting to its callers has split one grain — and the split
stays invisible until someone asks who is responsible for what the user actually saw.

### 11. Author no artifact

Did this produce a decision about the **role**, or an **artifact that ships it**? No plugin manifest, no
install flow, no marketplace package, no runtime workflow. Producing one is not thoroughness; it is
another identity's work.

### 12. Date every concrete fact

Command strings, vendor product names, install paths, host environments, table rows, endpoint hosts are
**entities**. Into the record, with the date read. **Never into the definition.**

This identity's record carries **two** decay clocks, not one: every fact is dated, **and** — uniquely
among the four MCP roles — may never have been filed under the right role at all. **This identity cannot
be identified by its own name, even in the corpus that defines it.**

### 13. Record the settlement — then stop

Which offer (in user words) · backed by what · carrying which constraints · what it triggers and what it
does not · placed by direction as whose · four refusals checked · read when.

**A settlement no one can audit is an opinion.** Record the **negative** findings especially: an offer
removed for being unbacked is the most valuable entry here, and the one most likely to go unwritten.

## The order is binding

**1 before all** — the promise, not the implementation. Test the code and you confirm what was never in
question.

**2/3 before 4** — placement before backing. Backing is expensive to establish and pointless for
something that is not this identity's offer. Worse, tracing the backing first creates sunk cost: a team
that has done it has already decided the thing is theirs.

**4 before 5** — backing before constraints. An unbacked offer has no constraints worth carrying,
because it should not exist. Reverse them and you produce the most polished failure this role can make:
**an action that never worked, honestly annotated with the conditions under which it doesn't.**
Documenting the conditions of a fiction is not honesty; it is a fiction with citations.

**5 before the copy is polished** — see step 5.

**6 before 8 — and this is the ordering most easily got backwards.** The gradient in step 6 **ends** at
the cache, and a cache of the assembled result **is** a meeting record — refusal #1. So step 8 *will*
catch it. But by then the cache exists, has a performance justification, and gets **defended rather than
removed**. Step 6 catches it at *wait*, the moment the surface first wants to remember something about a
run, **before there is anything to defend**. Run 8 first and it audits a decision already made; run 6
first and it **is** the decision.

**13 last** — it records what the others found, including what they removed.

## Completion

One settlement is complete when the promise has been stated **in the words a person will hear**; traced
to a service that exists, does what the promise says, and has been validated — or recorded **UNBACKED**
and **removed, not greyed out**; every arriving constraint confirmed present in the wording; the surface
confirmed to trigger and to **remember nothing** about the run; the placement made by **direction**, with
neither the label nor the table consulted; an owner named for every concern that is not this identity's,
or "unowned" recorded; the four refusals each checked **separately, against behaviour**; no edge asserted
back to the platform; the six acts confirmed still one grain; no manifest, install flow, marketplace
package or runtime workflow authored; every concrete fact recorded as a dated entity; and the whole
settlement left re-checkable — so a later reader can audit the promise **without asking the person who
made it**.

## What this skill never does

- **Never consults the comparison table to identify this role** — it returns a tie, and its most
  distinctive-looking column is a false description of this identity's boundary with the run.
- **Never accepts a vendor's label as evidence** — the corpus warns the industry mislabels *plugins* by
  name, and publishes a mislabelled pair itself.
- **Never lets an unbacked action ship** — greyed out included.
- **Never omits an arriving constraint from the offer's wording** — there is no layer above to restore
  it.
- **Never waits on, polls, retries, assembles or remembers a run** — the edge out of here is *invokes*.
- **Never holds a meeting record, a credential, transcript storage, or AI model policy** — and never
  answers those four by intent rather than behaviour.
- **Never declares or curates the capability surface** — `ZOOM_MCP_SERVER`'s.
- **Never mediates transport or authentication** — `ZOOM_MCP_CONNECTOR`'s. The corpus's table says this
  role *usually* does not; step 8 makes "usually" into "not here".
- **Never discovers or consumes capability as a client** — `ZOOM_MCP_CLIENT`'s.
- **Never chooses an endpoint or implements a backend** — `ZOOM_IMPLEMENTATION_ENDPOINT_MAP`'s and the
  backend identities'.
- **Never authors a manifest, install flow, marketplace package or runtime workflow**.
- **Never asserts a relation back to the platform foundation**.
- **Never asserts a Zoom MCP command, host, product name or environment as current** — each is a dated
  entity, and by the corpus's own admission possibly a misfiled one.
- **Never re-decides an upstream verdict** — Stage 1's arm 5-B admission, Stage 2's Keep and its
  single-axis finding, Stage 3's order, its two edges and its one rejection are givens read forward.

## Derivation

This skill is the terminus of its chain, generated last, from the method — never written from memory:

`_identity/ZOOM_MCP_PLUGIN.md`
→ `definesGoal` → `_goal/zoom_mcp_plugin_goal.md`
→ `requiresTask` → `_task/zoom_mcp_plugin_task.md`
→ `requiresKnowledge` → `_knowledge/zoom_mcp_plugin_knowledge.md`
→ `appliedThrough` → `_method/zoom_mcp_plugin_method.md`
→ `developsSkill` → **this skill**

Chain source (the identity's own note):
`_input/_document/zoom_identity_08_zoom_mcp_plugin_2026_06_30.md`

Entity source, read as dated ENTITIES and never as this identity's content:
`_input/_document/zoom_mcp_and_docs_2026_06_21.md`
