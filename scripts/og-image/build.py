"""Build the site's link-preview image.

LinkedIn, Slack, and most chat apps show this image when someone shares a
link to the site (the og:image tag in src/layouts/Layout.astro). It's a
1200 x 630 px card set like the home page: name, subject, and a drawing
of one of the writing samples. Text stays well inside the edges because LinkedIn
crops previews slightly to 1.91:1.

Output: public/og-image.png

Setup and usage, from the repository root (same environment as the favicon):
  python3 -m venv .venv-scripts
  .venv-scripts/bin/pip install -r scripts/requirements.txt
  .venv-scripts/bin/python scripts/og-image/build.py
"""

import io
import subprocess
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
STRIP = (446, 630)  # top and bottom; runs off the right edge
MODULE = 8


def typeface(style):
    font = TTFont(FONTS / f"heros-web-{style}.woff2")
    font.flavor = None
    buf = io.BytesIO()
    font.save(buf)
    return skia.Typeface.MakeFromData(skia.Data.MakeWithCopy(buf.getvalue()))


def color(value):
    value = value.lstrip("#")
    return skia.Color(*(int(value[i : i + 2], 16) for i in (0, 2, 4)))


# Set by src/structure.ts, so that the card always matches the site. Prints
# one line of path data for each colour.
DRAW = """
import { readFileSync } from 'node:fs';
const { draw, flow, parse } = await import(process.argv[1]);
const body = readFileSync(process.argv[2], 'utf8').replace(/^---[\\s\\S]*?\\n---/, '');
const paths = { ink: '', signal: '' };
flow(parse(body), Number(process.argv[3])).forEach((column, i) =>
  column.forEach((p) => {
    paths[p.block.kind === 'heading' ? 'signal' : 'ink'] += draw(p, i * 12);
  })
);
console.log(paths.ink);
console.log(paths.signal);
"""


def draw_document(canvas):
    top, bottom = STRIP
    result = subprocess.run(
        ["node", "--experimental-strip-types", "--no-warnings", "--input-type=module",
         "-e", DRAW, str(ROOT / "src/structure.ts"),
         str(SAMPLES / "cove-commerce-accelerator-for-meridian-oms.md"),
         str((bottom - top) // MODULE)],
        check=True, capture_output=True, text=True,
    )
    paths = "".join(
        f'<path d="{data}" fill="{value}"/>'
        for data, value in zip(result.stdout.splitlines(), (INK, SIGNAL))
    )
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}">'
        f'<g transform="translate({MARGIN} {top}) scale({MODULE})">{paths}</g></svg>'
    )
    skia.SVGDOM.MakeFromStream(skia.MemoryStream(svg.encode())).render(canvas)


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
    draw_document(canvas)
    OUT.write_bytes(bytes(surface.makeImageSnapshot().encodeToData(skia.kPNG, 100)))
    print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
