"""Build the site's link-preview image from the site's own fonts.

LinkedIn, Slack, and most chat apps show this image when someone shares a
link to the site (the og:image tag in src/layouts/Layout.astro). It's a
1200 x 630 px title card set like the home page: name, what Zain does, and the
address, on the pine header color. Text stays well inside the edges because LinkedIn crops previews
slightly to 1.91:1.

Output: public/og-image.png

Setup and usage, from the repository root (same environment as the favicon):
  python3 -m venv .venv-scripts
  .venv-scripts/bin/pip install -r scripts/requirements.txt
  .venv-scripts/bin/python scripts/og-image/build.py

Besley and Atkinson Hyperlegible Next are licensed under the SIL Open Font
License 1.1, which permits artwork made from their glyphs.
"""

import io
from pathlib import Path

import skia
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parents[2]
FONTS = ROOT / "node_modules/@fontsource-variable"
BESLEY = FONTS / "besley/files/besley-latin-wght-normal.woff2"
ATKINSON = FONTS / "atkinson-hyperlegible-next/files/atkinson-hyperlegible-next-latin-wght-normal.woff2"
OUT = ROOT / "public/og-image.png"

WIDTH, HEIGHT = 1200, 630
MARGIN = 96

# Site tokens (src/styles/global.css, light theme).
PINE = "#1d3b31"
ON_PINE = "#ffffff"
ON_PINE_2 = "#d3dfd8"
MARK = "#ffe45c"

# Text, font, weight, size, colour, baseline.
LINES = [
    ("Zain Haq", BESLEY, 600, 128, ON_PINE, 250),
    ("Writing, content strategy,", ATKINSON, 400, 50, ON_PINE_2, 346),
    ("and AI review tools", ATKINSON, 400, 50, ON_PINE_2, 410),
    ("zainmhaq.com", ATKINSON, 700, 36, MARK, 534),
]


def typeface(path, weight):
    font = instantiateVariableFont(TTFont(path), {"wght": weight})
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
    canvas.clear(color(PINE))

    for text, path, weight, size, ink, baseline in LINES:
        font = skia.Font(typeface(path, weight), size)
        font.setSubpixel(True)
        font.setEdging(skia.Font.Edging.kSubpixelAntiAlias)
        # Shaped text applies the font's kerning. The blob's origin is the top
        # of the line, so offset by the ascent to land on the baseline.
        blob = skia.TextBlob.MakeFromShapedText(text, font)
        ascent = -font.getMetrics().fAscent
        canvas.drawTextBlob(blob, MARGIN, baseline - ascent, skia.Paint(Color=color(ink), AntiAlias=True))

    OUT.write_bytes(bytes(surface.makeImageSnapshot().encodeToData(skia.kPNG, 100)))
    print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
