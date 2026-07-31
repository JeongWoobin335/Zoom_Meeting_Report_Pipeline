"""The line-break setting — chosen here, which is the ONLY moment it is catchable.

Member 2 (KOREAN_TEXT_LINE_BREAKING) fires at two moments, and the second is the one this module
is: *the moment an overflow is about to be fixed by a break setting.* Once the setting is in the
stylesheet the damage is indistinguishable from correct output — a broken syllable block looks like
a syllable block, and nothing downstream reports it.

THE THREE POSITIONS, and which are permitted:

    between words             PERMITTED — Korean uses spaces, unlike Chinese and Japanese
    between syllable blocks   PERMITTED — common in fully justified text
    INSIDE a syllable block   FORBIDDEN — KS X 1026 exists to prevent exactly this

Korean also does NOT hyphenate at line ends. That is not a style preference here; it is what the
sources state about the language.

WHY `word-break: break-all` IS REFUSED, and the refusal survives NFC normalisation.

`break-all` means *break between any two characters*. On NFC text that lands between syllable
blocks, which is a permitted position — so the naive reading is that normalisation makes it safe.
It does not, for two reasons that have nothing to do with Hangul's encoding:

  1. `break-all` is not scoped to Hangul. The same declaration breaks Latin words mid-word, URLs
     mid-token and identifiers mid-name, everywhere in the document. It is a global setting reached
     for to fix one local overflow.
  2. It removes the pressure that should have gone to member 3. An overflow is a LAYOUT problem,
     and member 3's three doors are the authorised answers to a layout problem. `break-all` answers
     it by changing how the text reads, which is the one direction neither member permits.

So: this stage never emits `break-all`, and an overflow that survives the permitted setting is
routed to core/pressure.py, not to a stronger break rule.

WHY `word-break: auto-phrase` IS ALSO REFUSED. It is one engine's feature (Chrome 119+, machine
phrase segmentation), and this stage deploys that engine. Adopting it would make the document's
line breaking depend on the version of the browser that happened to render it — the document would
break differently elsewhere, and nothing in the file would say so.

THIS MODULE PRODUCES A SETTING. It does not decide a column width, a font size or a page geometry:
member 2 stops at the identification and removes an option rather than producing those.
"""
from __future__ import annotations


class BreakSettingRefused(Exception):
    """A refused break setting was requested. Raised rather than downgraded."""


# Refused by name. The value is what a caller would have written; the reason is why it is not here.
REFUSED = {
    "break-all": (
        "breaks between any two characters, document-wide and unscoped to Hangul — it answers a "
        "layout problem by changing how the text reads, and it takes the pressure that belongs to "
        "the three doors"
    ),
    "auto-phrase": (
        "one engine's phrase segmentation (Chrome 119+), and this stage deploys that engine — the "
        "document would break differently elsewhere and nothing in the file would say so"
    ),
    "break-word": (
        "the deprecated alias of the same behaviour; refused for the same reason as break-all"
    ),
}

# What this stage emits instead.
#   word-break: keep-all      -> break between WORDS. The Korean-appropriate default: it honours
#                                the spaces the language actually has.
#   overflow-wrap: normal     -> do NOT introduce an emergency break inside a run. An unbreakable
#                                run that overflows is a layout PRESSURE, and pressure has doors.
#   hyphens: none             -> Korean does not hyphenate at line breaks.
#   line-break: strict        -> apply the strict CJK boundary rules (kinsoku): a comma or full stop
#                                may not open a line, an opening bracket may not be stranded at the
#                                end of one.
PERMITTED_SETTING = {
    "word-break": "keep-all",
    "overflow-wrap": "normal",
    "hyphens": "none",
    "line-break": "strict",
}


def choose(requested: str | None = None) -> dict:
    """Settle the break setting. THIS is member 2's second moment.

    `requested` is whatever a caller wants to set. A refused value raises here rather than being
    silently replaced, because a caller who asked for `break-all` and got `keep-all` without being
    told would keep asking, and would conclude the setting does not matter.
    """
    if requested:
        key = requested.strip().lower()
        for bad, why in REFUSED.items():
            if bad in key:
                raise BreakSettingRefused(
                    f"`word-break: {bad}` is refused here — {why}. An overflow that survives "
                    f"`keep-all` is a layout pressure: route it through core/pressure.py's three "
                    f"doors, not through a stronger break rule."
                )
    return dict(PERMITTED_SETTING)


def css(setting: dict | None = None) -> str:
    s = setting or PERMITTED_SETTING
    return "\n".join(f"  {k}: {v};" for k, v in s.items())


def audit(stylesheet: str) -> list[str]:
    """Read a finished stylesheet back and report any refused value that reached it.

    A second look at the same question, because the setting can enter from somewhere other than
    `choose()` — a hand-edited form, an inherited rule, a copied snippet. Finding it here is late
    but still before the render.
    """
    found = []
    low = stylesheet.lower()
    for bad, why in REFUSED.items():
        if bad in low:
            found.append(f"`{bad}` present in the stylesheet — {why}")
    return found
