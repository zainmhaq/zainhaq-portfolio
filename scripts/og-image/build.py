"""Build the site's link-preview image from Atkinson Hyperlegible Next.

LinkedIn, Slack, and most chat apps show this image when someone shares a
link to the site (the og:image tag in src/layouts/Layout.astro). It's a
1200 x 630 px title card set like the home page: name, role, a rule, and the
address. Text stays well inside the edges because LinkedIn crops previews
slightly to 1.91:1.

Output: public/og-image.png

Setup and usage, from the repository root (same environment as the favicon):
  python3 -m venv .venv-scripts
  .venv-scripts/bin/pip install -r scripts/requirements.txt
  .venv-scripts/bin/python scripts/og-image/build.py

Atkinson Hyperlegible Next is licensed under the SIL Open Font License 1.1,
which permits artwork made from its glyphs.
"""

import io
from pathlib import Path

import skia
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parents[2]
FONT = ROOT / "node_modules/@fontsource-variable/atkinson-hyperlegible-next/files/atkinson-hyperlegible-next-latin-wght-normal.woff2"
OUT = ROOT / "public/og-image.png"

WIDTH, HEIGHT = 1200, 630
MARGIN = 96

# Site tokens (src/styles/global.css, light theme).
PAPER = "#ffffff"
INK = "#1a1a1a"
INK_2 = "#4d4d4d"
BLUE = "#2342b5"

# Text, weight, size, colour, baseline. Weights match the site: 760 for the
# name (the headline weight), 400 for body text, 700 for labels.
LINES = [
    ("Zain Haq", 760, 120, INK, 262),
    ("Technical Writer at Amazon", 400, 46, INK_2, 338),
    ("zainmhaq.com", 700, 34, BLUE, 512),
]
RULE_Y = 432  # the same full-width block line that separates sections on the site


def typeface(weight):
    font = instantiateVariableFont(TTFont(FONT), {"wght": weight})
    font.flavor = None
    buf = io.BytesIO()
    font.save(buf)
    return skia.Typeface.MakeFromData(skia.Data.MakeWithCopy(buf.getvalue()))


def color(value):
    value = value.lstrip("#")
    return skia.Color(*(int(value[i : i + 2], 16) for i in (0, 2, 4)))


def build():
    surface = skia.Surface(WIDTH, HEIGHT)
    canvas = surface.getCanvas()
    canvas.clear(color(PAPER))

    for text, weight, size, ink, baseline in LINES:
        font = skia.Font(typeface(weight), size)
        font.setSubpixel(True)
        font.setEdging(skia.Font.Edging.kSubpixelAntiAlias)
        # Shaped text applies the font's kerning. The blob's origin is the top
        # of the line, so offset by the ascent to land on the baseline.
        blob = skia.TextBlob.MakeFromShapedText(text, font)
        ascent = -font.getMetrics().fAscent
        canvas.drawTextBlob(blob, MARGIN, baseline - ascent, skia.Paint(Color=color(ink), AntiAlias=True))

    canvas.drawRect(skia.Rect.MakeXYWH(MARGIN, RULE_Y, WIDTH - 2 * MARGIN, 2), skia.Paint(Color=color(INK)))

    OUT.write_bytes(bytes(surface.makeImageSnapshot().encodeToData(skia.kPNG, 100)))
    print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
