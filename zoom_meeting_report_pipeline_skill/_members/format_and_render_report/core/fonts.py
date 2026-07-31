"""Font selection, and whether the chosen font can draw THIS document's characters.

TWO DIFFERENT QUESTIONS, kept apart because they belong to different members and have different
answers:

  COVERAGE       — can the renderer draw these characters with this font?
                   If not, the glyphs come out as tofu boxes (□□□) and are baked into the PDF for
                   every reader. Nobody downstream can repair it. This is a LOSS question and it
                   belongs to member 1's territory: asked BEFORE the render, because afterwards the
                   artifact does not encode the difference between a box that was drawn and a box
                   that was meant.

  SELF-SUFFICIENCY — does the produced file carry the glyph program, a subset of it, drawing
                   procedures for each glyph, or only a reference by name?
                   That is member 4's axis, it is read from the finished PDF, and it is a STATE and
                   never a fault. It lives in core/embedding.py and is NOT this module's question.

Confusing them is easy and consequential: a fully embedded font can still be missing the character
you needed, and a font with perfect coverage can be merely referenced.

HOW COVERAGE IS MEASURED HERE — in the render engine, not in a font file.

The question is not "does this font's cmap contain U+D6C8" but "will THIS renderer draw a real
glyph for that character", and the renderer is the only authority on the second. So the probe runs
inside the same Chromium that will produce the PDF, and it measures the ONE outcome that matters:

    does this character come out as a TOFU BOX?

Each character is DRAWN and its bitmap hashed, then compared against the bitmap of code points that
have a glyph in no font (Unicode noncharacters). Same bitmap means the same box was drawn — the
character will be tofu on the page, baked into the PDF for every reader.

TWO REJECTED METHODS, recorded because both are the obvious one and both are wrong:

  * Comparing the candidate family against a deliberately NONEXISTENT family. An unknown family
    name falls back to the system default, and on a Korean Windows that default IS one of the
    candidates — so every character matched and a font that demonstrably renders Korean was
    reported as covering nothing. It measured which font the engine chose, not whether a glyph
    exists.
  * Comparing WIDTHS against a no-glyph reference. In a CJK font the `.notdef` box has the same
    FULL-WIDTH advance as a Hangul syllable, so a real glyph and a tofu box measure identically.
    Three installed Korean fonts were reported as drawing nothing but boxes. What a glyph and a box
    never share is their pixels, which is why the probe draws.

That distinction is kept rather than smoothed over: WHICH family draws is a typeface-identity
question, reported in the run record as `family_resolved` and never a reason to stop — see (a) and
(b) below, where both the measurement and its prominence turned out to be wrong. WHETHER a glyph
exists is the loss question, and it is the only one that can stop a run, because a substituted
typeface is visible to the reader and a tofu box is not recoverable by anyone downstream.

This also keeps the stage at ZERO new dependencies — no font library is installed.

FONT CHOICE IS A DATED RUNTIME SETTING, like 통합 스킬 3's checkpoint. It is not an identity
question and is not treated as one. What is NOT a mere setting is the coverage check above.

TWO THINGS THIS MODULE GOT WRONG, AND WHAT IT DOES NOW.

(a) `family_resolved` WAS DECIDED FROM ONE CHARACTER — `chars.find(c => c.trim())`, i.e. the first
    of the document's characters in sorted order. Sorted order puts digits and brackets first, and a
    digit is drawn near-identically by most families. So the probe compared the named family's `0`
    against the fallback's `0`, found the same pixels, and reported *the engine substituted another
    family* for a family that was drawing the whole document perfectly well. It was a false-negative
    generator, and it generated one: on that signal the operator's agent moved off Malgun Gothic
    (static, subsets cleanly as CID) onto Noto Sans KR (a VARIABLE font on this machine), which
    Chromium cannot subset as CID — so it emitted Type3 outlines instead and the file went from
    ~86 KB to 452 KB. A signal documented as *never a reason to stop* had become the reason for the
    choice.

    It is now decided from a MEANINGFUL SAMPLE: up to a dozen of the document's own LETTERS, Hangul
    preferred, digits and punctuation excluded. And measuring it properly exposed that the METHOD
    was also broken, not only the sample. The comparison is against what an IMPOSSIBLE family name
    falls back to — and on this machine that fallback IS Malgun Gothic, the system default. So a
    matching bitmap does not mean the named family was substituted; it means the named family and
    the default are the same family. Measured over twelve Hangul syllables, Malgun Gothic still
    came out "substituted", because it was compared against itself.

    That is not fixable by sampling harder. The comparison is one-directional and is now reported
    as one: DIFFERENT bitmaps PROVE the named family drew; IDENTICAL bitmaps prove nothing at all.
    So the verdict is `proven_drawn` or `unproven`, never `substituted` — and the question a reader
    actually wants answered, *is this family even on this machine*, is answered separately and
    reliably from the installed font files' own `name` tables (see `installed` below).

(b) IT WAS THE MOST PROMINENT THING PRINTED. Documented as never a reason to stop, and printed at
    the end of every candidate line where a reader looking for a reason to choose finds it first.

    THE CALL: it is dropped from the human-facing output and kept in the run record only. The
    argument is the vault's reporting convention — tell the operator what they must DECIDE and what
    is BLOCKED — and a one-directional typeface-identity signal that cannot stop a run and cannot
    even distinguish its two interesting cases is neither. It stays in the record because it is
    true, cheap, and occasionally the thing that explains a surprise; it is printed nowhere,
    because everything printed beside a font name gets read as a reason to pick a different one,
    and that is precisely what happened.

    WHAT REPLACES IT ON THE PROBE'S OUTPUT is the fact the reader was actually reaching for:
    whether the family is INSTALLED AT ALL. That is decision material by definition — the probe
    exists to inform a font choice — it is reliable, it is measured from the font files rather
    than inferred from pixels, and it does not masquerade as a defect in a family that is present.

WHAT IS PRINTED INSTEAD, because it IS a decision: whether the chosen family is a VARIABLE font.
Chromium's print path cannot emit a variable font as a CID subset; it falls back to Type3 glyph
procedures, which inflates the file several-fold and leaves the text carrying no typeface identity
(see core/embedding.py, which now names that position). A static member of the same family avoids
it. That is measured, not guessed: the installed font files' own `name` tables are read to find the
family, and an `fvar` table in a matching file is what makes it variable. Header-and-table-directory
reads out of files already on disk — stdlib `struct`-free byte slicing, NO font library, and the
stage stays at zero new dependencies.
"""
from __future__ import annotations

