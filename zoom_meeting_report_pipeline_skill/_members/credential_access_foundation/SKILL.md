---
name: credential_access_foundation
description: "Establish and govern EVERY pipeline integration credential (Zoom OAuth client id/secret + access/refresh tokens, Zoom Meeting SDK key/secret, outbound bot tokens) from one governed place, and stand up the Zoom app-foundation / MCP access surface against it — the credential-and-access precondition every later stage draws from, with all secrets runtime-injected and never embedded. Use at the start of a Zoom meeting-AI report build, at the 'enter OAuth/key values' step, or whenever the credential custody boundary and the app/MCP access surface must be brought into existence before any authenticated call, Meeting-SDK join, or outbound send. Runs 9 member skills UNCHANGED as one deterministic sync chain: credential custody -> app foundation -> scopes -> marketplace review -> endpoint map -> MCP server reading -> connector mediation -> client consumption -> plugin offer."
---

# credential_access_foundation

One reusable interface over the credential-and-access foundation of the Zoom meeting-AI report pipeline.
It establishes the single credential custody boundary FIRST, then stands up the Zoom app-foundation and
MCP access surface against it — as one deterministic, single-context chain of eight synchronous
finalize-then-read handoffs across nine member skills, each invoked UNCHANGED.

The credential hub is established first because the app-foundation members hold no live credentials: they
draw every secret from the hub at call time. So a leaked or expired credential, or an unbuilt
foundation, breaks everything downstream at once — which is why this is the precondition every later
stage draws from.

## Write no throwaway script

**RUN `core/` — THIS IS NOT OPTIONAL AND IS NOT WHAT THIS RULE FORBIDS.** Every documented
`python -m core.*` command in this file is to be run exactly as written. `core/` IS the stage's work; it
was authored for it, it holds the refusals this stage is answerable for, and improvising around it is a
different and worse fault than the one below. **Running the commands is required. Writing new ones is
what is forbidden.**

**DO NOT WRITE A SCRIPT TO READ SOMETHING.** Open the file and read it. Where a shell is genuinely
needed — a registry value, an installed font, a process — one line is the whole of it.

Observed across real runs of this pipeline: small scripts were written to pretty-print a transcript,
to pull one timestamp out of a run record, to re-print a render record, to show a closed trail, and to
check an environment variable. **Not one of them was necessary.** Every answer was in a file that could
simply be read, or in a single shell line. They were convenience, and each was deleted afterwards —
which is exactly why the habit survives: it never leaves a trace to notice.

> **THE TEST IS NOT WHETHER THE SCRIPT WAS HARMLESS. IT IS WHY IT WAS WANTED.**
> A script to READ is unnecessary — read the file.
> A script to COUNT, AGGREGATE OR SUMMARISE means work is being done that this stage did not ask for,
> and the stage that produced the thing has already said what it is.

**And a script is never the fix for a gap.** If something genuinely needs doing that no command here
does, that is a finding about this pipeline and it is REPORTED — not quietly patched by a program
written on the spot and thrown away. A gap covered by hand once is a gap nobody knows about the next
time, because the next run has no memory of the hand that covered it.

**Never write into a skill folder.** Nothing this stage does creates a `.py` anywhere under
`_skill/` or under a deployed package — not a helper, not a patch, not a temporary file.

## Parameters

**This skill is a MODULE and these are its parameters.** `/credential_access_foundation` is already the
call — nothing further is needed to invoke it, and *"이 스킬을 실행해주세요"* is not a parameter. Values may
be supplied in the same line as the call, or left out.

> **THE RULE, and it is the whole reason this list exists: A VALUE SUPPLIED IS NOT ASKED FOR AGAIN.**
> Take it, say which parameter you took it as, and move on. Ask ONLY for what was not supplied. Never
> re-ask for something already given, and never default something that was not.

