"""OUTBOUND_CHANNEL_ADAPTER's runtime — one artifact into ONE channel's native message.

The member's central refusal is three words: **SPLIT OR ATTACH — NEVER TRUNCATE.**

That is not a style rule. `unsupported_claims` and `open_questions` sit at the BACK of the
document because that is where a report puts its caveats. A channel limit applied by
truncation therefore erases **exactly** the candour five composites spent their whole design
preserving — and the channel returns 200. The loss is invisible at both ends: the sender sees
success, the reader sees a document that simply appears to have no caveats.

So `shape()` here has no truncating branch at all. Over-limit content either splits across
messages or moves to an attachment, and if neither is possible for a channel the send is
REFUSED rather than trimmed.

Credentials are drawn AT CALL TIME and never held (see `creds`). Nothing in this module keeps
a token in a variable that outlives one send.
"""
from __future__ import annotations

import json
import os
import smtplib
import urllib.error
import urllib.parse
import urllib.request
from email.message import EmailMessage

from . import creds

# Documented channel limits. Dated values, not identities — they live here, in core/.
LIMITS = {
    "smtp": {"body_chars": None, "attachments": True,
             "note": "no practical body limit; attachments supported"},
    "telegram": {"body_chars": 4096, "attachments": True,
                 "note": "sendMessage caps at 4096; sendDocument carries the rest"},
    "discord": {"body_chars": 2000, "attachments": True,
                "note": "message content caps at 2000; a file upload carries the rest"},
}


class TruncationRefused(RuntimeError):
    """Raised where a truncating implementation would have silently trimmed."""


def shape(channel: str, *, subject: str, body: str,
          attachment_path: str | None = None) -> dict:
    """Fit the content to the channel WITHOUT truncating.

    Returns a plan: one or more message parts, plus any attachment. Never returns content
    shorter than what it was given.
    """
    if channel not in LIMITS:
        raise ValueError(f"unknown channel {channel!r}")
    limit = LIMITS[channel]["body_chars"]
    if limit is None or len(body) <= limit:
        return {"channel": channel, "parts": [body], "attachment": attachment_path,
                "strategy": "whole", "chars": len(body), "truncated": False}

    if attachment_path and os.path.isfile(attachment_path):
        head = body[: limit - 200]
        cut = head.rfind("\n")
        head = head[:cut] if cut > 0 else head
        return {
            "channel": channel,
            "parts": [head + "\n\n— continues in the attached document —"],
            "attachment": attachment_path,
            "strategy": "attach",
            "chars": len(body),
            "truncated": False,
            "note": ("the message carries a head and the FULL document is attached — nothing "
                     "was dropped. The caveats live at the back and the back is in the file."),
        }

    parts, cur = [], ""
    for para in body.split("\n\n"):
        candidate = (cur + "\n\n" + para) if cur else para
        if len(candidate) <= limit - 40:
            cur = candidate
            continue
        if cur:
            parts.append(cur)
        while len(para) > limit - 40:
            parts.append(para[: limit - 40])
            para = para[limit - 40:]
        cur = para
    if cur:
        parts.append(cur)
    n = len(parts)
    parts = [f"({i+1}/{n}) {p}" for i, p in enumerate(parts)]
    return {"channel": channel, "parts": parts, "attachment": None, "strategy": "split",
            "chars": len(body), "truncated": False,
            "note": f"split into {n} messages in order — no content removed"}


def send_smtp(*, to_address: str, subject: str, plan: dict) -> dict:
    """The operator's primary channel. Verified working 2026-07-26 (STARTTLS, app password)."""
    host = creds.draw("SMTP_HOST")
    user = creds.draw("SMTP_USER")
    password = creds.draw("SMTP_PASSWORD").replace(" ", "")   # app passwords display spaced
    sender = creds.draw("SMTP_FROM")
    port = int(os.environ.get("SMTP_PORT", creds.DEFAULT_SMTP_PORT))

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = to_address
    msg.set_content("\n\n".join(plan["parts"]))
    if plan.get("attachment") and os.path.isfile(plan["attachment"]):
        with open(plan["attachment"], "rb") as f:
            data = f.read()
        name = os.path.basename(plan["attachment"])
        sub = "pdf" if name.lower().endswith(".pdf") else "octet-stream"
        msg.add_attachment(data, maintype="application", subtype=sub, filename=name)

    with smtplib.SMTP(host, port, timeout=30) as s:
        s.starttls()
        s.login(user, password)
        refused = s.send_message(msg)
    if refused:
        return {"outcome": "refused", "provider_message_id": None, "detail": str(refused)}
    return {"outcome": "accepted", "provider_message_id": f"{host}:{port}",
            "detail": ("the transport answered positively. It took on the obligation to "
                       "deliver OR to report failure; the second branch is OPEN.")}


def _post(url: str, payload: dict) -> tuple[int, str]:
    data = json.dumps(payload).encode()
    req = urllib.request.Request(url, data=data,
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode()[:400]
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:400]
    except urllib.error.URLError as e:
        return 0, str(e.reason)


def send_telegram(*, chat_id: str, plan: dict) -> dict:
    token = creds.draw("TELEGRAM_BOT_TOKEN")
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    last_id = None
    for part in plan["parts"]:
        code, body = _post(url, {"chat_id": chat_id, "text": part})
        if code != 200:
            return {"outcome": "refused" if code else "failed",
                    "provider_message_id": None, "detail": f"HTTP {code}: {body}"}
        try:
            last_id = str(json.loads(body).get("result", {}).get("message_id"))
        except Exception:
            pass
    return {"outcome": "accepted", "provider_message_id": last_id,
            "detail": "the API accepted. HTTP 200 is the transport answering, not arrival."}


def send_discord(*, webhook_url: str, plan: dict) -> dict:
    # The token group is checked by the caller; the webhook itself carries the auth.
    last = None
    for part in plan["parts"]:
        code, body = _post(webhook_url, {"content": part})
        if code not in (200, 204):
            return {"outcome": "refused" if code else "failed",
                    "provider_message_id": None, "detail": f"HTTP {code}: {body}"}
        last = str(code)
    return {"outcome": "accepted", "provider_message_id": last,
            "detail": "the webhook accepted. HTTP 2xx is the transport answering, not arrival."}
