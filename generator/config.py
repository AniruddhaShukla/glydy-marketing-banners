"""Banner configuration: defaults, deep-merge, validation.

Precedence (lowest -> highest): DEFAULTS < campaign shared keys < banner config < CLI flags.
All geometry is expressed in a 1200px design space and scaled to `canvas.size`.
"""
from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent

LOGO_POSITIONS = {"top-left", "top-right", "bottom-left", "bottom-right", "none"}
BLOCKS = {"headline", "subtitle", "stat", "rotation"}

DEFAULTS: dict[str, Any] = {
    "canvas": {
        "size": 1200,            # square output, px
        "background": "#FFFFFF",
        "margin": 96,            # safe-area inset (design px)
        "supersample": 2,        # render at Nx then downsample for smooth shapes
    },
    "palette": {
        "primary": "#111827",    # charcoal text
        "secondary": "#4B5563",  # gray text
        "accent": "#2FAFC6",     # Glydy brand teal
        "accent_text": "#217C8C",  # darker brand teal for small text (4.85:1 on white, WCAG AA)
        "badge_bg": "#E6F6F9",
        "hairline": "#E5E7EB",
        "muted": "#9CA3AF",
        "alert": "#F97316",      # delay/cascade highlight in rotation strip
    },
    "fonts": {
        "display": "assets/fonts/InterDisplay-Bold.ttf",
        "display_semibold": "assets/fonts/InterDisplay-SemiBold.ttf",
        "text": "assets/fonts/Inter-Regular.ttf",
        "text_medium": "assets/fonts/Inter-Medium.ttf",
        "text_semibold": "assets/fonts/Inter-SemiBold.ttf",
    },
    "logo": {
        "path": "assets/glydy.png",
        "position": "top-right",  # top-left | top-right | bottom-left | bottom-right | none
        "size": 132,              # design px (square box the logo is fitted into)
        "style": "auto",          # auto | tile | raw  (auto: alpha PNG -> raw, opaque -> tile)
        "corner_radius": 0.2237,  # tile corner radius as fraction of size (iOS icon ratio)
        "shadow": True,           # soft drop shadow under tile
    },
    "type": {
        "headline_size": 92, "headline_leading": 1.06, "headline_tracking": -0.022,
        "subtitle_size": 32, "subtitle_leading": 1.45, "subtitle_tracking": -0.005,
        "stat_size": 184, "stat_tracking": -0.03,
        "stat_label_size": 36, "stat_label_leading": 1.3,
        "badge_size": 21, "badge_tracking": 0.09,
        "footer_size": 24,
        "rotation_code_size": 28, "rotation_time_size": 21, "rotation_pill_size": 19,
    },
    "layout": {
        "order": ["headline", "subtitle", "stat", "rotation"],
        "valign": "center",       # top | center | bottom (content stack within free area)
        "gap": 56,                # space between content blocks
        "heavy_gap_factor": 1.45,  # extra space around stat / rotation blocks
        "row_gap": 64,            # space between top/bottom rows and content
        "max_headline_lines": 4,
        "balance_headline": True,  # even out line lengths (no single-word last line)
        "balance_subtitle": False,
        "subtitle_max_width": 1.0,  # fraction of content width
        "min_scale": 0.6,          # auto-fit may shrink type to this fraction, then errors
    },
    # ---- content ----
    "badge": None,      # small uppercase pill, e.g. "Inbound aircraft intel"
    "headline": "",     # wrap *phrase* in asterisks for accent colour; \n forces a break
    "subtitle": None,
    "stat": None,       # {"value": "40%", "label": "..."}
    "rotation": None,   # {"title": "...", "stops": [{"code","time","you"}], "segments": [{"label","status"}]}
    "footer": None,     # small line in the bottom row
    "phone": None,      # iPhone mockup, see generator/phone.py and PHONE_DEFAULTS
    "card": None,       # floating screenshot crop without a phone frame, see CARD_DEFAULTS
    "output": "output/banner.png",
    "debug": False,     # draw safe-area guides
}


