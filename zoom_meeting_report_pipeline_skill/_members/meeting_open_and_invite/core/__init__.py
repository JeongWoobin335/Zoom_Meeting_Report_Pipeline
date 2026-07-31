"""Execution layer for the meeting_open_and_invite composite (통합 스킬 2a).

The six member skills stay code-free concept/governance artifacts. This package is the
runtime that carries out what they govern — the BEFORE-the-meeting half of the run:

- preflight : what this stage NEEDS, before it opens anything — every required input listed
              present or absent, with what it is and what breaks without it; the absent ones
              also say how to supply them, in chat or from a file. It shows the invitee list
              so it can be CONFIRMED, which is not the same as confirming it. Reports only:
              creates nothing, sends nothing, writes no record. Run it FIRST:
              python -m core.preflight
- creds     : credential access (reuses 통합 스킬 1's custody when present; env at call
              time, never embedded). TWO groups, BOTH governed by the hub at 통합 스킬 1 and
              neither owned here: `zoom_oauth` (blocking — scheduling and the Zoom reach
              mechanisms) and `smtp` (mechanism-dependent — the invitation this system
              composes and sends itself). The mail transport is the hub's because it has a
              SECOND consumer, the email delivery adapter at 통합 스킬 8; its values are
              drawn through the hub's own secrets.draw().
- endpoints : action -> endpoint + required scopes, resolved from 통합 스킬 1's endpoint map
              (ZOOM_IMPLEMENTATION_ENDPOINT_MAP). No path and no scope name is typed at a
              call site, so a correction to the map reaches every caller at once. A local
              fallback carries the same rows for standalone runs, and says which is in use.
- scheduling: create the Zoom meeting via REST (meeting number + passcode)
- runstate  : the durable per-run record — mints the run id, binds it to the meeting
              reference, and writes BEFORE the first external act, so a process sharing
              no continuity with this one can resume or audit it. Holds the per-invitee
              idempotent keys that make exactly-once real rather than aspirational, and
              holds each outcome in the shape the two newest members require: an
              acceptance as the RECEIVER'S OPEN two-branch obligation with its obligated
              party bound as a value, and a claim whose SUBJECT IS AN ADDRESS, bounded by
              a time, carrying its limit. `delivered` and "the person was reached" are
              UNREPRESENTABLE — no field, no default, no blank that reads as either.
- invite    : settle the invitee set and reach each person — window check, mechanism
              viability, per-invitee send under key, honest per-invitee record. THREE
              mechanisms, strongest first: `registrant` (Zoom emails a unique join URL;
              needs registration enabled at creation, a Licensed-plan feature, and the
              registrant scopes; read-back verifiable), `smtp` (this system composes and
              sends the invitation itself — works on ANY Zoom plan, needs NO Zoom scope,
              verified working 2026-07-26), `zoom_invitees` (weakest; nothing acknowledges
              anything). The invitation WINDOW closes at the meeting's END, not its start:
              with join_before_host on, an invitation arriving mid-meeting still buys a
              seat. See invite.window_open() for the correction and the open feedback item
              it carries against MEETING_INVITATION_DISPATCH's sealed identity.
- run       : orchestrate the above with a RUNTIME PREFLIGHT-STOP

Deliberately NOT here: the Meeting SDK key/secret, the join page, and any capture. Joining
and recording are the sibling composite bot_join_and_capture (통합 스킬 2b), invoked at
meeting time against the run opened here — a different half, a different credential, and
possibly a different day. Also NOT here: holding or reading the return-path mailbox. That
is DELIVERY_FAILURE_RETURN_PATH, an ENTRY PRECONDITION of this composite rather than a
member — it runs on a different clock, and no open branch is resolved here.

Required at run time: Zoom OAuth (ZOOM_ACCOUNT_ID / ZOOM_CLIENT_ID / ZOOM_CLIENT_SECRET,
with the meeting:write scope). If absent, run STOPS and reports what is missing — nothing
is deferred to a rebuild. The `smtp` group is optional and is reported, never blocking:
its absence removes one reach mechanism, it does not stop the run.
"""

# `run` and `preflight` are DELIBERATELY NOT eagerly imported. Each is a module the
# documented commands execute as `__main__` (`python -m core.run ...`,
# `python -m core.preflight`), and importing one from the package `__init__` makes the
# interpreter load it TWICE — once here, once as `__main__` — which emits a RuntimeWarning
# on every documented invocation of this skill. `from core import run` still works: that
# statement imports the submodule directly.
from . import creds, endpoints, scheduling, runstate, invite  # noqa: F401

__all__ = ["creds", "endpoints", "scheduling", "runstate", "invite", "run", "preflight"]
