"""Build the site's link-preview image.

LinkedIn, Slack, and most chat apps show this image when someone shares a
link to the site (the og:image tag in src/layouts/Layout.astro). It's a
1200 x 630 px card set like the home page: name, subject, and a strip drawn
from the writing samples. Text stays well inside the edges because LinkedIn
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
SAMPLES = ROOT / "src/content/samples"
OUT = ROOT / "public/og-image.png"

WIDTH, HEIGHT = 1200, 630
MARGIN = 72

# Site tokens (src/styles/global.css, light theme).
PAPER = "#ffffff"
INK = "#111111"
INK_2 = "#444444"
SIGNAL = "#ff4d1a"

# Text, style, size, colour, baseline, letter-spacing in em (as on the home page).
LINES = [
    ("Zain Haq", "bold", 216, INK, 236, -0.055),
    ("Documentation, content strategy,", "bold", 42, INK, 338, -0.01),
    ("and knowledge systems", "bold", 42, INK, 388, -0.01),
]
STRIP = (452, 630)  # top and bottom; runs off three edges


def typeface(style):
    font = TTFont(FONTS / f"heros-web-{style}.woff2")
    font.flavor = None
    buf = io.BytesIO()
    font.save(buf)
    return skia.Typeface.MakeFromData(skia.Data.MakeWithCopy(buf.getvalue()))


def color(value):
    value = value.lstrip("#")
    return skia.Color(*(int(value[i : i + 2], 16) for i in (0, 2, 4)))


def blocks(body):
    """The same reading of a Markdown body as src/structure.ts."""
    out, fenced = [], False
    for line in body.split("\n"):
        text = line.strip()
        if text.startswith("```"):
            fenced = not fenced
            continue
        if not text:
            continue
        kind = ("code" if fenced else "heading" if re.match(r"#{1,6}\s", text)
                else "table" if text.startswith("|")
                else "list" if re.match(r"([-*]|\d+\.)\s", text) else "text")
        words = sum(1 for w in text.split() if re.search(r"\w", w))
        if out and out[-1][0] == kind != "heading":
            out[-1][1] += words
        else:
            out.append([kind, words])
    return out


def draw_strip(canvas):
    top, bottom = STRIP
    ink, signal = (skia.Paint(Color=color(c)) for c in (INK, SIGNAL))

    def rect(x, y, w, h, paint=ink):
        canvas.drawRect(skia.Rect.MakeXYWH(x, y, w, h), paint)

    body = (SAMPLES / "authenticate-to-the-cove-api.md").read_text().split("---", 2)[2]
    x = 0
    for kind, words in blocks(body):
        w = 7 if kind == "heading" else max(4, round(words * 0.7))
        if kind == "heading":
            rect(x, top, w, bottom - top, signal)
        elif kind == "code":
            rect(x, top, w, bottom - top)
        elif kind == "table":
            for gx in range(0, w, 11):
                rect(x + gx, top, 1.5, bottom - top)
            for y in range(top, bottom, 11):
                rect(x, y, w, 1.5)
        else:
            step = 6 if kind == "text" else 12
            for y in range(top, bottom, step):
                rect(x, y, w, step / 2)
        x += w + 3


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
    draw_strip(canvas)
    OUT.write_bytes(bytes(surface.makeImageSnapshot().encodeToData(skia.kPNG, 100)))
    print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