| parameter | standing | what it is |
|---|---|---|
| `ZOOM_ACCOUNT_ID` · `ZOOM_CLIENT_ID` · `ZOOM_CLIENT_SECRET` | **BLOCKING** | the Server-to-Server OAuth app this system authenticates as. Without all three no meeting can be created or read and nothing downstream runs |
| `ZOOM_MEETING_SDK_KEY` · `ZOOM_MEETING_SDK_SECRET` | optional | the Meeting SDK app the recording bot signs its join with — **a DIFFERENT app** from the OAuth one. Absent: no recording, therefore no transcript and no report |
| `SMTP_HOST` · `SMTP_USER` · `SMTP_PASSWORD` · `SMTP_FROM` | optional | the mail transport. Absent: a meeting can still be created, but nobody is invited and nothing is sent |
| `TELEGRAM_BOT_TOKEN` · `DISCORD_BOT_TOKEN` | optional | extra delivery channels. Absent is a **NAMED GAP** and blocks no run |
| a file path holding the above as `KEY=VALUE` | optional | any text file — extension not checked. Supplied instead of the values themselves |

**A secret pasted into the chat stays in the conversation log.** When the operator has more than one value
to give, prefer the file path. **No supplied value is ever echoed back**, and presence is reported without
the value.

**Values are stored only on an explicit apply.** Naming a file is a dry run; nothing is written until the
operator says to write it.

## Reporting

> **Tell the operator only what they must DECIDE and what is BLOCKED.** Do not narrate internal reasoning,
> do not explain checks that passed, do not justify what was not done, and do not volunteer a judgement
> that belongs to another stage. **A verdict nobody asked for is noise, and it buries the one line that
> mattered.**

**TWO CARVE-OUTS. The rule above does not suppress either of them.**

- **THE FLOW IS REPORTED — every run, in a few lines, BEFORE the work.** What this stage receives and
  from which skill (two or three lines), what it produces and which skill reads it next (one or two).
  `core/setup.py` prints exactly those lines under *WHAT THIS STAGE RECEIVES, AND FROM WHERE* and *WHAT
  THIS STAGE PRODUCES, AND WHO READS IT NEXT* — **pass them on.** They are neither a decision nor a
  block, and they are **not** narration about internal reasoning: they are the **orientation the
  operator needs in order to act**, and an operator who cannot see where they are in the pipeline
  cannot judge what any later line means. Keep it short — this is not a licence to recite the rest of
  the preflight.
- **NAME SKILLS BY THEIR SKILL NAME when speaking to the operator** — `credential_access_foundation`,
  `meeting_open_and_invite`, `bot_join_and_capture`, `transcribe_captured_audio`, … That name is the
  thing they will actually type. **The `통합 스킬 N` numbers throughout this file are internal
  shorthand between the builder and the vault; they mean nothing to someone receiving this pipeline**,
  and they appear nowhere the person can act on. A number may follow a name in parentheses where it
  genuinely helps — `credential_access_foundation (통합 스킬 1)` — but **a bare number must never
  appear alone**: "통합 1" names nothing.

**THIS COMPOSITE WRITES NO FILE, AND SILENCE IS NOT A FILE.** Every later stage in this pipeline has a
record of its own — a run record, a capture result, a sealed artifact, a trail — and the rule there is
*everything else goes to the record*. **Here there is no record and none is to be created.** The documented
command prints the foundation's whole state as one JSON object; that output IS where the detail lives, and
it is already complete. **Do not author a `foundation_record`, a summary file, a log, or any other artifact
to hold what this section tells you not to say** — an invented file is not restraint, it is the same
narration written somewhere nobody asked for and, unlike the console, it stays on disk. Not saying a thing
means not saying it.

- **A passed check needs no sentence.** A credential that was present, a token that minted, a scope that
  resolved, an endpoint that was found, an MCP surface that declared what was expected — the command's own
  JSON output holds all of it, and **none of it is repeated to the operator in prose**.
- **A MISSING, EXPIRED or REVOKED credential is reported** — one line naming which credential is absent and
  what would unblock it. How the check found it is already in the command's output; do not retell it.
- **A DECISION the operator must make is reported** — a value only they can supply, a scope that cannot be
  justified least-privilege, an app-type or distribution-posture choice — as the decision, with everything
  the decision requires, and without the reasoning that led up to it.
- **Nothing else is reported.** Not the chain position, not which member ran, not the endpoint map's
  lookups, not what the MCP surface declined to declare. **And never a secret value — not to the operator,
  not to the record, not to a log.**

## Interface