import os

# Families probed when the caller names none. A CANDIDATE LIST, not a ranking and not a
# recommendation: each is tested against the actual document and the first that covers it is used.
# The list exists so a caller need not know what is installed; naming a family explicitly always
# wins over it. A VARIABLE family in this list is reported, not skipped: this module reads states
# and grades none, and `select` takes the first family that COVERS the document — which is why the
# default path on a Windows machine lands on the static Malgun Gothic without needing a rule.
CANDIDATES = [
    "Malgun Gothic",     # Windows Korean default
    "Noto Sans KR",
    "NanumGothic",
    "Apple SD Gothic Neo",
    "Source Han Sans KR",
    "Gulim",
    "Batang",
]

# The generic tail, appended to whatever family is chosen. A fallback is not coverage — it is what
# draws the character when the chosen family does not, and the probe below is what tells the two
# apart.
GENERIC_TAIL = "sans-serif"

# Code points that have NO glyph in any font — Unicode noncharacters, permanently unassigned.
# Whatever the engine draws for these is its tofu box, and that width is the reference.
_NO_GLYPH = ["￿", "￾", "\U0010FFFF"]

# A family name that cannot exist. Used ONLY to observe what the engine falls back to, never as a
# coverage reference — see the module docstring for why that comparison is invalid.
_ABSENT = "__no_such_font_family_zzq__"


class NoCoveringFont(Exception):
    """The document's characters cannot be drawn. Raised BEFORE the render."""


