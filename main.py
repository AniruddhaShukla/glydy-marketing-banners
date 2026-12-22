#!/usr/bin/env python3
"""Glydy banner CLI.

Examples
  python main.py --config configs/inbound-delay.json
  python main.py --config configs/campaign.json            # batch: renders every banner
  python main.py --headline "Your flight is on time.\\n*Your plane isn't.*" \\
                 --badge "Inbound aircraft intel" --stat 40% \\
                 --stat-label "of delays start with a late inbound aircraft." \\
                 --logo-position bottom-right --out output/quick.png
  python main.py --config configs/inbound-delay.json --set palette.accent=#111827 --set canvas.size=2400
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from generator import ConfigError, LayoutOverflowError, build, render, save
from generator.config import load_json


def parse_set(items: list[str]) -> dict:
    """--set a.b.c=value  (value parsed as JSON when possible, else string)."""
    out: dict = {}
    for item in items or []:
        if "=" not in item:
            raise ConfigError(f"--set expects key.path=value, got '{item}'")
        key, raw = item.split("=", 1)
        try:
            val = json.loads(raw)
        except json.JSONDecodeError:
            val = raw
        node = out
        parts = key.split(".")
        for p in parts[:-1]:
            node = node.setdefault(p, {})
        node[parts[-1]] = val
    return out


def cli_overrides(a: argparse.Namespace) -> dict:
    o: dict = {}
    unescape = lambda s: s.replace("\\n", "\n") if s is not None else None
    if a.headline is not None: o["headline"] = unescape(a.headline)
    if a.subtitle is not None: o["subtitle"] = unescape(a.subtitle) or None
    if a.badge is not None: o["badge"] = a.badge or None
    if a.footer is not None: o["footer"] = a.footer or None
    if a.stat is not None:
        o["stat"] = {"value": a.stat, "label": unescape(a.stat_label)} if a.stat else None
    elif a.stat_label is not None:
        o["stat"] = {"label": unescape(a.stat_label)}
    logo = {}
    if a.logo_position: logo["position"] = a.logo_position
    if a.logo: logo["path"] = a.logo
    if a.logo_size: logo["size"] = a.logo_size
    if a.logo_style: logo["style"] = a.logo_style
    if logo: o["logo"] = logo
    if a.accent: o["palette"] = {"accent": a.accent}
    if a.size: o["canvas"] = {"size": a.size}
    layout = {}
    if a.valign: layout["valign"] = a.valign
    if a.order: layout["order"] = [s.strip() for s in a.order.split(",") if s.strip()]
    if layout: o["layout"] = layout
    if a.out: o["output"] = a.out
    if a.debug: o["debug"] = True
    return o


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "banner"


def jobs_from(args) -> list[tuple[str, list[dict]]]:
    """Returns [(name, [config layers...])]."""
    overrides = [cli_overrides(args), parse_set(args.set)]
    if not args.config:
        return [("cli", overrides)]
    data = load_json(args.config)
    if "banners" not in data:
        name = data.pop("name", Path(args.config).stem)
        return [(name, [data, *overrides])]
    shared = data.get("shared", {})
    jobs = []
    for i, entry in enumerate(data["banners"]):
        layer = load_json(entry) if isinstance(entry, str) else dict(entry)
        name = layer.pop("name", Path(entry).stem if isinstance(entry, str) else f"banner-{i + 1}")
        layer.setdefault("output", f"output/{slug(name)}.png")
        jobs.append((name, [shared, layer, *overrides]))
    if args.out and len(jobs) > 1:
        raise ConfigError("--out cannot be used with a multi-banner campaign")
    return jobs


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Generate 1:1 Glydy marketing banners.",
                                formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    p.add_argument("-c", "--config", help="banner JSON, or campaign JSON with a 'banners' list")
    p.add_argument("--headline", help="use *phrase* for accent colour, \\n for a line break")
    p.add_argument("--subtitle")
    p.add_argument("--badge", help='small pill label ("" to remove)')
    p.add_argument("--stat", help='big figure, e.g. "40%%" ("" to remove)')
    p.add_argument("--stat-label")
    p.add_argument("--footer")
    p.add_argument("--logo", help="path to logo PNG (alpha respected)")
    p.add_argument("--logo-position", choices=["top-left", "top-right", "bottom-left", "bottom-right", "none"])
    p.add_argument("--logo-size", type=int, help="logo box in design px (1200 space)")
    p.add_argument("--logo-style", choices=["auto", "tile", "raw"])
    p.add_argument("--accent", help="accent hex, e.g. #2FAFC6")
    p.add_argument("--size", type=int, help="output px (square); layout scales proportionally")
    p.add_argument("--valign", choices=["top", "center", "bottom"])
    p.add_argument("--order", help="comma list of blocks: headline,subtitle,stat,rotation")
    p.add_argument("-o", "--out", help="output path (.png, .jpg, .webp)")
    p.add_argument("--set", action="append", metavar="KEY=VALUE", help="override any config key (repeatable)")
    p.add_argument("--debug", action="store_true", help="draw safe-area guides")
    args = p.parse_args(argv)

    failures = 0
    try:
        jobs = jobs_from(args)
    except (ConfigError, FileNotFoundError, json.JSONDecodeError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    for name, layers in jobs:
        try:
            cfg = build(*layers)
            img = render(cfg)
            path = save(img, cfg["output"])
            note = f" (type auto-fit to {img.info['fit_scale']:.0%})" if img.info["fit_scale"] < 1 else ""
            print(f"✓ {name}: {path}{note}")
        except (ConfigError, LayoutOverflowError, ValueError) as e:
            failures += 1
            print(f"✗ {name}: {e}", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
