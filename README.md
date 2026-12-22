# Glydy Marketing Banners

Deterministic, code-driven generator for square (1:1) Glydy marketing banners. All text is typeset with real fonts, so there are no AI text artifacts. The real `glydy.png` is composited with correct alpha, never redrawn.

```
glydy-marketing-banners/
├── main.py                 # CLI
├── generator/
│   ├── config.py           # defaults, merge order, validation
│   ├── typography.py       # measuring, *accent* markup, wrapping, tracking
│   ├── logo.py             # alpha-correct logo compositing
│   └── render.py           # layout engine + auto-fit + drawing
├── assets/
│   ├── glydy.png           # logo with wordmark (copied from airporter-ios Assets.xcassets/logo.imageset)
│   ├── glydy-icon.png      # icon-only mark (copied from airporter-ios AppIcon.appiconset)
│   └── fonts/              # Inter / Inter Display (SIL OFL, see OFL-Inter.txt)
├── configs/                # one JSON per banner + campaign.json (batch)
└── output/                 # renders land here (git-ignored)
```

## Setup

```bash
cd glydy-marketing-banners
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt     # just Pillow
```

## Run

```bash
# one banner from a config
python main.py -c configs/inbound-delay.json

# every banner in a campaign
python main.py -c configs/campaign.json

# feature pack (prompts and screenshots in docs/): text-only posts, then screenshot posts
python main.py -c configs/feature-pack-text.json
python main.py -c configs/feature-pack-mockups.json

# straight from the command line
python main.py \
  --badge "Inbound aircraft intel" \
  --headline "Your flight is on time.\n*Your plane isn't.*" \
  --subtitle "Local weather can be pristine while your plane is still trapped miles away." \
  --stat 40% --stat-label "of flight delays are caused by a late-arriving inbound aircraft." \
  --logo-position bottom-right --out output/quick.png

# override any config key, e.g. charcoal accent at 2x resolution
python main.py -c configs/inbound-delay.json --set palette.accent=#111827 --set canvas.size=2400
```

`python main.py -h` lists every flag. CLI flags override the config file, and `--set key.path=value` reaches any key (values are parsed as JSON when possible).

## Copy markup

- `*phrase*` renders the phrase in the accent colour (headline, subtitle, stat label). Use `\*` for a literal asterisk.
- `\n` forces a line break (inside JSON strings, write it as `\n`).

## Config reference

Every key is optional except `headline`. Full defaults are in `generator/config.py`.

| Key | What it does |
|---|---|
| `badge` | Small uppercase pill in the top row |
| `headline` | Main line. Balanced wrapping, so you never get a single-word last line |
| `subtitle` | Gray supporting copy |
| `stat` | `{"value": "40%", "label": "..."}`: big accent numeral with its label alongside |
| `rotation` | Aircraft-rotation strip: `stops` (`code`, `time`, `you`) and `segments` (`label`, `status`: `on_time`, `late`). See `configs/rotation-cascade.json` |
| `footer` | Small line in the bottom row, opposite the logo |
| `phone` | iPhone mockup of a real screenshot: `screenshot`, `scroll_y` (screenshot row shown under the status bar), `x`, `y`, `width`, `tilt`, `text_width` (share of the width left for text). Bleeds off the canvas edge if placed past it. See `generator/phone.py` and `configs/feature-pack-mockups.json` |
| `card` | A cropped screenshot as a floating rounded card, with no phone frame: `screenshot`, `crop` (`[left, top, right, bottom]` in screenshot px, or a list of those for separate stacked cards), `x`, `y`, `width`, `radius`, `tilt`, `text_width`. Use either `phone` or `card`, not both |
| `logo.position` | `top-left` · `top-right` · `bottom-left` · `bottom-right` · `none` |
| `logo.size` / `logo.path` / `logo.style` | Box size in design px; path to the PNG; `auto` · `tile` · `raw` |
| `layout.order` | Order of the content blocks, e.g. `["headline","stat","subtitle"]` |
| `layout.valign` | `top` · `center` · `bottom` within the free area |
| `palette.*` | `primary` #111827, `secondary` #4B5563, `accent` #2FAFC6, `accent_text` #217C8C, `badge_bg` #E6F6F9, `alert` |
| `type.*` | Sizes, leading and tracking for each text role |
| `canvas.size` | Output pixel size (square). The layout scales proportionally |
| `output` | `.png` · `.jpg` · `.webp` (WebP is lossless) |
| `debug` | Draws the safe-area guides |

A campaign file holds `shared` (merged into every banner) and `banners` (a list of config paths or inline configs). Each banner is written to `output/<name>.png` unless it sets `output`.

## How it guarantees nothing clips

1. Everything sits inside a 96px safe area (all values are in 1200px design space).
2. Text is wrapped with pixel-accurate glyph measurement, including tracking. A word longer than the line is hard-broken.
3. The content stack is measured before drawing. If it doesn't fit the free area, or the headline goes over `max_headline_lines`, all type and gaps shrink together in 4% steps.
4. If the copy still doesn't fit at `layout.min_scale` (default 60%), the run fails with a clear message and exit code 1. It never silently overflows.

When type was shrunk, the CLI says so: `✓ name: path (type auto-fit to 88%)`.

## Logo handling

The shipped `glydy.png` files are **opaque** 1024² app icons (navy background, no alpha channel). With `logo.style: auto`, the generator:

- renders an **opaque** PNG as an iOS-style rounded tile: Lanczos-resampled once at final resolution, anti-aliased squircle mask, soft shadow;
- composites a PNG with **real transparency** as-is, using its own alpha.

To show the bare mark without the navy square, export a transparent PNG from the source artwork (with the wordmark in charcoal, since cream text vanishes on white), drop it in `assets/`, and point `logo.path` at it. No code changes needed.

## Brand notes

- Brand accent `#2FAFC6` is 2.6:1 contrast on white, so it is used for large display text (headline highlight, stat numerals, rotation marker). Small accent text such as badges and labels uses `accent_text` `#217C8C` (4.85:1, WCAG AA).
- Fonts are Inter / Inter Display (SIL Open Font License, bundled), the closest freely redistributable match to SF Pro. To use SF Pro on a Mac, point `fonts.*` at your local SF Pro `.otf`/`.ttf` files (check Apple's font licence for marketing use).
