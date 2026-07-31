"""Execution layer for the approve_and_deliver_report composite (통합 스킬 7+8).

The four member skills stay code-free concept/governance artifacts. This package is the
runtime that carries out what they govern — the stage AFTER the report exists and BEFORE
nothing, because this composite is the pipeline's terminus.

- creds      : credential access. Resolved AT CALL TIME from credential_access_foundation
               (통합 스킬 1) and NEVER held. `smtp` is the operator's main channel; the
               `telegram` and `discord` groups are optional and their absence is a NAMED
               GAP, never a block.
- recipients : the recipient set is NOT re-elicited here. It was settled by
               meeting_open_and_invite (통합 스킬 2a) and lives in that skill's durable run
               record, keyed by address.
- approval   : HUMAN_REVIEW_APPROVAL_GATE's runtime — write the approval record BEFORE
               routing, read it back, and refuse dispatch entry if it cannot be read.
- sendkey    : the idempotent send key. COMPUTED, PERSISTED, and checked before every send.
- channels   : OUTBOUND_CHANNEL_ADAPTER's runtime — render into one channel's native
               message and send within its limits. SPLIT OR ATTACH, NEVER TRUNCATE.
- dispatch   : MEETING_OUTPUT_DELIVERY_DISPATCH's runtime — destination selection and
               per-destination state, exactly once.
- trail      : ZOOM_MEETING_AI_REPORT_AUDIT_TRAIL's runtime — the seven answers assembled
               over resolvable paths, and one named gap category per rupture.
- preflight  : the RUN PREFLIGHT surface — every input this stage needs, present or absent,
               what each is for and how to supply the missing ones. It MEASURES AND REPORTS:
               it opens no transport, approves nothing, sends nothing, writes nothing, prints
               no credential value, touches the send-key store only to read whether it exists
               and can be read, and never pre-answers the reviewer's decision.
- run        : orchestrate the above with a preflight-stop.

THE CONSTRAINT THIS PACKAGE EXISTS TO HONOUR

**One owning context is NOT one persistent store.** The composite runs in a single owning
context, and it would be easy to read that as permission to hold state in the process. It is
not. An idempotent key that lives only in an inference context is not idempotent on a retry
from a new one — the second run recomputes nothing, finds nothing, and sends again to a real
person. So `sendkey` writes to disk before the send and reads from disk before deciding.

WHAT THIS PACKAGE MAY NOT DO, IN ITS OWN WORDS

- **Never hold a credential.** Draw it at the call, use it, drop it. The members forbid
  holding and an agent context is a place things are held.
- **Never truncate.** `unsupported_claims` and `open_questions` sit at the BACK of the
  document. A 2000-character channel limit applied by truncation erases exactly the candour
  five composites preserved — and returns 200.
- **Never treat an absent token as a skipped destination.** `queued`/`sent`/`failed` have no
  value for a destination never attempted for want of a credential. That is a continuity
  rupture and gets a named gap.
- **Never write `delivered`.** The subject of a delivery claim is an ADDRESS, acceptance is
  the receiving server's OPEN two-branch obligation, and **HTTP 200 is not evidence of
  arrival.** This vocabulary was fixed by 2a's invitation send and is inherited whole.
- **Never treat the absence of a refusal as an approval.** Default-closed is the gate's whole
  content; implementing it as "no rejection means yes" inverts the member.

THE HONEST LIMIT

This composite's irreversible act leaves the same external trace whether the discipline ran
or not — the message arrives either way. **The evidence it ran is what it did NOT send**: the
artifact held while waiting for a human, the destination not tried twice, the message split
rather than truncated, the channel named rather than silently skipped, the gap recorded.

Requires no third-party package for the email path — `smtplib` and `email` are stdlib.
`urllib` carries the Telegram and Discord arms. Secrets are injected at run time.
"""

from . import (creds, recipients, approval, sendkey, channels, dispatch, trail,  # noqa: F401
               preflight)

__all__ = [
    "creds", "recipients", "approval", "sendkey", "channels", "dispatch", "trail",
    "preflight", "run",
]

# `run` is DELIBERATELY NOT eagerly imported. It is the module the documented command
# executes as `__main__` (`python -m core.run`); importing it here loads it twice and emits
# a RuntimeWarning on the skill's own invocation. `from core import run` still works.
