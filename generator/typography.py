"""Pixel-accurate text measurement, rich-text (accent) parsing, wrapping and drawing."""
from __future__ import annotations

import re
from dataclasses import dataclass
from functools import lru_cache

from PIL import ImageDraw, ImageFont


@lru_cache(maxsize=128)
def load_font(path: str, px: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, max(1, int(round(px))))


def cap_height(font: ImageFont.FreeTypeFont) -> int:
    return -font.getbbox("H", anchor="ls")[1]


def descent(font: ImageFont.FreeTypeFont) -> int:
    return font.getbbox("gjpqy,", anchor="ls")[3]


# ---------------------------------------------------------------- rich text
# A "styled string" is a list of (char, style) pairs. Style is a palette key.

def parse_rich(text: str, base: str = "primary", accent: str = "accent") -> list[tuple[str, str]]:
    """`*phrase*` -> accent. A literal asterisk can be written as `\\*`."""
    out: list[tuple[str, str]] = []
    style = base
    i = 0
    while i < len(text):
        ch = text[i]
        if ch == "\\" and i + 1 < len(text) and text[i + 1] == "*":
            out.append(("*", style)); i += 2; continue
        if ch == "*":
            style = accent if style == base else base; i += 1; continue
        out.append((ch, style)); i += 1
    return out


@dataclass
class Line:
    chars: list[tuple[str, str]]

    @property
    def text(self) -> str:
        return "".join(c for c, _ in self.chars)


def measure(font, text: str, tracking_px: float) -> float:
    if not text:
        return 0.0
    return font.getlength(text) + tracking_px * (len(text) - 1)


def _split_words(chars):
    words, cur = [], []
    for c, s in chars:
        if c.isspace() and c != " ":  # non-breaking space keeps words together
            if cur:
                words.append(cur); cur = []
        else:
            cur.append((c, s))
    if cur:
        words.append(cur)
    return words


def _break_long_word(font, word, max_w, tracking):
    """Hard-break a single word that is wider than the line (rare: URLs, codes)."""
    parts, cur = [], []
    for ch in word:
        trial = cur + [ch]
        if cur and measure(font, "".join(c for c, _ in trial), tracking) > max_w:
            parts.append(cur); cur = [ch]
        else:
            cur = trial
    if cur:
        parts.append(cur)
    return parts


def _greedy(font, words, max_w, tracking) -> list[Line]:
    lines, cur = [], []
    for w in words:
        wt = "".join(c for c, _ in w)
        if measure(font, wt, tracking) > max_w:
            if cur:
                lines.append(Line(cur)); cur = []
            pieces = _break_long_word(font, w, max_w, tracking)
            lines.extend(Line(p) for p in pieces[:-1])
            cur = list(pieces[-1])
            continue
        trial = cur + ([(" ", w[0][1])] if cur else []) + w
        if cur and measure(font, "".join(c for c, _ in trial), tracking) > max_w:
            lines.append(Line(cur)); cur = list(w)
        else:
            cur = trial
    if cur:
        lines.append(Line(cur))
    return lines


def wrap(font, chars, max_w: float, tracking_px: float = 0.0, balance: bool = False) -> list[Line]:
    """Wrap styled chars to max_w px. Explicit '\\n' starts a new paragraph.

    balance=True narrows the measure as far as possible without adding lines,
    giving even, headline-style rag instead of a long line + orphan.
    """
    paragraphs, cur = [], []
    for c, s in chars:
        if c == "\n":
            paragraphs.append(cur); cur = []
        else:
            cur.append((c, s))
    paragraphs.append(cur)

    out: list[Line] = []
    for para in paragraphs:
        words = _split_words(para)
        if not words:
            out.append(Line([])); continue
        lines = _greedy(font, words, max_w, tracking_px)
        if balance and len(lines) > 1:
            n = len(lines)
            # never narrower than the widest word, or balancing hard-breaks it mid-word
            widest = max(measure(font, "".join(c for c, _ in w), tracking_px) for w in words)
            lo, hi = max(max_w * 0.4, min(widest, max_w)), max_w
            for _ in range(18):
                mid = (lo + hi) / 2
                if len(_greedy(font, words, mid, tracking_px)) <= n:
                    hi = mid
                else:
                    lo = mid
            lines = _greedy(font, words, hi, tracking_px)
        out.extend(lines)
    return out


def draw_line(draw: ImageDraw.ImageDraw, xy, line: Line | str, font, colors: dict,
              tracking_px: float = 0.0, default_style: str = "primary", anchor: str = "ls"):
    """Draw at baseline (anchor 'ls'). Kerning is preserved when tracking is applied."""
    if isinstance(line, str):
        line = Line([(c, default_style) for c in line])
    text = line.text
    x0, y = xy
    if not text:
        return
    styles = {s for _, s in line.chars}
    if tracking_px == 0 and len(styles) == 1:
        draw.text((x0, y), text, font=font, fill=colors[next(iter(styles))], anchor=anchor)
        return
    for i, (c, s) in enumerate(line.chars):
        if c == " ":
            continue
        # position of glyph i = width(prefix incl. glyph) - width(glyph): keeps pair kerning
        x = x0 + font.getlength(text[: i + 1]) - font.getlength(c) + i * tracking_px
        draw.text((x, y), c, font=font, fill=colors[s], anchor=anchor)


_HEX = re.compile(r"^#?([0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")


def color(value: str, palette: dict) -> str:
    if value in palette:
        return palette[value]
    if _HEX.match(value):
        return value if value.startswith("#") else "#" + value
    raise ValueError(f"Unknown colour '{value}' (use a hex value or a palette key)")
