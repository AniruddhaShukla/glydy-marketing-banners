"""Layout engine + renderer for 1:1 Glydy marketing banners.

Layout model (design space = 1200px, scaled to canvas.size):

    ┌──────────────── margin ────────────────┐
    │ [badge]                         [logo] │  top row    (if logo is top-*)
    │                                        │  row_gap
    │  headline                              │
    │  subtitle                              │  content stack, auto-fit:
    │  stat | rotation                       │  type shrinks until it fits
    │                                        │  row_gap
    │ footer                          [logo] │  bottom row (if logo bottom-* or footer)
    └────────────────────────────────────────┘

Everything except the logo is drawn on a supersampled canvas, then downsampled.
The logo is composited afterwards at final resolution so it is resampled only once.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw

from . import logo as logo_mod
from . import phone as phone_mod
from .config import resolve_path
from .typography import (cap_height, color, descent, draw_line, load_font, measure,
                         parse_rich, wrap)

DESIGN = 1200.0


class LayoutOverflowError(RuntimeError):
    pass


@dataclass
class Ctx:
    cfg: dict
    k: float            # design px -> supersampled canvas px
    scale: float        # auto-fit type scale (1.0 = as configured)
    colors: dict

    def px(self, v: float) -> float:
        return v * self.k

    def font(self, key: str, design_size: float, scaled: bool = True):
        s = design_size * self.k * (self.scale if scaled else 1.0)
        return load_font(str(resolve_path(self.cfg["fonts"][key])), s)

    def t(self, key):
        return self.cfg["type"][key]


# ------------------------------------------------------------------ blocks
# Each block: measure(ctx, width) -> (height, state); draw(ctx, d, x, y, width, state)

def _text_block_measure(ctx, chars, font, width, leading, tracking_em, balance):
    tr = tracking_em * font.size
    lines = wrap(font, chars, width, tr, balance=balance)
    cap, desc = cap_height(font), descent(font)
    adv = font.size * leading
    h = cap + adv * (len(lines) - 1) + desc
    return h, {"lines": lines, "font": font, "cap": cap, "adv": adv, "tr": tr}


def _text_block_draw(ctx, d, x, y, st):
    base = y + st["cap"]
    for i, ln in enumerate(st["lines"]):
        draw_line(d, (x, base + i * st["adv"]), ln, st["font"], ctx.colors, st["tr"])


def headline_measure(ctx, width):
    font = ctx.font("display", ctx.t("headline_size"))
    chars = parse_rich(ctx.cfg["headline"], "primary", "accent")
    h, st = _text_block_measure(ctx, chars, font, width, ctx.t("headline_leading"),
                                ctx.t("headline_tracking"), ctx.cfg["layout"]["balance_headline"])
    st["too_many_lines"] = len(st["lines"]) > ctx.cfg["layout"]["max_headline_lines"]
    return h, st


def subtitle_measure(ctx, width):
    if not ctx.cfg.get("subtitle"):
        return None
    w = width * ctx.cfg["layout"]["subtitle_max_width"]
    font = ctx.font("text", ctx.t("subtitle_size"))
    chars = parse_rich(ctx.cfg["subtitle"], "secondary", "accent_text")
    return _text_block_measure(ctx, chars, font, w, ctx.t("subtitle_leading"),
                               ctx.t("subtitle_tracking"), ctx.cfg["layout"]["balance_subtitle"])


def stat_measure(ctx, width):
    stat = ctx.cfg.get("stat")
    if not stat:
        return None
    nfont = ctx.font("display", ctx.t("stat_size"))
    ntr = ctx.t("stat_tracking") * nfont.size
    nw = measure(nfont, stat["value"], ntr)
    ncap = cap_height(nfont)
    gap = ctx.px(36) * ctx.scale
    label_w = width - nw - gap
    st = {"nfont": nfont, "ntr": ntr, "nw": nw, "ncap": ncap, "gap": gap, "label": None}
    h = ncap
    if stat.get("label"):
        if label_w < ctx.px(220):
            raise LayoutOverflowError("stat.value too wide to leave room for its label")
        lfont = ctx.font("text_medium", ctx.t("stat_label_size"))
        chars = parse_rich(stat["label"], "primary", "accent_text")
        lh, lst = _text_block_measure(ctx, chars, lfont, label_w, ctx.t("stat_label_leading"), -0.01, True)
        st["label"], st["lh"] = lst, lh
        h = max(h, lh)
    st["h"] = h
    return h, st


def stat_draw(ctx, d, x, y, width, st):
    h = st["h"]
    # numeral: cap-height vertically centred in block
    ny = y + (h - st["ncap"]) / 2
    draw_line(d, (x, ny + st["ncap"]), ctx.cfg["stat"]["value"], st["nfont"], ctx.colors,
              st["ntr"], default_style="accent")
    if st["label"]:
        ly = y + (h - st["lh"]) / 2
        _text_block_draw(ctx, d, x + st["nw"] + st["gap"], ly, st["label"])


STATUS_COLOR = {"on_time": "hairline", "late": "alert", "delayed": "alert", "severe": "alert",
                "ok": "hairline", "you": "accent"}


def rotation_measure(ctx, width):
    rot = ctx.cfg.get("rotation")
    if not rot:
        return None
    s = ctx.scale
    st = {
        "title_f": ctx.font("text_semibold", 19),
        "code_f": ctx.font("display_semibold", ctx.t("rotation_code_size")),
        "time_f": ctx.font("text", ctx.t("rotation_time_size")),
        "pill_f": ctx.font("text_semibold", ctx.t("rotation_pill_size")),
    }
    h = 0.0
    if rot.get("title"):
        st["title_h"] = cap_height(st["title_f"])
        h += st["title_h"] + ctx.px(30) * s
    st["code_top"] = h
    h += cap_height(st["code_f"]) + ctx.px(22) * s
    st["line_y"] = h + ctx.px(18) * s        # centre of the track row
    h += ctx.px(36) * s + ctx.px(18) * s
    st["time_top"] = h
    h += cap_height(st["time_f"]) + descent(st["time_f"])
    if any(stop.get("you") for stop in rot["stops"]):
        st["you_top"] = h + ctx.px(12) * s
        h = st["you_top"] + cap_height(st["title_f"]) + descent(st["title_f"])
    return h, st


def rotation_draw(ctx, d, x, y, width, st):
    rot = ctx.cfg["rotation"]
    stops = rot["stops"]
    segs = rot.get("segments") or [{} for _ in stops[:-1]]
    s, c = ctx.scale, ctx.colors
    if rot.get("title"):
        draw_line(d, (x, y + st["title_h"]), rot["title"].upper(), st["title_f"], c,
                  0.08 * st["title_f"].size, default_style="muted")
    # node x positions: inset so the end labels stay inside the content box
    widest = max(measure(st["code_f"], sp["code"], 0) for sp in stops)
    inset = widest / 2
    xs = [x + inset + i * (width - 2 * inset) / (len(stops) - 1) for i in range(len(stops))]
    ly = y + st["line_y"]

    def lx(cx, w):  # centre on cx but never cross the content box edges
        return min(max(cx - w / 2, x), x + width - w)

    lw = max(2, int(ctx.px(5) * s))
    r = ctx.px(10) * s
    # track
    for i, seg in enumerate(segs):
        col = c[STATUS_COLOR.get(seg.get("status", "on_time"), "hairline")]
        d.line((xs[i], ly, xs[i + 1], ly), fill=col, width=lw)
    # nodes, codes, times
    cap_code = cap_height(st["code_f"])
    cap_time = cap_height(st["time_f"])
    for i, sp in enumerate(stops):
        incoming = segs[max(i - 1, 0)].get("status", "on_time")
        node_col = c["accent"] if sp.get("you") else c[STATUS_COLOR.get(incoming, "hairline")]
        if node_col == c["hairline"]:
            node_col = c["muted"]
        if sp.get("you"):
            rr = r * 1.7
            d.ellipse((xs[i] - rr, ly - rr, xs[i] + rr, ly + rr), fill=c["badge_bg"])
        d.ellipse((xs[i] - r, ly - r, xs[i] + r, ly + r), fill=node_col)
        d.ellipse((xs[i] - r * 0.42, ly - r * 0.42, xs[i] + r * 0.42, ly + r * 0.42), fill="#FFFFFF")
        cw = measure(st["code_f"], sp["code"], 0)
        draw_line(d, (lx(xs[i], cw), y + st["code_top"] + cap_code), sp["code"], st["code_f"], c)
        if sp.get("time"):
            tw = measure(st["time_f"], sp["time"], 0)
            draw_line(d, (lx(xs[i], tw), y + st["time_top"] + cap_time), sp["time"], st["time_f"], c,
                      default_style="secondary")
        if sp.get("you"):
            label = (sp["you"] if isinstance(sp["you"], str) else "Your flight").upper()
            tr = 0.08 * st["title_f"].size
            yw = measure(st["title_f"], label, tr)
            draw_line(d, (lx(xs[i], yw), y + st["you_top"] + cap_height(st["title_f"])), label,
                      st["title_f"], c, tr, default_style="accent_text")
    # delay pills on segment midpoints
    for i, seg in enumerate(segs):
        if not seg.get("label"):
            continue
        f = st["pill_f"]
        tw = measure(f, seg["label"], 0)
        ph, pw = ctx.px(34) * s, tw + ctx.px(26) * s
        mx = (xs[i] + xs[i + 1]) / 2
        status = seg.get("status", "on_time")
        late = STATUS_COLOR.get(status) == "alert"
        fill = c["alert"] if late else "#FFFFFF"
        outline = None if late else c["hairline"]
        d.rounded_rectangle((mx - pw / 2, ly - ph / 2, mx + pw / 2, ly + ph / 2), radius=ph / 2,
                            fill=fill, outline=outline, width=max(1, int(ctx.px(2))))
        txt_col = {"_": "#FFFFFF" if late else c["secondary"]}
        draw_line(d, (mx - tw / 2, ly + cap_height(f) / 2), seg["label"], f, {**c, **txt_col},
                  default_style="_")


BLOCKS = {
    "headline": (headline_measure, lambda ctx, d, x, y, w, st: _text_block_draw(ctx, d, x, y, st)),
    "subtitle": (subtitle_measure, lambda ctx, d, x, y, w, st: _text_block_draw(ctx, d, x, y, st)),
    "stat": (stat_measure, stat_draw),
    "rotation": (rotation_measure, rotation_draw),
}


HEAVY = {"stat", "rotation"}  # visually dense blocks get extra air around them

# ------------------------------------------------------------------ chrome

def badge_metrics(ctx):
    text = ctx.cfg.get("badge")
    if not text:
        return None
    f = ctx.font("text_semibold", ctx.t("badge_size"), scaled=False)
    tr = ctx.t("badge_tracking") * f.size
    label = text.upper()
    tw = measure(f, label, tr)
    padx, pady = ctx.px(22), ctx.px(14)
    cap = cap_height(f)
    return {"f": f, "tr": tr, "label": label, "w": tw + 2 * padx, "h": cap + 2 * pady,
            "padx": padx, "cap": cap}


def draw_badge(ctx, d, x, y, bm):
    c = ctx.colors
    d.rounded_rectangle((x, y, x + bm["w"], y + bm["h"]), radius=bm["h"] / 2, fill=c["badge_bg"])
    # tracking adds trailing space after last glyph visually; centre on glyph run
    draw_line(d, (x + bm["padx"], y + (bm["h"] + bm["cap"]) / 2), bm["label"], bm["f"], c,
              bm["tr"], default_style="accent_text")


# ------------------------------------------------------------------ main

def render(cfg: dict) -> Image.Image:
    size = int(cfg["canvas"]["size"])
    ss = max(1, int(cfg["canvas"]["supersample"]))
    W = size * ss
    k = size / DESIGN * ss
    palette = dict(cfg["palette"])
    colors = {key: color(v, palette) for key, v in palette.items()}

    pos = cfg["logo"]["position"]
    logo_on = pos != "none"
    logo_top, logo_left = pos.startswith("top"), pos.endswith("left")
    m = cfg["canvas"]["margin"] * k
    logo_box = cfg["logo"]["size"] * k if logo_on else 0

    base = Ctx(cfg, k, 1.0, colors)
    bm = badge_metrics(base)

    # rows -------------------------------------------------------------
    top_h = 0.0
    if logo_on and logo_top:
        top_h = logo_box
    if bm:
        top_h = max(top_h, bm["h"])
    footer_text = cfg.get("footer")
    bottom_h = 0.0
    if logo_on and not logo_top:
        bottom_h = logo_box
    footer_f = None
    if footer_text:
        footer_f = base.font("text_medium", cfg["type"]["footer_size"], scaled=False)
        bottom_h = max(bottom_h, cap_height(footer_f) + descent(footer_f))

    row_gap = cfg["layout"]["row_gap"] * k
    area_top = m + (top_h + row_gap if top_h else 0)
    area_bot = W - m - (bottom_h + row_gap if bottom_h else 0)
    area_h = area_bot - area_top
    content_w = W - 2 * m
    phone_cfg, card_cfg = cfg.get("phone"), cfg.get("card")
    mock = phone_cfg or card_cfg
    if mock:
        content_w *= float(mock["text_width"])

    # auto-fit ------------------------------------------------------------
    scale, min_scale = 1.0, cfg["layout"]["min_scale"]
    while True:
        ctx = Ctx(cfg, k, scale, colors)
        gap = cfg["layout"]["gap"] * k * scale
        emph = cfg["layout"]["heavy_gap_factor"]
        measured, total, overflow_lines = [], 0.0, False
        for name in cfg["layout"]["order"]:
            res = BLOCKS[name][0](ctx, content_w)
            if res is None:
                continue
            h, st = res
            if st.get("too_many_lines"):
                overflow_lines = True
            measured.append((name, h, st))
        gaps = [gap * (emph if (a in HEAVY or b in HEAVY) else 1.0)
                for (a, _, _), (b, _, _) in zip(measured, measured[1:])]
        total = sum(h for _, h, _ in measured) + sum(gaps)
        if total <= area_h and not overflow_lines:
            break
        scale *= 0.96
        if scale < min_scale:
            why = (f"headline exceeds {cfg['layout']['max_headline_lines']} lines" if overflow_lines
                   else f"content needs {total / k:.0f}px but only {area_h / k:.0f}px available")
            raise LayoutOverflowError(
                f"Copy does not fit even at {min_scale:.0%} type scale ({why}). "
                "Shorten the copy, drop a block, or lower layout.min_scale.")

    # draw ----------------------------------------------------------------
    img = Image.new("RGBA", (W, W), color(cfg["canvas"]["background"], palette))
    d = ImageDraw.Draw(img)

    valign = cfg["layout"]["valign"]
    slack = area_h - total
    y = area_top + {"top": 0, "center": slack / 2, "bottom": slack}.get(valign, slack / 2)
    for i, (name, h, st) in enumerate(measured):
        BLOCKS[name][1](ctx, d, m, y, content_w, st)
        y += h + (gaps[i] if i < len(gaps) else 0)

    if bm:
        if logo_on and logo_top and logo_left:
            bx = m + logo_box + base.px(28)
        else:
            bx = m
        by = m + (top_h - bm["h"]) / 2
        draw_badge(base, d, bx, by, bm)

    if footer_text:
        fy = W - m - bottom_h / 2 + cap_height(footer_f) / 2
        fw = measure(footer_f, footer_text, 0)
        fx = W - m - fw if (logo_on and not logo_top and logo_left) else m
        draw_line(d, (fx, fy), footer_text, footer_f, colors, default_style="secondary")

    if phone_cfg:
        ph = phone_mod.build_phone(resolve_path(phone_cfg["screenshot"]), round(phone_cfg["width"] * k),
                                   int(phone_cfg["scroll_y"]), int(phone_cfg["status_bar"]))
    elif card_cfg:
        ph = phone_mod.build_card(resolve_path(card_cfg["screenshot"]), round(card_cfg["width"] * k),
                                  card_cfg["crop"], float(card_cfg["radius"]))
    if mock:
        phone_mod.composite_phone(img, ph, (mock["x"] * k, mock["y"] * k),
                                  float(mock["tilt"]), bool(mock["shadow"]))

    if cfg.get("debug"):
        d.rectangle((m, m, W - m, W - m), outline="#FF00FF", width=ss)
        d.rectangle((m, area_top, W - m, area_bot), outline="#00C2FF", width=ss)

    out = img.resize((size, size), Image.LANCZOS) if ss > 1 else img

    # logo at final resolution -----------------------------------------------
    if logo_on:
        box = round(cfg["logo"]["size"] * size / DESIGN)
        lg, mode = logo_mod.prepare(resolve_path(cfg["logo"]["path"]), box, cfg["logo"]["style"],
                                    cfg["logo"]["corner_radius"])
        mf = cfg["canvas"]["margin"] * size / DESIGN
        lx = mf + (box - lg.width) / 2 if logo_left else size - mf - box + (box - lg.width) / 2
        ly = mf + (box - lg.height) / 2 if logo_top else size - mf - box + (box - lg.height) / 2
        logo_mod.composite(out, lg, (lx, ly), shadow=cfg["logo"]["shadow"] and mode == "tile")

    out.info["fit_scale"] = round(scale, 3)
    return out


def save(img: Image.Image, path: str | Path) -> Path:
    p = resolve_path(str(path))
    p.parent.mkdir(parents=True, exist_ok=True)
    ext = p.suffix.lower()
    if ext in (".jpg", ".jpeg"):
        img.convert("RGB").save(p, quality=95, subsampling=0, optimize=True)
    elif ext == ".webp":
        img.save(p, lossless=True)
    else:
        img.convert("RGB").save(p, optimize=True)
    return p