- **Input**:
  - Integration credential VALUES entered at the credential hub's single intake surface — Zoom OAuth
    client id/secret + access/refresh tokens, Zoom Meeting SDK key/secret, outbound bot tokens —
    runtime-injected, never embedded.
  - Zoom developer account context (app-creation surface, plan/entitlement facts) to confirm the
    operability envelope against.
  - Environmental: the bound runRoot.
- **Outcome**: a governed credential custody boundary supplying all credentials draw-and-release at call
  time (encrypted at rest, refreshed before expiry, rotation/revocation supported, every access audited,
  no secret value in the concept layer) AND a stood-up app-foundation / MCP access surface built against
  it: decided/created/configured app, least-privilege justified scopes, dated review/distribution
  posture, action-to-endpoint map, and MCP access reading (server, connector, client, plugin).

## Members (invoked UNCHANGED, in dependency order)

1. [INTEGRATION_SECRET_MANAGEMENT](../INTEGRATION_SECRET_MANAGEMENT/SKILL.md) — the credential-custody
   hub; the "enter OAuth/key values" step lands here; supplies all credentials at call time.
2. [ZOOM_BUILD_PLATFORM](../ZOOM_BUILD_PLATFORM/SKILL.md) — decide/create/configure the app foundation;
   holds no live credentials, defers to the hub.
3. [ZOOM_APP_SCOPE_CATALOG](../ZOOM_APP_SCOPE_CATALOG/SKILL.md) — derive least-privilege justified scopes.
4. [ZOOM_APP_MARKETPLACE](../ZOOM_APP_MARKETPLACE/SKILL.md) — assemble review-defence; record posture.
5. [ZOOM_IMPLEMENTATION_ENDPOINT_MAP](../ZOOM_IMPLEMENTATION_ENDPOINT_MAP/SKILL.md) — bind actions to
   documented Zoom surfaces carrying the derived scopes.
6. [ZOOM_MCP_SERVER](../ZOOM_MCP_SERVER/SKILL.md) — read what Zoom's MCP surface declares; route
   undeclared needs to the endpoint map.
7. [ZOOM_MCP_CONNECTOR](../ZOOM_MCP_CONNECTOR/SKILL.md) — place mediation/connectivity concerns; draw
   credentials from the hub at call time.
8. [ZOOM_MCP_CLIENT](../ZOOM_MCP_CLIENT/SKILL.md) — settle what the system may actually do over MCP.
9. [ZOOM_MCP_PLUGIN](../ZOOM_MCP_PLUGIN/SKILL.md) — settle what the system offers a person, carrying
   constraints upward.

## Body (deterministic, single-context; 8 sync finalize-then-read edges)

Each step calls a generated edge invocation skill that invokes the producer, finalizes and reads its
output, then invokes the consumer — atomic skills unchanged:

1. [sync_edge_secret_to_build_invocation_skill](edges/sync_edge_secret_to_build_invocation_skill/SKILL.md)
2. [sync_edge_build_to_scope_invocation_skill](edges/sync_edge_build_to_scope_invocation_skill/SKILL.md)
3. [sync_edge_scope_to_marketplace_invocation_skill](edges/sync_edge_scope_to_marketplace_invocation_skill/SKILL.md)
4. [sync_edge_marketplace_to_endpoint_invocation_skill](edges/sync_edge_marketplace_to_endpoint_invocation_skill/SKILL.md)
5. [sync_edge_endpoint_to_mcpserver_invocation_skill](edges/sync_edge_endpoint_to_mcpserver_invocation_skill/SKILL.md)
6. [sync_edge_mcpserver_to_connector_invocation_skill](edges/sync_edge_mcpserver_to_connector_invocation_skill/SKILL.md)
7. [sync_edge_connector_to_client_invocation_skill](edges/sync_edge_connector_to_client_invocation_skill/SKILL.md)
8. [sync_edge_client_to_plugin_invocation_skill](edges/sync_edge_client_to_plugin_invocation_skill/SKILL.md)

Single linear chain: every edge is sync, there are no parallel groups (async is not applicable) and no
joins.

## Execution layer

