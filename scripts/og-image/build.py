"""Build the site's link-preview image.

LinkedIn, Slack, and most chat apps show this image when someone shares a
link to the site (the og:image tag in src/layouts/Layout.astro). It's a
1200 x 630 px card set like the home page: name, subject, and one bar
for each document on the site. Text stays well inside the edges because LinkedIn
crops previews slightly to 1.91:1.

Output: public/og-image.png

Setup and usage, from the repository root (same environment as the favicon):
  python3 -m venv .venv-scripts
  .venv-scripts/bin/pip install -r scripts/requirements.txt
  .venv-scripts/bin/python scripts/og-image/build.py
"""

import io
import re
from pathlib import Path

import skia
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[2]
FONTS = ROOT / "src/fonts"
CONTENT = ROOT / "src/content"
OUT = ROOT / "public/og-image.png"

WIDTH, HEIGHT = 1200, 630
MARGIN = 72

# Site tokens (src/styles/global.css, light theme).
PAPER = "#ffffff"
INK = "#000000"
INK_2 = "#444444"

# Text, style, size, colour, baseline, letter-spacing in em (as on the home page).
LINES = [
    ("Zain Haq", "bold", 216, INK, 236, -0.055),
    ("Documentation, content strategy,", "bold", 42, INK, 338, -0.01),
    ("and knowledge systems", "bold", 42, INK, 388, -0.01),
]
BARS_TOP, BAR, BAR_GAP = 446, 20, 8  # as on the home page


def typeface(style):
    font = TTFont(FONTS / f"heros-web-{style}.woff2")
    font.flavor = None
    buf = io.BytesIO()
    font.save(buf)
    return skia.Typeface.MakeFromData(skia.Data.MakeWithCopy(buf.getvalue()))


def color(value):
    value = value.lstrip("#")
    return skia.Color(*(int(value[i : i + 2], 16) for i in (0, 2, 4)))


def body(path):
    return path.read_text().split("\n---\n", 1)[1]


def draw_bars(canvas):
    """One bar per document, as in src/components/Lengths.astro."""
    order = lambda p: int(re.search(r"^order: (\d+)$", p.read_text(), re.M)[1])
    files = [CONTENT / "projects/doc-health.md", *sorted(CONTENT.glob("samples/*.md"), key=order)]
    words = [len(body(f).split()) for f in files]
    paint = skia.Paint(Color=color(INK), AntiAlias=True)
    for i, n in enumerate(words):
        y = BARS_TOP + i * (BAR + BAR_GAP)
        right = MARGIN + (WIDTH - 2 * MARGIN) * n / max(words)
        path = skia.Path()
        path.addPoly([(MARGIN, y), (right, y), (right - BAR, y + BAR), (MARGIN, y + BAR)], True)
        canvas.drawPath(path, paint)


def build():
    surface = skia.Surface(WIDTH, HEIGHT)
    canvas = surface.getCanvas()
    canvas.clear(color(PAPER))
    for text, style, size, ink, baseline, spacing in LINES:
        font = skia.Font(typeface(style), size)
        font.setSubpixel(True)
        font.setEdging(skia.Font.Edging.kSubpixelAntiAlias)
        x = MARGIN - (0.035 * size if size > 100 else 0)
        for char in text:
            canvas.drawString(char, x, baseline, font, skia.Paint(Color=color(ink), AntiAlias=True))
            x += font.measureText(char) + spacing * size
    draw_bars(canvas)
    OUT.write_bytes(bytes(surface.makeImageSnapshot().encodeToData(skia.kPNG, 100)))
    print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