_PROBE_JS = """
(args) => {
  const { families, chars, noGlyph, absent, sample } = args;
  const S = 40;
  const cv = document.createElement('canvas');
  cv.width = S; cv.height = S;
  const ctx = cv.getContext('2d', { willReadFrequently: true });

  // A glyph's BITMAP, hashed. Width comparison cannot be used here: in a CJK font the .notdef
  // box has the same full-width advance as a Hangul syllable, so a real glyph and a tofu box
  // measure identically. What they never share is their pixels.
  const shape = (stack, ch) => {
    ctx.clearRect(0, 0, S, S);
    ctx.font = '32px ' + stack;
    ctx.textBaseline = 'top';
    ctx.fillStyle = '#000';
    ctx.fillText(ch, 2, 2);
    const d = ctx.getImageData(0, 0, S, S).data;
    let h = 5381, ink = 0;
    for (let i = 3; i < d.length; i += 4) {          // alpha channel only
      const a = d[i] > 8 ? 1 : 0;
      if (a) ink++;
      h = ((h * 33) ^ (a ? i : 0)) >>> 0;
    }
    return { h: h, ink: ink };
  };

  const out = {};
  for (const fam of families) {
    const stack = '"' + fam + '", sans-serif';
    const tofu = new Set(noGlyph.map(c => shape(stack, c).h));   // whatever a no-glyph draws
    const missing = [];
    for (const ch of chars) {
      const s = shape(stack, ch);
      // Same bitmap as a code point that has a glyph in no font => the reader sees that box.
      // Zero ink for a non-space character => nothing was drawn at all.
      if (tofu.has(s.h) || s.ink === 0) missing.push(ch);
    }
    // Did the NAMED family draw? Decided over a SAMPLE of the document's own letters, never over
    // one character: many families draw a digit or a bracket identically, so a single-character
    // comparison is a false-negative generator.
    //
    // ONE-DIRECTIONAL, and read as such by the caller: a sampled letter that DIFFERS from what an
    // impossible family name falls back to proves the named family drew. Letters that all MATCH
    // prove nothing, because the fallback is the system default and the system default may BE the
    // named family — which on this machine it is.
    let differing = 0;
    for (const ch of sample) {
      if (shape(stack, ch).h !== shape('"' + absent + '", sans-serif', ch).h) differing++;
    }
    out[fam] = {
      missing: missing,
      differs_from_fallback: sample.length ? (differing > 0) : null,
      resolution_sample: sample.length,
      resolution_differing: differing,
    };
  }
  return out;
}
"""


def _resolution_sample(chars, limit: int = 12) -> list[str]:
    """The characters `family_resolved` is decided over. LETTERS, and preferably Hangul.

    Digits, punctuation, brackets and whitespace are excluded on purpose: those are exactly the
    characters different families draw identically, and a comparison over them answers *are these
    two families both able to draw a zero* rather than *did the family I named draw*. Hangul first
    because this is a Korean document and a Korean typeface's syllables are where two families
    visibly differ; other letters after it, so a Latin-only document is still decidable.
    """
    hangul = [c for c in chars if 0xAC00 <= ord(c) <= 0xD7A3]
    other = [c for c in chars if c.isalpha() and not (0xAC00 <= ord(c) <= 0xD7A3)]

    def spread(seq: list[str], n: int) -> list[str]:
        if len(seq) <= n:
            return seq
        step = len(seq) / float(n)
        return [seq[int(i * step)] for i in range(n)]

    picked = spread(hangul, limit)
    if len(picked) < limit:
        picked += spread(other, limit - len(picked))
    return picked


def probe(page, families: list[str], chars: set[str]) -> dict[str, dict]:
    """Measure inside the live render engine. Returns family -> {missing, resolved, …}."""
    ordered = sorted(c for c in chars if c.strip())
    if not ordered:
        # Nothing was measured, so nothing is claimed: None is undetermined, and it is not the
        # same value as "the named family drew".
        return {f: {"missing": [], "differs_from_fallback": None, "resolution_sample": 0,
                    "resolution_differing": 0} for f in families}
    return page.evaluate(_PROBE_JS, {"families": families, "chars": ordered,
                                     "noGlyph": _NO_GLYPH, "absent": _ABSENT,
                                     "sample": _resolution_sample(ordered)})


# ---------------------------------------------------------------------------------------------
# Is the chosen family a VARIABLE font? Read out of the installed files themselves.
#
# No font library, no new dependency: an sfnt file begins with a table directory, and everything
# needed is two short reads — the `name` table for the family names the file declares, and the
# presence of `fvar` for whether it carries variation axes. Filename heuristics were rejected: the
# Windows file for Malgun Gothic is `malgun.ttf`, which contains no part of its family name.
# ---------------------------------------------------------------------------------------------

def _font_dirs() -> list[str]:
    dirs = []
    win = os.environ.get("SystemRoot")
    if win:
        dirs.append(os.path.join(win, "Fonts"))
    local = os.environ.get("LOCALAPPDATA")
    if local:
        dirs.append(os.path.join(local, "Microsoft", "Windows", "Fonts"))
    home = os.path.expanduser("~")
    dirs += ["/usr/share/fonts", "/usr/local/share/fonts", "/Library/Fonts",
             "/System/Library/Fonts", os.path.join(home, ".fonts"),
             os.path.join(home, ".local", "share", "fonts"),
             os.path.join(home, "Library", "Fonts")]
    return [d for d in dirs if os.path.isdir(d)]