Runtime code (all-credential preflight from env, Zoom Server-to-Server OAuth token acquisition, Meeting
SDK JWT signature, MCP access verification, endpoint resolution) lives in `core/`, added to this composite
folder after sealing. The `core/` layer **IS present** and is exactly what runs when this skill is
invoked (preflight → OAuth → verify → scope audit → release). The nine member skills remain deliberately code-free
concept/governance skills. Secrets are runtime-injected and never embedded; credential custody
is draw-and-release (honoring INTEGRATION_SECRET_MANAGEMENT and ZOOM_MCP_CONNECTOR — draw at call time,
scope-minimal, release, never persist); endpoints come from the map (ZOOM_IMPLEMENTATION_ENDPOINT_MAP),
never hardcoded. No Hugging Face / diarization credential is in scope here.

### Files

```
credential_access_foundation/
├── SKILL.md
├── requirements.txt          # stdlib only — no pip install; Python 3.10+
└── core/
    ├── __init__.py
    ├── secrets.py            # custody hub — all creds from env, draw-and-release, never logged
    ├── zoom_auth.py          # Zoom S2S OAuth token
    ├── meeting_sdk.py        # Meeting SDK JWT signature (join-config; does NOT join)
    ├── endpoint_map.py       # action -> Zoom endpoint resolver (source of truth)
    ├── setup.py              # the WHOLE pipeline's prerequisites in one pass — start here on a
    │                         #   machine that has nothing set up. Reports; changes nothing unless
    │                         #   --from-file … --apply is given
    └── zoom_mcp_connect.py   # establish_foundation(): preflight + OAuth + verify + scope
                              #   audit + release
```

### Usage

**START HERE ON A MACHINE THAT HAS NOTHING SET UP.** One command, one pass, the WHOLE pipeline's
prerequisites — not a round per stage:

```bash
python -m core.setup
```

It names every credential the pipeline uses and, for EVERY one of them present or absent, says
**what it is, whether it BLOCKS or is optional, and which stage depends on it**. A row that only
speaks up when it is missing leaves a reader unable to see why the values they already have matter,
or which of the absent ones to chase first. **Where to obtain it** is added only for the ones that
are absent — it is the one line that becomes dead weight once you have the value. It also reports
the runtime dependencies and the output locations, and it lists what is deliberately NOT set up here because it is asked at run time
every run. Nothing is changed; presence is measured and **no secret value is ever read for
reporting, printed, or written to a record.**

Filling it in, when typing `setx` for each is not what you want — put them in one `KEY=VALUE` file
and point at it. **Without `--apply` this is a dry run** that says which governed names the file
supplies and stores nothing; storing a credential on someone's machine is a separate, explicit act:

```bash
python -m core.setup --from-file creds.env --apply
```

`setx` writes to the Windows User registry and does **not** reach a terminal that is already open —
`--apply` also sets them in the running process, but a different terminal needs restarting.

**A green line here is a convenience, never a permission.** This composite governs credentials; it
does not own 통합 스킬 2b's audio library, 3's recognizer or 6's browser, and reporting on them is
not owning them. **Every stage still checks its own prerequisites at run time**, and the stage that
needs a thing is the one entitled to refuse. Nor does a present credential mean an accepted one —
run the command below to actually verify access.

All secrets are injected at run time, never embedded:

```bash
export ZOOM_ACCOUNT_ID=...  ZOOM_CLIENT_ID=...  ZOOM_CLIENT_SECRET=...     # required
export ZOOM_MEETING_SDK_KEY=...  ZOOM_MEETING_SDK_SECRET=...               # bot join (통합 2b)
export TELEGRAM_BOT_TOKEN=...  DISCORD_BOT_TOKEN=...                       # optional (delivery, 통합 8)
```

