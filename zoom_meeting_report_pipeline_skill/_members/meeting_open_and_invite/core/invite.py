"""Invitation dispatch for meeting_open_and_invite (통합 스킬 2a).

Realizes what MEETING_INVITATION_DISPATCH governs: settle the named invitee set and get
each of them the meeting access before the meeting starts — exactly once, in-window, with
the set left readable for the end of the run.

REACH MECHANISM — THREE, ordered strongest-first:

  registrant     `POST /meetings/{id}/registrants`. Zoom issues each named person a UNIQUE
                 join URL and emails it to them. Needs NO mail credential — only the Zoom
                 OAuth credential the custody hub already governs, plus the
                 `meeting:write:registrant` scope. Requires registration to have been
                 enabled AT MEETING CREATION, which `scheduling.create_meeting()` does by
                 default and which CANNOT be turned on afterwards — and enabling it at all
                 is a LICENSED-PLAN feature, so on a Basic account this mechanism does not
                 exist no matter how the meeting was created.
                 Its outcome is VERIFIABLE: `GET /meetings/{id}/registrants` says who is
                 actually registered, so the outcome can be checked rather than asserted.

  smtp           This system composes the invitation itself and hands it to a mail
                 transport. It works on ANY Zoom plan, which is why it sits above
                 zoom_invitees. VERIFIED WORKING 2026-07-26: `smtp.gmail.com:587`,
                 STARTTLS, app-password login, `send_message` returned an EMPTY
                 refused-recipient dict. Viability is exactly one thing — the transport
                 credential is present (the `smtp` group, governed by the custody hub at
                 통합 스킬 1, which owns it because 통합 스킬 8's delivery adapter is its second
                 consumer). It touches NO Zoom write endpoint, so it needs NO Zoom scope.
                 What its success means is bounded by MAIL_ACCEPTANCE_COMMITMENT: an empty
                 refused list means every address was TAKEN ON, never that any was reached.

  zoom_invitees  `PATCH /meetings/{id}` with `settings.meeting_invitees`. Still the weakest,
                 kept for meetings created without registration (typically somebody else's)
                 on a system with no mail credential. Whether mail goes out depends on the
                 HOST ACCOUNT's notification settings, which this step cannot see — so a
                 success here is NOT evidence that anyone was reached, and it is recorded
                 as `no_acknowledgement` rather than as an acceptance, because no transport
                 answered anything.

The ordering below is the method's, not convenience:

  T1 posture   -> the durable record must be writable and the window still open
  T2 mechanism -> check the CHOSEN mechanism's precondition while an alternative is still
                  choosable (registration is a creation-time fact, unfixable from here)
  T3 reference -> send the access as scheduling actually LEFT it, not as it was requested
  T4 keys      -> per-invitee idempotent keys written BEFORE the first send
  T7 send      -> one invitee at a time, window RE-CHECKED before the last send
  T8 record    -> per invitee: the acceptance with its OPEN second branch and its obligated
                  party, and the claim with its subject (an address), its time and its
                  limit — see runstate. Verified where the mechanism allows verification;
                  and "verified" there means present on Zoom's registrant read-back, which
                  is a fact about Zoom's list and not about anyone's mailbox.

Standard library only (`smtplib` and `email` are stdlib).
"""
from __future__ import annotations

import calendar
import json
import time
import urllib.error
import urllib.request

from . import creds, endpoints, runstate

# Ordered by strength of the guarantee they give, strongest first.
MECHANISMS = ("registrant", "smtp", "zoom_invitees")

# Which endpoint-map ACTIONS each mechanism performs. The scopes those actions need are
# the map's to state, never this module's — see endpoints.missing_scopes_for().
# `smtp` is an EMPTY tuple on purpose and not an omission: the mechanism touches no Zoom
# endpoint at all, so it requires NO Zoom scope. A mechanism that needs no permission is
# not the same as one whose permissions were forgotten, and the empty tuple says which.
MECHANISM_ACTIONS: dict[str, tuple[str, ...]] = {
    "registrant": ("add_registrant", "list_registrants"),
    "smtp": (),
    "zoom_invitees": ("update_meeting",),
}