def _sfnt_read(path: str) -> tuple[set[str], bool] | None:
    """(family names declared by this file, carries an `fvar` table). None if unreadable."""
    try:
        with open(path, "rb") as f:
            head = f.read(12)
            if len(head) < 12:
                return None
            if head[:4] == b"ttcf":                     # a collection: read its first font
                f.seek(12)
                off = int.from_bytes(f.read(4), "big")
                f.seek(off)
                head = f.read(12)
                if len(head) < 12:
                    return None
            elif head[:4] not in (b"\x00\x01\x00\x00", b"OTTO", b"true", b"typ1"):
                return None
            num_tables = int.from_bytes(head[4:6], "big")
            if not 0 < num_tables < 512:
                return None
            directory = f.read(16 * num_tables)
            tables = {}
            for i in range(num_tables):
                rec = directory[16 * i:16 * i + 16]
                if len(rec) < 16:
                    break
                tables[rec[0:4]] = (int.from_bytes(rec[8:12], "big"),
                                    int.from_bytes(rec[12:16], "big"))
            variable = b"fvar" in tables
            families: set[str] = set()
            if b"name" in tables:
                off, length = tables[b"name"]
                f.seek(off)
                blob = f.read(min(length, 1 << 20))
                if len(blob) >= 6:
                    count = int.from_bytes(blob[2:4], "big")
                    strings_at = int.from_bytes(blob[4:6], "big")
                    for i in range(count):
                        rec = blob[6 + 12 * i:18 + 12 * i]
                        if len(rec) < 12:
                            break
                        platform = int.from_bytes(rec[0:2], "big")
                        name_id = int.from_bytes(rec[6:8], "big")
                        if name_id not in (1, 16):          # family, typographic family
                            continue
                        n_len = int.from_bytes(rec[8:10], "big")
                        n_off = int.from_bytes(rec[10:12], "big")
                        s = blob[strings_at + n_off:strings_at + n_off + n_len]
                        try:
                            text = s.decode("utf-16-be" if platform in (0, 3) else "latin-1")
                        except UnicodeDecodeError:
                            continue
                        text = text.strip("\x00 ").strip()
                        if text:
                            families.add(text.lower())
            return families, variable
    except (OSError, ValueError, IndexError):
        return None


_INDEX: dict[str, dict[str, list[str]]] | None = None


def _index() -> dict[str, dict[str, list[str]]]:
    """family (lowercased) -> {'variable': [paths], 'static': [paths]}. Built once per process."""
    global _INDEX
    if _INDEX is not None:
        return _INDEX
    idx: dict[str, dict[str, list[str]]] = {}
    for d in _font_dirs():
        try:
            entries = os.listdir(d)
        except OSError:
            continue
        for name in entries:
            if not name.lower().endswith((".ttf", ".otf", ".ttc", ".otc")):
                continue
            path = os.path.join(d, name)
            got = _sfnt_read(path)
            if not got:
                continue
            families, variable = got
            for fam in families:
                slot = idx.setdefault(fam, {"variable": [], "static": []})
                slot["variable" if variable else "static"].append(path)
    _INDEX = idx
    return idx


def installed(family: str) -> bool | None:
    """Is this family present on this machine? Read from the font files' own `name` tables.

    This is the question `family_resolved` was being asked to answer and structurally could not.
    It is answered here directly and reliably: either a file on this machine declares the family
    name, or none does. `None` means the font directories could not be read at all — unknown, and
    said to be unknown, rather than reported as absent.
    """
    idx = _index()
    if not idx:
        return None
    return str(family).strip().lower() in idx


def variability(family: str) -> dict:
    """Whether the named family is installed as a VARIABLE font. Determined or honestly unknown.

    Chromium's print path cannot emit a variable font as a CID (Type0/Identity-H) subset. What it
    does instead is emit Type3 glyph procedures — self-sufficient, several times larger, and text
    that carries no typeface identity. That is a real consequence of a choice made here, so it is
    surfaced at the moment the choice is made rather than discovered afterwards in the PDF.
    """
    slot = _index().get(str(family).strip().lower())
    if slot is None:
        return {"determined": False, "variable": None,
                "why": ("no installed font file declares this family name — the engine may still "
                        "resolve it through an alias or a fallback, so nothing is claimed here")}
    variable, static = slot["variable"], slot["static"]
    return {
        "determined": True,
        "variable": bool(variable) and not static,
        "has_variable_file": bool(variable),
        "has_static_file": bool(static),
        "variable_files": [os.path.basename(p) for p in variable],
        "static_files": [os.path.basename(p) for p in static],
        "consequence": (
            "Chromium cannot subset a VARIABLE font as a CID font in its print path; it emits "
            "Type3 glyph procedures instead. The text still draws everywhere and the file is "
            "several times larger, with no typeface identity carried. A STATIC family avoids that "
            "path — this is a state and a consequence, not a fault."
        ) if variable else None,
    }