```python
from core import zoom_mcp_connect, meeting_sdk, secrets

# Preflight every credential + verify the Zoom access relationship, then release.
result = zoom_mcp_connect.establish_foundation()
# -> {"preflight":   {"required": {...}, "readiness": {...}, "ok": bool, "missing": [...]},
#     "ok":          True,                    # the Zoom access relationship verified
#     "account":     {...},                   # what Zoom answered on THIS call
#     "checked_via": "...",                   # the endpoint the check was made through
#     "scope_audit": {"actions": {...}, "granted": [...], "granted_count": int,
#                     "blocked": [...], "all_callable": bool, "limit": "..."},
#     "readiness":   {"zoom_meeting_sdk": bool, "smtp": bool, "telegram": bool, "discord": bool}}
#
# On failure the shape STOPS EARLY rather than growing. Three failure points, each
# returning at the point it failed and computing nothing past it:
#   missing credentials -> {"preflight": {...}, "ok": False, "reason": "missing required …"}
#   token not acquired  -> the same three keys, `reason` from the auth error
#   access not verified -> + "checked_via", and "http_status" when Zoom answered with one
# `scope_audit` and `readiness` appear ONLY on success. A scope audit crosses what an
# action REQUIRES against what the token was GRANTED, so on a token that could not reach
# the account it would describe nothing — and `blocked: []` would read as "every arm is
# callable" on a foundation that is not established. There is no partial success and no
# caveated ok.
#
# `readiness` is PRESENCE, per group, and never a blocker: a False there says a later stage
# still needs a value, not that this foundation failed. `scope_audit.blocked` is the same
# shape one level down — an arm that cannot be called with this credential, reported rather
# than hidden, and `all_callable: False` does not make `ok` False.

# Mint a Meeting-SDK join signature (credential op; the join itself is the collection stage):
cfg = meeting_sdk.build_join_config(meeting_number="84912345678",
                                    passcode="...", display_name="report_bot")

# Presence check only (values never printed):
secrets.preflight()["missing"]   # e.g. [] when all required creds are injected
```

Smoke test (prints status only; no secret values):

```bash
python -m core.zoom_mcp_connect
```

## Links

- identity -> COMPOSITE
- producedBy -> composite_sealing_skill
- usesSkill -> composite_sealing_skill
- compositeEntity -> credential_access_foundation_composite.md
- workflow -> credential_access_foundation_workflow.md
- members ->
  [INTEGRATION_SECRET_MANAGEMENT](../INTEGRATION_SECRET_MANAGEMENT/SKILL.md),
  [ZOOM_BUILD_PLATFORM](../ZOOM_BUILD_PLATFORM/SKILL.md),
  [ZOOM_APP_SCOPE_CATALOG](../ZOOM_APP_SCOPE_CATALOG/SKILL.md),
  [ZOOM_APP_MARKETPLACE](../ZOOM_APP_MARKETPLACE/SKILL.md),
  [ZOOM_IMPLEMENTATION_ENDPOINT_MAP](../ZOOM_IMPLEMENTATION_ENDPOINT_MAP/SKILL.md),
  [ZOOM_MCP_SERVER](../ZOOM_MCP_SERVER/SKILL.md),
  [ZOOM_MCP_CONNECTOR](../ZOOM_MCP_CONNECTOR/SKILL.md),
  [ZOOM_MCP_CLIENT](../ZOOM_MCP_CLIENT/SKILL.md),
  [ZOOM_MCP_PLUGIN](../ZOOM_MCP_PLUGIN/SKILL.md)
- edges ->
  [sync_edge_secret_to_build_invocation_skill](edges/sync_edge_secret_to_build_invocation_skill/SKILL.md),
  [sync_edge_build_to_scope_invocation_skill](edges/sync_edge_build_to_scope_invocation_skill/SKILL.md),
  [sync_edge_scope_to_marketplace_invocation_skill](edges/sync_edge_scope_to_marketplace_invocation_skill/SKILL.md),
  [sync_edge_marketplace_to_endpoint_invocation_skill](edges/sync_edge_marketplace_to_endpoint_invocation_skill/SKILL.md),
  [sync_edge_endpoint_to_mcpserver_invocation_skill](edges/sync_edge_endpoint_to_mcpserver_invocation_skill/SKILL.md),
  [sync_edge_mcpserver_to_connector_invocation_skill](edges/sync_edge_mcpserver_to_connector_invocation_skill/SKILL.md),
  [sync_edge_connector_to_client_invocation_skill](edges/sync_edge_connector_to_client_invocation_skill/SKILL.md),
  [sync_edge_client_to_plugin_invocation_skill](edges/sync_edge_client_to_plugin_invocation_skill/SKILL.md)
- nextSkill: none
- nextInput: none

_Provenance links (identity/producedBy/usesSkill) are written as PLAIN TEXT, not Markdown links, per the
vault convention — they would otherwise dangle out of the package at deploy time. Member and edge-caller
links are in-package Markdown links that resolve within the sealed composite._
