"""Logo loading and alpha-correct compositing.

The source PNG is never redrawn or approximated: it is only resampled (Lanczos)
to the target size and composited with its own alpha channel.

- `raw`  : use the PNG's alpha as-is (for a transparent logo export).
- `tile` : opaque artwork (e.g. the app icon) masked to an iOS-style rounded
           square with an anti-aliased edge, optional soft shadow.
- `auto` : `raw` if the PNG has real transparency, otherwise `tile`.
"""
from __future__ import annotations

from PIL import Image, ImageChops, ImageDraw, ImageFilter


def has_transparency(img: Image.Image) -> bool:
    if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
        alpha = img.convert("RGBA").getchannel("A")
        return alpha.getextrema()[0] < 250
    return False


def _rounded_mask(size: int, radius_frac: float, oversample: int = 4) -> Image.Image:
    big = size * oversample
    m = Image.new("L", (big, big), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, big - 1, big - 1), radius=int(big * radius_frac), fill=255)
    return m.resize((size, size), Image.LANCZOS)


def prepare(path, box_px: int, style: str = "auto", radius_frac: float = 0.2237):
    src = Image.open(path)
    src.load()
    mode = style
    if style == "auto":
        mode = "raw" if has_transparency(src) else "tile"
    rgba = src.convert("RGBA")

    if mode == "raw":
        # fit inside box, preserve aspect ratio
        scale = min(box_px / rgba.width, box_px / rgba.height)
        size = (max(1, round(rgba.width * scale)), max(1, round(rgba.height * scale)))
        return rgba.resize(size, Image.LANCZOS), mode

    # tile: centre-crop to square, resize, apply rounded mask
    side = min(rgba.size)
    left, top = (rgba.width - side) // 2, (rgba.height - side) // 2
    sq = rgba.crop((left, top, left + side, top + side)).resize((box_px, box_px), Image.LANCZOS)
    mask = _rounded_mask(box_px, radius_frac)
    sq.putalpha(ImageChops.multiply(sq.getchannel("A"), mask))
    return sq, mode


def composite(canvas: Image.Image, logo: Image.Image, xy: tuple[int, int], shadow: bool = False):
    """Alpha-composite `logo` onto RGBA `canvas` at integer position xy (top-left)."""
    x, y = int(round(xy[0])), int(round(xy[1]))
    if shadow:
        s = max(2, logo.width // 14)
        pad = s * 3
        sh = Image.new("RGBA", (logo.width + pad * 2, logo.height + pad * 2), (0, 0, 0, 0))
        alpha = logo.getchannel("A").point(lambda a: int(a * 0.22))
        sh.paste((17, 24, 39, 255), (pad, pad + s // 2), alpha)
        sh = sh.filter(ImageFilter.GaussianBlur(s))
        canvas.alpha_composite(sh, (x - pad, y - pad))
    canvas.alpha_composite(logo, (x, y))
