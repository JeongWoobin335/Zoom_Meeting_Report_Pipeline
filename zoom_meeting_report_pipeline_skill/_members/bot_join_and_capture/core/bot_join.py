"""In-meeting bot join via the Zoom Web Meeting SDK (browser) — no Linux container.

`build_join_config()` mints the credential-derived join config (Meeting SDK HS256
signature). `write_join_page()` writes a SELF-CONTAINED HTML page that loads the Zoom
Web Meeting SDK and joins the meeting as a named participant when opened in a browser.
Opening that page locally is what puts the bot into the meeting (it appears in the
participant list); capture then runs alongside (see capture.py).

This mirrors the proven Windows approach (Web Meeting SDK in a browser) — no native
SDK, no container. Standard library only. Requires ZOOM_MEETING_SDK_KEY/SECRET.
"""
from __future__ import annotations

import json
import os
import re

from . import creds


def meeting_number_from(url_or_number: str) -> str:
    """Extract the meeting number from a Zoom join URL (…/j/<number>?…) or a raw
    number/string. Returns the digits, or '' if none found."""
    s = (url_or_number or "").strip()
    m = re.search(r"/j/(\d+)", s)
    if m:
        return m.group(1)
    return re.sub(r"\D", "", s)

# Web Meeting SDK (embedded / Component View) — same major the proven system used.
_SDK = "https://source.zoom.us/4.0.5/zoom-meeting-embedded-4.0.5.min.js"
_VENDOR = [
    "https://source.zoom.us/4.0.5/lib/vendor/react.min.js",
    "https://source.zoom.us/4.0.5/lib/vendor/react-dom.min.js",
    "https://source.zoom.us/4.0.5/lib/vendor/redux.min.js",
    "https://source.zoom.us/4.0.5/lib/vendor/redux-thunk.min.js",
    "https://source.zoom.us/4.0.5/lib/vendor/lodash.min.js",
]


def build_join_config(meeting_number: str, passcode: str,
                      display_name: str = "report_bot", role: int = 0) -> dict:
    """The credential-derived config the Web Meeting SDK consumes to join."""
    return {
        "sdkKey": creds._env("ZOOM_MEETING_SDK_KEY"),
        "signature": creds.meeting_sdk_signature(meeting_number, role=role),
        "meetingNumber": str(meeting_number),
        "password": passcode,
        "userName": display_name,
    }


def _page_html(config: dict) -> str:
    vendor_tags = "\n".join(f'<script src="{u}"></script>' for u in _VENDOR)
    cfg = json.dumps(config)
    return f"""<!doctype html>
<html lang="ko">
<head><meta charset="utf-8"><title>report_bot join</title></head>
<body>
<div id="consent" style="background:#fff3cd;border:1px solid #ffe08a;border-radius:6px;padding:10px 12px;margin:0 0 10px;font-family:sans-serif;font-size:14px;line-height:1.55;color:#5c4300">
  ⚖️ 이 페이지는 <b id="botname">report_bot</b> 이름의 <b>기록용 봇</b>을 이 회의에 참가시킵니다.
  본인 외 다른 참가자가 있다면 <b>녹음 고지·동의</b>가 필요합니다.
  <span style="opacity:.8">· This page joins a recording bot as a visible participant — notify participants and obtain consent before recording.</span>
</div>
<div id="zmmtg-root"></div>
<div id="av"></div>
<pre id="log">joining…</pre>
{vendor_tags}
<script src="{_SDK}"></script>
<script>
  const cfg = {cfg};
  window.__joined = false; window.__ended = false; window.__error = false; window.__status = 'init';
  const log = (m) => {{ document.getElementById('log').textContent = m; window.__status = m; }};
  document.getElementById('botname').textContent = cfg.userName;
  // Auto-accept the recording-consent prompt. The operator consents by launching this
  // session and is responsible for notifying other participants (the bot is visible).
  const AGREE = ['확인','계속','I Agree','Agree','Continue','Got it','OK'];
  const LEAVE = ['회의 나가기','나가기','Leave','Leave Meeting'];
  setInterval(() => {{
    for (const b of document.querySelectorAll('button,[role=button]')) {{
      const t = (b.textContent||'').trim();
      if (!t || LEAVE.includes(t)) continue;
      if (AGREE.includes(t)) {{ b.click(); break; }}
    }}
  }}, 1500);
  const client = ZoomMtgEmbedded.createClient();
  client.init({{ zoomAppRoot: document.getElementById('av'), language: 'ko-KR', patchJsMedia: true }})
    .then(() => client.join({{
        sdkKey: cfg.sdkKey, signature: cfg.signature,
        meetingNumber: cfg.meetingNumber, password: cfg.password, userName: cfg.userName
    }}))
    .then(() => {{ window.__joined = true; log('joined as ' + cfg.userName + ' (meeting ' + cfg.meetingNumber + ')'); }})
    .catch((e) => {{ window.__error = true; log('join failed: ' + JSON.stringify(e)); }});
  try {{
    client.on('connection-change', (p) => {{
      if (p && (p.state === 'Closed' || p.state === 'Fail')) {{ window.__ended = true; log('meeting ended/left'); }}
    }});
  }} catch (e) {{}}
</script>
</body>
</html>
"""


def write_join_page(config: dict, out_path: str) -> str:
    """Write the self-contained join page. Open it in a browser to have the bot join."""
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(_page_html(config))
    return os.path.abspath(out_path)