# ---- Zoom calls -------------------------------------------------------------------

def _call(action: str, body: dict | None = None, query: str = "", **params) -> dict:
    """Perform one mapped action. The URL and the method come from the endpoint map —
    no path is typed here, so a map correction reaches this call site automatically."""
    token = creds.get_zoom_token()
    url = endpoints.url_for(action, **params) + query
    data = json.dumps(body).encode() if body is not None else None
    headers = {"Authorization": f"Bearer {token}"}
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data,
                                 method=endpoints.method_for(action), headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read().decode()
        return json.loads(raw) if raw.strip() else {}


def retrieve_meeting(meeting_number: str) -> dict:
    """The meeting AS SCHEDULING LEFT IT — the recoverable settings, not the requested
    ones. This is also how a meeting somebody else scheduled enters the run."""
    m = _call("get_meeting", meetingId=meeting_number)
    settings = m.get("settings", {}) or {}
    return {
        "meeting_number": str(m.get("id")),
        "passcode": m.get("password", ""),
        "join_url": m.get("join_url", ""),
        "topic": m.get("topic"),
        "start_time": m.get("start_time"),
        "duration": m.get("duration"),
        "timezone": m.get("timezone"),
        # approval_type: 0/1 = registration required (registrant path available), 2 = none
        "approval_type": settings.get("approval_type"),
        "registration_enabled": settings.get("approval_type") in (0, 1),
    }


def registered_addresses(meeting_number: str) -> set[str]:
    """Who Zoom actually has as a registrant. This is what lets a per-invitee outcome be
    VERIFIED rather than asserted — the registrant path's real advantage."""
    found: set[str] = set()
    token = None  # paging
    try:
        for _ in range(20):  # bounded; no unbounded paging loop
            q = "?page_size=300" + (f"&next_page_token={token}" if token else "")
            page = _call("list_registrants", query=q, meetingId=meeting_number)
            for r in page.get("registrants", []) or []:
                addr = (r.get("email") or "").strip().lower()
                if addr:
                    found.add(addr)
            token = page.get("next_page_token") or ""
            if not token:
                break
    except urllib.error.HTTPError:
        # Verification unavailable (scope or registration off) — the caller records that
        # the outcome is unverified rather than pretending it was checked.
        return set()
    return found


# ---- T1: the window ---------------------------------------------------------------