PHONE_DEFAULTS: dict[str, Any] = {
    "screenshot": None,
    "scroll_y": 0,        # screenshot px shown right under the status bar
    "status_bar": 150,    # screenshot px kept at the top as the status bar
    "x": 660,             # design px, top-left of the unrotated phone
    "y": 250,
    "width": 500,
    "tilt": 4,            # degrees clockwise
    "shadow": True,
    "text_width": 0.5,    # fraction of content width for the text stack
}


CARD_DEFAULTS: dict[str, Any] = {
    "screenshot": None,
    "crop": None,         # [left, top, right, bottom] in screenshot px, a list of those, or None = whole image
    "x": 620,             # design px, top-left of the unrotated card
    "y": 380,
    "width": 540,
    "radius": 0.05,       # corner radius as a fraction of the card width
    "tilt": 0,
    "shadow": True,
    "text_width": 0.5,    # fraction of content width for the text stack
}


def deep_merge(base: dict, override: dict) -> dict:
    out = copy.deepcopy(base)
    for k, v in (override or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = deep_merge(out[k], v)
        else:
            out[k] = copy.deepcopy(v)
    return out


def load_json(path: str | Path) -> dict:
    p = Path(path)
    if not p.is_absolute() and not p.exists():
        p = ROOT / p
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def resolve_path(p: str) -> Path:
    path = Path(p).expanduser()
    return path if path.is_absolute() else (ROOT / path)


class ConfigError(ValueError):
    pass


def validate(cfg: dict) -> dict:
    unknown = set(cfg) - set(DEFAULTS) - {"name"}
    if unknown:
        raise ConfigError(f"Unknown config keys: {sorted(unknown)}")
    if cfg["logo"]["position"] not in LOGO_POSITIONS:
        raise ConfigError(f"logo.position must be one of {sorted(LOGO_POSITIONS)}")
    if cfg["logo"]["style"] not in {"auto", "tile", "raw"}:
        raise ConfigError("logo.style must be auto | tile | raw")
    bad = [b for b in cfg["layout"]["order"] if b not in BLOCKS]
    if bad:
        raise ConfigError(f"layout.order has unknown blocks {bad}; allowed {sorted(BLOCKS)}")
    if not (cfg.get("headline") or "").strip():
        raise ConfigError("headline is required")
    stat = cfg.get("stat")
    if stat is not None and not (isinstance(stat, dict) and stat.get("value")):
        raise ConfigError('stat must be {"value": "...", "label": "..."}')
    rot = cfg.get("rotation")
    if rot:
        stops, segs = rot.get("stops", []), rot.get("segments", [])
        if len(stops) < 2:
            raise ConfigError("rotation.stops needs at least 2 stops")
        if segs and len(segs) != len(stops) - 1:
            raise ConfigError("rotation.segments must have len(stops) - 1 entries")
    if cfg.get("phone") and cfg.get("card"):
        raise ConfigError("use either phone or card, not both")
    for key, defaults in (("phone", PHONE_DEFAULTS), ("card", CARD_DEFAULTS)):
        if not cfg.get(key):
            continue
        cfg[key] = deep_merge(defaults, cfg[key])
        unknown_p = set(cfg[key]) - set(defaults)
        if unknown_p:
            raise ConfigError(f"Unknown {key} keys: {sorted(unknown_p)}")
        shot = cfg[key]["screenshot"]
        if not shot or not resolve_path(shot).exists():
            raise ConfigError(f"{key}.screenshot not found: {shot}")
        if not 0.2 <= float(cfg[key]["text_width"]) <= 1.0:
            raise ConfigError(f"{key}.text_width must be between 0.2 and 1.0")
    for key, font in cfg["fonts"].items():
        if not resolve_path(font).exists():
            raise ConfigError(f"Font not found for fonts.{key}: {font}")
    if cfg["logo"]["position"] != "none" and not resolve_path(cfg["logo"]["path"]).exists():
        raise ConfigError(f"Logo not found: {cfg['logo']['path']}")
    if int(cfg["canvas"]["size"]) < 300:
        raise ConfigError("canvas.size must be >= 300")
    return cfg


def build(*layers: dict) -> dict:
    cfg = DEFAULTS
    for layer in layers:
        cfg = deep_merge(cfg, layer or {})
    return validate(cfg)
