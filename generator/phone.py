"""iPhone mockup: a real app screenshot inside a drawn iPhone frame.

The screenshot is never redrawn, only cropped, resampled once and masked to the
screen shape. The frame (body, bezel, Dynamic Island) is drawn with vectors.

Config (`phone` key, all geometry in 1200px design space):

    screenshot   path to a portrait screenshot (any width; 920x2000 in docs/screenshots)
    scroll_y     screenshot row (in screenshot px) shown directly under the status bar.
                 0 shows the top of the screen; a larger value "scrolls" to a card
    status_bar   height of the status-bar strip kept at the top, in screenshot px
    x, y         top-left of the (unrotated) phone. Values past the canvas edge bleed off it
    width        phone body width
    tilt         degrees, positive = clockwise
    text_width   fraction of the content width left for the text stack (the phone takes the rest)
"""
from __future__ import annotations

from PIL import Image, ImageDraw, ImageFilter

# iPhone 17 Pro proportions (402 x 874 pt)
ASPECT = 874 / 402
BODY_RADIUS = 0.165     # of body width
BEZEL = 0.032           # of body width
ISLAND_W, ISLAND_H, ISLAND_TOP = 0.31, 0.09, 0.028  # of screen width


def _rounded(size, radius, oversample=3):
    w, h = size
    m = Image.new("L", (w * oversample, h * oversample), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * oversample - 1, h * oversample - 1),
                                        radius=radius * oversample, fill=255)
    return m.resize((w, h), Image.LANCZOS)


def _screen_content(shot: Image.Image, sw: int, sh: int, scroll_y: int, status_bar: int) -> Image.Image:
    """Status-bar strip from the top of the screenshot, then the screenshot from scroll_y down."""
    scale = sw / shot.width
    src = Image.new("RGB", (shot.width, round(sh / scale)), shot.getpixel((shot.width // 2, shot.height - 2)))
    if scroll_y > 0:
        src.paste(shot.crop((0, 0, shot.width, status_bar)), (0, 0))
        body = shot.crop((0, scroll_y, shot.width, shot.height))
        src.paste(body, (0, status_bar))
    else:
        src.paste(shot, (0, 0))
    return src.resize((sw, sh), Image.LANCZOS)


def build_phone(shot_path, width_px: int, scroll_y: int = 0, status_bar: int = 150) -> Image.Image:
    bw = int(width_px)
    bh = int(round(bw * ASPECT))
    bez = max(2, round(bw * BEZEL))
    sw, sh = bw - 2 * bez, bh - 2 * bez
    r_body = bw * BODY_RADIUS
    r_screen = max(1, r_body - bez)

    phone = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    # body with a subtle titanium edge
    edge = Image.new("RGBA", (bw, bh), (58, 60, 66, 255))
    phone.paste(edge, (0, 0), _rounded((bw, bh), r_body))
    inset = max(1, round(bw * 0.006))
    inner = Image.new("RGBA", (bw - 2 * inset, bh - 2 * inset), (8, 8, 10, 255))
    phone.paste(inner, (inset, inset), _rounded(inner.size, r_body - inset))

    shot = Image.open(shot_path).convert("RGB")
    screen = _screen_content(shot, sw, sh, scroll_y, status_bar).convert("RGBA")
    phone.paste(screen, (bez, bez), _rounded((sw, sh), r_screen))

    # Dynamic Island
    iw, ih = sw * ISLAND_W, sw * ISLAND_H
    ix, iy = bez + (sw - iw) / 2, bez + sw * ISLAND_TOP
    d = ImageDraw.Draw(phone)
    d.rounded_rectangle((ix, iy, ix + iw, iy + ih), radius=ih / 2, fill=(0, 0, 0, 255))
    return phone


def build_card(shot_path, width_px: int, crop=None, radius: float = 0.05) -> Image.Image:
    """A cropped piece of a screenshot as a floating rounded card (no phone frame).

    crop is [left, top, right, bottom] in screenshot px; radius is a fraction of the card width.
    A list of crops gives separate cards (e.g. stacked notifications) that keep their
    relative positions, with the canvas showing through between them.
    """
    shot = Image.open(shot_path).convert("RGB")
    if crop and isinstance(crop[0], (list, tuple)):
        x0, y0 = min(c[0] for c in crop), min(c[1] for c in crop)
        x1, y1 = max(c[2] for c in crop), max(c[3] for c in crop)
        s = width_px / (x1 - x0)
        out = Image.new("RGBA", (int(width_px), round((y1 - y0) * s)), (0, 0, 0, 0))
        for c in crop:
            w, h = round((c[2] - c[0]) * s), round((c[3] - c[1]) * s)
            piece = shot.crop(tuple(int(v) for v in c)).resize((w, h), Image.LANCZOS)
            out.paste(piece, (round((c[0] - x0) * s), round((c[1] - y0) * s)), _rounded((w, h), width_px * radius))
        return out
    if crop:
        shot = shot.crop(tuple(int(v) for v in crop))
    size = (int(width_px), max(1, round(width_px * shot.height / shot.width)))
    card = shot.resize(size, Image.LANCZOS).convert("RGBA")
    card.putalpha(_rounded(size, size[0] * radius))
    return card


def composite_phone(canvas: Image.Image, phone: Image.Image, xy, tilt: float = 0.0, shadow: bool = True):
    """Rotate about the phone's centre and alpha-composite at top-left xy (pre-rotation)."""
    cx, cy = xy[0] + phone.width / 2, xy[1] + phone.height / 2
    rot = phone.rotate(-tilt, resample=Image.BICUBIC, expand=True) if tilt else phone
    px, py = cx - rot.width / 2, cy - rot.height / 2
    if shadow:
        blur = max(4, phone.width // 14)
        pad = blur * 3
        sh = Image.new("RGBA", (rot.width + 2 * pad, rot.height + 2 * pad), (0, 0, 0, 0))
        alpha = rot.getchannel("A").point(lambda a: int(a * 0.30))
        sh.paste((17, 24, 39, 255), (pad, pad + blur), alpha)
        sh = sh.filter(ImageFilter.GaussianBlur(blur))
        _paste_clipped(canvas, sh, (px - pad, py - pad))
    _paste_clipped(canvas, rot, (px, py))


def _paste_clipped(canvas, layer, xy):
    """alpha_composite that tolerates layers hanging off any canvas edge."""
    x, y = int(round(xy[0])), int(round(xy[1]))
    left, top = max(0, -x), max(0, -y)
    right = min(layer.width, canvas.width - x)
    bottom = min(layer.height, canvas.height - y)
    if right <= left or bottom <= top:
        return
    canvas.alpha_composite(layer.crop((left, top, right, bottom)), (x + left, y + top))