def window_open(meeting: dict) -> tuple[bool, str]:
    """Closed only when the meeting can NO LONGER BE JOINED — i.e. after it has ENDED.

    CORRECTION, recorded rather than hidden. This function used to close the window at the
    meeting's START, on the claim that "a late invitation is not late, it is void." THAT
    CLAIM IS WRONG, and it is not merely a code bug: it also lives in the SEALED IDENTITY
    of MEETING_INVITATION_DISPATCH, and on 2026-07-26 it REFUSED A LEGITIMATE SEND.

    Why it is wrong: this pipeline creates meetings with `join_before_host` ON. An
    invitation arriving ten minutes into a sixty-minute meeting still buys the recipient a
    seat for the remaining fifty. The access does not become worthless at the start; it
    becomes worthless at the END. The real far edge is `start_time + duration`.

    The identity is carried UNCHANGED — correcting a minted identity's content is a
    retraction-and-re-mint of its whole chain, a separate act — and the overclaim is
    carried as an OPEN FEEDBACK ITEM for the next pipeline run, exactly as this composite's
    SKILL.md states. The runtime honours the honest rule; the divergence is deliberate and
    is not an accident for a later reader to "fix" back.

    Still closed at the near edge: no meeting reference means there is nothing to invite
    anyone to. Still NOT asserted closed when the start cannot be read — an unreadable
    clock is not evidence that the window shut.
    """
    if not meeting.get("meeting_number"):
        return False, "no meeting reference — nothing to invite anyone to"
    start = meeting.get("start_time")
    if not start:
        return True, "no scheduled start (instant/recurring) — window treated as open"
    try:
        t = time.strptime(start.replace("Z", "GMT"), "%Y-%m-%dT%H:%M:%S%Z")
        starts_at = calendar.timegm(t)  # start_time is UTC; timegm, not mktime
    except (ValueError, OverflowError):
        return True, f"unparsable start_time {start!r} — window not asserted closed"
    try:
        duration = int(meeting.get("duration") or 0)
    except (TypeError, ValueError):
        duration = 0
    now = time.time()
    if now < starts_at:
        return True, f"window open — meeting starts {start}"
    if duration <= 0:
        return True, (f"meeting started {start} but its duration is unknown — the END "
                      "cannot be computed, so the window is NOT asserted closed")
    ends_at = starts_at + duration * 60
    if now < ends_at:
        left = int((ends_at - now) // 60)
        return True, (f"window open — the meeting is UNDER WAY (started {start}, "
                      f"{duration} min): roughly {left} minute(s) left. join_before_host "
                      "is on, so an invitation arriving now still buys a seat")
    return False, (f"window CLOSED — the meeting has ENDED (started {start}, ran "
                   f"{duration} min). It can no longer be joined, which is the only thing "
                   "that actually closes this window")


# ---- T2: mechanism viability ------------------------------------------------------

def mechanism_viable(mechanism: str, meeting: dict) -> tuple[bool, str]:
    """Check the CHOSEN mechanism's precondition NOW, while an alternative is still
    choosable. Discovering this at send time can leave nothing to fall back to.

    TWO independent preconditions per mechanism, and both are checked here rather than
    discovered as an HTTP error mid-send:
      - a MEETING fact (was registration enabled at creation?), fixed and unfixable from
        here; and
      - a CREDENTIAL fact (does the OAuth app carry the scope the call needs?), which the
        custody hub reports from the token response.
    """
    if mechanism == "registrant":
        if not meeting.get("registration_enabled"):
            return False, ("registration was NOT enabled when the meeting was created "
                           f"(approval_type={meeting.get('approval_type')}). This CANNOT be "
                           "enabled from here — it is a scheduling-time decision. For a meeting "
                           "this skill creates, pass registration=True at creation. Note that "
                           "registration is a LICENSED-plan feature: on a Basic account the "
                           "create call rejects it, and this mechanism is unavailable for every "
                           "meeting on that account. That is an entitlement fact, not a fault — "
                           "the `smtp` mechanism below works on any plan.")
        try:
            lacking = endpoints.missing_scopes_for(*MECHANISM_ACTIONS["registrant"])
        except Exception as e:
            return False, f"could not read granted scopes from the credential hub: {str(e)[:120]}"
        if lacking:
            return False, ("registration is on, but the OAuth app lacks the scope(s): "
                           + ", ".join(lacking)
                           + ". Grant them on the Zoom app and re-run; nothing else changes.")
        return True, ("registration enabled at creation AND the registrant scopes are granted "
                      "— Zoom will issue each invitee a unique join URL and email it, and the "
                      "registrant list can be read back to verify who was reached")
    if mechanism == "smtp":
        # ONE precondition, and it is a credential one only. There is no meeting fact to
        # check (this works on any plan and on any meeting) and no Zoom scope to check
        # (no Zoom endpoint is touched). Do NOT ask the endpoint map about it.
        lacking = creds.missing_for(["smtp"])
        if lacking:
            return False, ("the mail transport credential is not injected: "
                           + ", ".join(lacking)
                           + ". It is governed by the custody hub at 통합 스킬 1 (group "
                           "`smtp`), not by this skill. SMTP_PORT is optional and "
                           f"defaults to {creds.DEFAULT_SMTP_PORT}.")
        return True, ("the transport credential is present — this system composes and "
                      "sends the invitation itself. Works on ANY Zoom plan and needs NO "
                      "Zoom scope, because it touches no Zoom endpoint. A positive reply "
                      "will be recorded as the receiver's OPEN obligation, never as "
                      "delivery.")
    if mechanism == "zoom_invitees":
        try:
            lacking = endpoints.missing_scopes_for(*MECHANISM_ACTIONS["zoom_invitees"])
        except Exception as e:
            return False, f"could not read granted scopes from the credential hub: {str(e)[:120]}"
        if lacking:
            return False, ("the OAuth app lacks the scope(s): " + ", ".join(lacking)
                           + " — the meeting cannot be updated with its invitee list.")
        return True, ("available — but delivery depends on the HOST ACCOUNT's email "
                      "notification settings, which this step cannot see. Success here is "
                      "NOT evidence that anyone was reached.")
    return False, f"unknown mechanism {mechanism!r}; expected one of {MECHANISMS}"


def choose_mechanism(meeting: dict, preferred: str | None = None) -> tuple[str | None, list[str]]:
    """Return the first viable mechanism (preferred first, else strongest first), plus the
    reasoning trail."""
    order = ([preferred] if preferred else []) + [m for m in MECHANISMS if m != preferred]
    trail: list[str] = []
    for m in order:
        ok, why = mechanism_viable(m, meeting)
        trail.append(f"{m}: {'VIABLE' if ok else 'not viable'} — {why}")
        if ok:
            return m, trail
    return None, trail


# ---- T7: the per-invitee send -----------------------------------------------------

def _add_registrant(meeting: dict, address: str, name: str) -> str:
    first, _, last = name.partition(" ")
    r = _call("add_registrant",
              {"email": address, "first_name": first or address.split("@")[0],
               "last_name": last or "-"},
              meetingId=meeting["meeting_number"])
    joined = r.get("join_url", "")
    return ("registrant added — Zoom issued a unique join URL and emailed it"
            + (f" ({joined[:60]}…)" if joined else ""))


def compose_invitation(meeting: dict, name: str = "") -> tuple[str, str]:
    """The invitation this system sends on its own behalf: subject + Korean plain-text
    body carrying the topic, the start time, the join URL and the passcode — the four
    things a person needs to actually get in. Values are the meeting AS SCHEDULING LEFT
    IT, never as requested."""
    topic = meeting.get("topic") or "회의"
    start = meeting.get("start_time") or "미정"
    duration = meeting.get("duration")
    when = f"{start}" + (f" (약 {duration}분)" if duration else "")
    greeting = f"{name}님, 안녕하세요." if name else "안녕하세요."
    body = (
        f"{greeting}\n\n"
        f"아래 회의에 초대합니다.\n\n"
        f"  · 주제      : {topic}\n"
        f"  · 시작 시각 : {when}\n"
        f"  · 참여 링크 : {meeting.get('join_url', '') or '(링크 없음)'}\n"
        f"  · 암호      : {meeting.get('passcode', '') or '(없음)'}\n"
        f"  · 회의 번호 : {meeting.get('meeting_number', '')}\n\n"
        f"시작 시각 전에 링크로 입장하실 수 있습니다.\n"
        f"이 메일은 회의 준비 시스템이 자동으로 보냈습니다.\n"
    )
    return f"[회의 초대] {topic}", body


def _send_smtp(meeting: dict, address: str, name: str) -> tuple[bool, str, str]:
    """Hand ONE invitation to the mail transport.

    Returns (accepted, obligated_party, detail). `accepted` is what the transport's reply
    committed the RECEIVER to — nothing more. `obligated_party` is the server that
    answered, bound as a value so the record never has to infer it.

    Verified working 2026-07-26 against smtp.gmail.com:587 with STARTTLS + app-password
    login; `send_message` returned an empty refused-recipient dict.
    """
    import smtplib
    from email.message import EmailMessage

    cfg = creds.smtp_settings()
    subject, body = compose_invitation(meeting, name)
    msg = EmailMessage()
    msg["From"] = cfg["from"]
    msg["To"] = address
    msg["Subject"] = subject
    msg.set_content(body)

    party = f"{cfg['host']}:{cfg['port']}"
    # Gmail displays an app password in groups of four; the spaces are display only and
    # the login fails with them. Normalised at the point of use, not in custody.
    password = "".join(cfg["password"].split())
    with smtplib.SMTP(cfg["host"], cfg["port"], timeout=30) as s:
        s.ehlo()
        s.starttls()
        s.ehlo()
        s.login(cfg["user"], password)
        refused = s.send_message(msg)
    # An EMPTY refused dict means every envelope recipient was TAKEN ON. It is the most
    # success-shaped thing in the transaction and it carries no information about any
    # mailbox — MAIL_ACCEPTANCE_COMMITMENT step 3.
    if address in (refused or {}):
        return False, party, f"transport refused this recipient: {refused[address]}"
    return True, party, ("the transport answered positively for this recipient and took "
                         "on the obligation to deliver OR to report failure; the second "
                         "branch is open")


def _set_invitees(meeting: dict, addresses: list[str]) -> str:
    _call("update_meeting",
          {"settings": {"meeting_invitees": [{"email": a} for a in addresses]}},
          meetingId=meeting["meeting_number"])
    return "invitees recorded on the meeting — delivery is the host account's to perform"


def dispatch(run_id: str, invitees: list[dict], preferred_mechanism: str | None = None,
             return_path_coverage: str | None = None) -> dict:
    """Settle and reach the invitee set for one run.

    `invitees`: [{"email": "...", "name": "..."}, ...] — the named people the run is FOR.
    `return_path_coverage`: the interval DELIVERY_FAILURE_RETURN_PATH's reader was
        demonstrably up for, as a string, supplied from OUTSIDE this composite. That skill
        is an ENTRY PRECONDITION here, not a member: this composite neither holds the
        mailbox nor resolves any open branch. Left absent, every claim records that its
        silence is unqualified — which is the honest thing to record, not a defect.
    Safe to re-run: already-terminal invitees are skipped, never re-sent.
    """
    rec = runstate.load(run_id)
    if rec is None:
        raise RuntimeError(f"no durable record for run {run_id}; open the run first")
    meeting = rec["meeting"]

    # T1 — posture: window open?
    ok, why = window_open(meeting)
    # Note the buckets: `accepted`, not `sent`. Nothing here is named for arrival.
    result: dict = {"run_id": run_id, "window": why, "accepted": [], "unacknowledged": [],
                    "refused": [], "failed": [], "skipped": []}
    if not ok:
        result["ok"] = False
        result["stopped"] = f"STOP before sending — {why}"
        return result

    # T2 — mechanism viability, while an alternative is still choosable
    mechanism, trail = choose_mechanism(meeting, preferred_mechanism)
    result["mechanism_trail"] = trail
    if mechanism is None:
        result["ok"] = False
        result["stopped"] = "STOP — no reach mechanism is viable; nothing was sent"
        return result
    result["mechanism"] = mechanism
    runstate.set_reach_mechanism(run_id, mechanism)

    # T4 — keys BEFORE the first send
    addresses = [i["email"].strip() for i in invitees if i.get("email", "").strip()]
    runstate.mint_invite_keys(run_id, addresses)
    pending = set(runstate.pending_invitees(run_id))
    result["skipped"] = [a for a in addresses if a not in pending]

    to_send = [i for i in invitees if i.get("email", "").strip() in pending]
    if not to_send:
        result["ok"] = True
        result["note"] = "every invitee already had a terminal outcome — nothing re-sent"
        return result

    # zoom_invitees is a single set-the-field call, not a per-invitee send
    if mechanism == "zoom_invitees":
        try:
            detail = _set_invitees(meeting, [i["email"] for i in to_send])
            for i in to_send:
                addr = i["email"].strip()
                # NOT an acceptance. No transport answered: the field was set on the
                # meeting and whether the host account mails anyone is invisible here.
                runstate.record_invite_outcome(run_id, addr, "no_acknowledgement", detail,
                                               coverage=return_path_coverage)
                result["unacknowledged"].append(addr)
        except Exception as e:
            for i in to_send:
                runstate.record_invite_outcome(run_id, i["email"].strip(), "failed",
                                               str(e)[:300], coverage=return_path_coverage)
                result["failed"].append({"email": i["email"].strip(), "error": str(e)[:300]})
        result["ok"] = not result["failed"]
        result["verified"] = False
        result["caveat"] = ("the invitee field was set on the meeting. No transport "
                            "acknowledged anything, so not even acceptance is established "
                            "— this is strictly weaker than the smtp path's `accepted`.")
        result["summary"] = runstate.summary(run_id)
        return result

    # registrant and smtp: per-invitee, each under its own key
    for n, i in enumerate(to_send):
        addr, name = i["email"].strip(), (i.get("name") or "").strip()
        # T7 — re-check the window before the LAST send: it is the one condition here
        # that can stop holding while the work runs.
        if n == len(to_send) - 1:
            still_open, why2 = window_open(meeting)
            result["window_recheck"] = why2
            if not still_open:
                runstate.record_invite_outcome(run_id, addr, "failed",
                                               f"window closed mid-run: {why2}",
                                               coverage=return_path_coverage)
                result["failed"].append({"email": addr, "error": f"window closed: {why2}"})
                break
        try:
            if mechanism == "smtp":
                accepted, party, detail = _send_smtp(meeting, addr, name)
                if accepted:
                    runstate.record_invite_outcome(run_id, addr, "accepted", detail,
                                                   obligated_party=party,
                                                   coverage=return_path_coverage)
                    result["accepted"].append(addr)
                else:
                    runstate.record_invite_outcome(run_id, addr, "refused", detail,
                                                   coverage=return_path_coverage)
                    result["refused"].append({"email": addr, "reason": detail})
            else:
                detail = _add_registrant(meeting, addr, name)
                runstate.record_invite_outcome(
                    run_id, addr, "accepted", detail,
                    obligated_party=(
                        "Zoom's mail system — the registrant was created and Zoom "
                        "undertakes to email this address its unique join URL. Zoom does "
                        "not report a mail failure back to this system, so this open "
                        "branch has NO return path here."),
                    coverage=return_path_coverage)
                result["accepted"].append(addr)
        except Exception as e:
            # One address failing does not stop the others and does not invalidate the set.
            runstate.record_invite_outcome(run_id, addr, "failed", str(e)[:300],
                                           coverage=return_path_coverage)
            result["failed"].append({"email": addr, "error": str(e)[:300]})

    if mechanism == "registrant":
        # T8 — VERIFY, don't assert. Ask Zoom who is actually registered. Note what this
        # verifies: presence on ZOOM'S LIST. That is a fact about Zoom's records, not
        # about any mailbox and not about any person.
        actually = registered_addresses(meeting["meeting_number"])
        if actually:
            unverified = [a for a in result["accepted"] if a.strip().lower() not in actually]
            result["verified"] = not unverified
            result["registered_count"] = len(actually)
            if unverified:
                result["unverified_registrations"] = unverified
                for a in unverified:
                    runstate.record_invite_outcome(
                        run_id, a, "failed",
                        "reported added but absent from Zoom's registrant list on read-back",
                        coverage=return_path_coverage)
                result["accepted"] = [a for a in result["accepted"] if a not in unverified]
                result["failed"] += [{"email": a, "error": "not present on registrant read-back"}
                                     for a in unverified]
        else:
            result["verified"] = False
            result["verify_note"] = ("registrant list could not be read back (scope or "
                                     "registration off) — outcomes are recorded UNVERIFIED")
    else:
        # smtp: there is no read-back that could raise this to true. `false` here is the
        # CORRECT value, not a missing feature — RECIPIENT_REACHABILITY_CLAIM is precisely
        # the reason this slot can be false, and no retry or longer window changes it.
        result["verified"] = False
        result["verify_note"] = ("a mail transport offers no read-back: what was observed "
                                 "is acceptance, and the second branch is open. `verified` "
                                 "is false because the evidence does not support more.")

    result["ok"] = bool(result["accepted"]) and not result["failed"]
    result["summary"] = runstate.summary(run_id)
    return result
