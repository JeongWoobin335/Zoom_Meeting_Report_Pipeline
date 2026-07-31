"""Execution layer for the bot_join_and_capture composite (통합 스킬 2b).

The three member skills stay code-free concept/governance artifacts. This package is the
runtime that carries out what they govern — the DURING-the-meeting half of the run:

- preflight: what this stage NEEDS, before it joins anything — every required input listed
            present or absent, with what it is and what breaks without it; the absent ones
            also say how to supply them. Probes BOTH audio sides, because a missing
            microphone is invisible after the meeting. Reports only: joins nothing, records
            nothing, writes nothing. Run it FIRST: python -m core.preflight
- creds   : credential access (reuses 통합 스킬 1's custody when present; env at call time,
            never embedded). Meeting SDK key/secret ONLY — a Server-to-Server OAuth / REST
            token does not authenticate a join.
- bot_join: mint the Web Meeting SDK join config + a self-contained browser join page
- capture : declare the capture plan (system-audio loopback; no container) for 통합 스킬 3
- session : the BACKGROUND meeting-session runner — Playwright join + auto-consent +
            WASAPI-loopback recording + meeting-end detection -> meeting_audio.wav.
            This is the real capture deliverable; needs the requirements.txt extras.
- run     : write the join page + declare the capture plan, with a RUNTIME PREFLIGHT-STOP

Deliberately NOT here: creating or scheduling a meeting, and sending invitations. Those are
the sibling composite meeting_open_and_invite (통합 스킬 2a), performed earlier — possibly
days earlier. This composite is entered by RESUME against the run that composite opened,
by a process sharing no continuity with the one that opened it.

Bot join uses the Web Meeting SDK in a browser (no Linux container). Required at run time:
ZOOM_MEETING_SDK_KEY / ZOOM_MEETING_SDK_SECRET. If absent, run STOPS and reports what is
missing — nothing is deferred to a rebuild.

Capture output root is injected via MEETING_CAPTURE_DIR so run artifacts do not accumulate
inside the installed skill folder.
"""

# `run`, `session` and `preflight` are imported on demand (`python -m core.run …`,
# `python -m core.session …`, `python -m core.preflight`, or `from core import …`) and
# DELIBERATELY NOT eagerly: importing here a module that a documented command runs as
# `__main__` makes the interpreter load it TWICE — once here, once as `__main__` — which
# printed a RuntimeWarning on top of every documented invocation of this skill. It also
# keeps `import core` free of session's optional deps.
from . import creds, bot_join, capture  # noqa: F401

__all__ = ["creds", "bot_join", "capture", "run", "session", "preflight"]