def select(page, chars: set[str], requested: str | None = None) -> dict:
    """Choose a font family that can actually draw this document.

    A requested family is tested like any other and is NOT trusted on its name. If it cannot cover
    the document, that is reported with the characters it cannot draw — the caller then chooses a
    different family, which is the operator's decision, not this module's.
    """
    families = [requested] if requested else list(CANDIDATES)
    results = probe(page, families, chars)

    for fam in families:
        row = results.get(fam) or {}
        if not row.get("missing"):
            return {
                "family": fam,
                "css_family": f'"{fam}", {GENERIC_TAIL}',
                "covers": True,
                "missing": [],
                "family_resolved": ("proven_drawn" if row.get("differs_from_fallback")
                                    else "unproven"),
                "resolution_sample": row.get("resolution_sample"),
                "resolution_differing": row.get("resolution_differing"),
                "installed": installed(fam),
                "variability": variability(fam),
                "probed": families,
                "measured_in": "the render engine that will produce the PDF",
                "distinct_characters": len(chars),
            }

    detail = {f: (results.get(f) or {}).get("missing", []) for f in families}
    raise NoCoveringFont(
        "characters in this document have NO GLYPH under any probed stack, so rendering now would "
        "bake tofu boxes into the PDF for every reader and nothing downstream could repair it.\n"
        f"  probed: {families}\n"
        + "".join(f"  {f}: {len(detail[f])} without a glyph, e.g. "
                  f"{''.join(detail[f][:24])!r}\n" for f in families)
        + "  Name a family with --font, or install one that covers the document. This stop is\n"
          "  BEFORE the render on purpose: afterwards the artifact does not encode the difference\n"
          "  between a box that was drawn and a box that was meant."
    )


def report(selection: dict) -> dict:
    """What the run record carries about the font choice."""
    return {
        "family": selection["family"],
        "coverage": "every distinct character in this document has a glyph — none renders as tofu",
        "distinct_characters_checked": selection["distinct_characters"],
        "probed_families": selection["probed"],
        "family_resolved": selection.get("family_resolved"),
        "family_resolved_sample": selection.get("resolution_sample"),
        "family_resolved_differing": selection.get("resolution_differing"),
        "family_resolved_means": (
            "`proven_drawn` — at least one of this document's own letters came out differently "
            "from what an impossible family name falls back to, which proves the NAMED family "
            "drew. `unproven` — every sampled letter matched the fallback, which proves NOTHING: "
            "the fallback is the system default and the system default may BE this family (on the "
            "machine this ran on, it is). The comparison is one-directional and is reported as "
            "one; it never says `substituted`. "
            "Decided over a SAMPLE of this document's letters (Hangul preferred, digits and "
            "punctuation excluded) because deciding it from ONE character — which this module used "
            "to do — is a false-negative generator: most families draw a digit identically. "
            "KEPT IN THIS RECORD AND PRINTED TO NOBODY: it cannot stop a run and must not steer a "
            "choice, and the one time it was printed prominently it steered one — off a static "
            "family onto a variable one, which produced Type3 outlines and a 5x larger file."
        ),
        "installed": selection.get("installed"),
        "installed_means": (
            "whether a font file on this machine declares this family name, read from the files' "
            "own `name` tables. This is the question `family_resolved` was being asked to answer "
            "and structurally cannot; it is reliable, and it is what the probe prints."
        ),
        "variability": selection.get("variability"),
        "method": (
            "measured in the render engine by DRAWING each character and hashing its bitmap, then "
            "comparing against the bitmap of Unicode noncharacters, which have a glyph in no font. "
            "Widths cannot be used: in a CJK font the .notdef box has the same full-width advance "
            "as a real Hangul syllable, so a glyph and a box measure identically."
        ),
        "standing": (
            "font CHOICE is a dated runtime setting, not an identity question. Whether the chosen "
            "font COVERS the document is not a setting — an uncovered character becomes a tofu box "
            "baked into the file."
        ),
        "not_this_question": (
            "whether the produced file EMBEDS the font, embeds a subset, or merely references it "
            "is a different axis, read from the finished PDF — see core/embedding.py."
        ),
    }
