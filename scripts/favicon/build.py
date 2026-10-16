"""Build the site favicons from Atkinson Hyperlegible Next.

The mark is "zh" set in Atkinson Hyperlegible Next, the site's own typeface,
fitted by hand-checked search to a 16-unit pixel grid. Every edge that can sit
on the grid does, so the icon renders crisply at 16, 32, and 48 px (each an
integer multiple of the grid) instead of blurring between pixels.

The fitted parameters live in FIT below. They are a reviewed design decision,
so the default run just renders them; --search re-runs the fit and prints the
best candidates without writing anything.

Outputs (in public/):
  favicon.svg           main icon for current browsers; swaps ink in dark mode
  favicon.ico           16, 32, and 48 px PNG frames for legacy browsers
  apple-touch-icon.png  180 x 180, opaque paper background, for iOS home screens

Setup and usage, from the repository root:
  python3 -m venv .venv-scripts
  .venv-scripts/bin/pip install -r scripts/requirements.txt
  .venv-scripts/bin/python scripts/favicon/build.py [--search]

Atkinson Hyperlegible Next is licensed under the SIL Open Font License 1.1,
which permits logos and artwork made from its glyphs.
"""

import argparse
import io
import struct
from functools import lru_cache
from pathlib import Path

import numpy as np
import skia
from fontTools.pens.basePen import BasePen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parents[2]
FONT = ROOT / "node_modules/@fontsource-variable/atkinson-hyperlegible-next/files/atkinson-hyperlegible-next-latin-wght-normal.woff2"
PUBLIC = ROOT / "public"

GRID = 16  # design grid, in pixels at 1x
INK = "#1a1a1a"  # --ink, light theme
INK_DARK = "#e6e6e6"  # --ink, dark theme
PAPER = "#ffffff"  # --paper, light theme

# Vertical metrics are fixed by the font: h is 708 units tall and z is 496,
# a 1.427 ratio that lands almost exactly on 10 px and 7 px. So the h spans
# rows 3-13 and the z rows 6-13, and every top and the baseline sit on the grid.
H_HEIGHT = 10
BASELINE = 13

# Result of `--search`, reviewed at 1x, 2x, and 3x on light and dark tabs.
# 760 is also the weight of the site's headlines. The search scored a few
# fits slightly higher, but only by widening the z and narrowing the h in
# opposite directions; this one keeps both letters close to the font's design.
FIT = {
    "weight": 760,  # Atkinson Hyperlegible Next wght axis, 200-800
    "z_sx": 0.92,  # horizontal scale of the z, on top of the font's proportions
    "h_sx": 0.90,  # horizontal scale of the h
    "z_left": 1.0,  # left edge of the z's ink, in grid units
    "h_left": 8.0,  # left edge of the h's ink, in grid units
}

# Hints for FIT, in grid units: (position in the fitted outline, snapped
# position). As in TrueType hinting, these edges move onto whole pixels and
# every other point is interpolated between them, so curves keep their shape.
# Result: 2 px stems and bars throughout, and the h's arch meets the z's
# x-height, so nothing sits between pixels except diagonals and curves.
HINTS = {
    "z": {
        # The font's top bar is inset by a fifth of a pixel at this size,
        # too small to see; square it up with the bottom bar.
        "x": [(1.0, 1.0), (1.18, 1.0), (6.91, 7.0), (7.09, 7.0)],
        "y": [(5.99, 6.0), (7.73, 8.0), (11.27, 11.0), (13.0, 13.0)],
    },
    "h": {
        "x": [(8.0, 8.0), (9.97, 10.0), (12.07, 12.0), (14.04, 14.0)],
        "y": [(3.0, 3.0), (5.79, 6.0), (13.0, 13.0)],
    },
}


@lru_cache(None)
def glyphs(weight):
    """Return {char: (glyph set, glyph name, ink bounds, advance)} at a weight."""
    font = instantiateVariableFont(TTFont(FONT), {"wght": weight})
    gs, cmap = font.getGlyphSet(), font.getBestCmap()
    out = {}
    for ch in "zh":
        name = cmap[ord(ch)]
        bounds = BoundsPen(gs)
        gs[name].draw(bounds)
        out[ch] = (gs, name, bounds.bounds, font["hmtx"][name][0])
    return out


def scale():
    """Font units to grid units, set by the h's height."""
    return H_HEIGHT / 708


def remap(v, anchors):
    """Piecewise-linear interpolation through (from, to) anchors."""
    anchors = sorted(anchors)
    if v <= anchors[0][0]:
        return v + anchors[0][1] - anchors[0][0]
    if v >= anchors[-1][0]:
        return v + anchors[-1][1] - anchors[-1][0]
    for (a0, b0), (a1, b1) in zip(anchors, anchors[1:]):
        if a0 <= v <= a1:
            return b0 + (v - a0) * (b1 - b0) / (a1 - a0)


class HintPen:
    """Moves points already in grid units according to a letter's hints."""

    def __init__(self, out, hints):
        self.out, self.hints = out, hints

    def _map(self, points):
        return [p if p is None else (remap(p[0], self.hints["x"]), remap(p[1], self.hints["y"])) for p in points]

    def moveTo(self, p):
        self.out.moveTo(*self._map([p]))

    def lineTo(self, p):
        self.out.lineTo(*self._map([p]))

    def qCurveTo(self, *points):
        self.out.qCurveTo(*self._map(points))

    def curveTo(self, *points):
        self.out.curveTo(*self._map(points))

    def closePath(self):
        self.out.closePath()

    def endPath(self):
        self.out.endPath()


def exact_hints(ch, recording):
    """Pin each hint to the outline coordinate it names (within 0.02 units).

    HINTS lists positions to two decimals for readability; snapping from the
    exact coordinate keeps every hinted edge exactly on the grid. A hint that
    matches nothing means FIT or the font changed, so the hints need review.
    """
    points = [p for _, pts in recording.value for p in pts if p is not None]
    exact = {}
    for axis, i in (("x", 0), ("y", 1)):
        values = {p[i] for p in points}
        exact[axis] = []
        for src, dst in HINTS[ch][axis]:
            match = min(values, key=lambda v: abs(v - src))
            if abs(match - src) > 0.02:
                raise SystemExit(f"Hint {ch} {axis}={src} matches no point in the outline; review HINTS.")
            exact[axis].append((match, dst))
    return exact


def draw(fit, out, letters="zh", hinted=True):
    """Draw the mark, in grid units, into a fontTools-style pen."""
    for ch, (gs, name, affine) in zip(letters, placements(fit, letters)):
        recording = RecordingPen()
        gs[name].draw(TransformPen(recording, affine))
        recording.replay(HintPen(out, exact_hints(ch, recording)) if hinted else out)


def placements(fit, letters="zh"):
    """Yield (glyph set, name, affine) for each letter, in grid units, y down."""
    s = scale()
    for ch in letters:
        gs, name, (x0, _, _, _), _ = glyphs(fit["weight"])[ch]
        sx = s * fit[f"{ch}_sx"]
        yield gs, name, (sx, 0, 0, -s, fit[f"{ch}_left"] - x0 * sx, BASELINE)


class SkiaPen(BasePen):
    def __init__(self, glyph_set, path):
        super().__init__(glyph_set)
        self.path = path

    def _moveTo(self, p):
        self.path.moveTo(*p)

    def _lineTo(self, p):
        self.path.lineTo(*p)

    def _qCurveToOne(self, p1, p2):
        self.path.quadTo(*p1, *p2)

    def _curveToOne(self, p1, p2, p3):
        self.path.cubicTo(*p1, *p2, *p3)

    def _closePath(self):
        self.path.close()


def mark_path(fit, k=1.0, dx=0.0, dy=0.0, letters="zh", hinted=True):
    """The mark as a skia.Path, scaled by k pixels per grid unit and offset."""
    path = skia.Path()
    draw(fit, TransformPen(SkiaPen(None, path), (k, 0, 0, k, dx, dy)), letters, hinted)
    return path


def render(fit, size, k, color, background=None, offset=0.0, letters="zh", hinted=True):
    surface = skia.Surface(size, size)
    canvas = surface.getCanvas()
    canvas.clear(skia.Color(*hex_rgb(background)) if background else skia.ColorTRANSPARENT)
    paint = skia.Paint(Color=skia.Color(*hex_rgb(color)), AntiAlias=True)
    canvas.drawPath(mark_path(fit, k, offset, offset, letters, hinted), paint)
    return surface.makeImageSnapshot()


def hex_rgb(value):
    value = value.lstrip("#")
    return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4))


def coverage(fit, letters="zh", hinted=False):
    """Alpha coverage of the mark at 1x on the 16 px grid."""
    return render(fit, GRID, 1, "#000000", letters=letters, hinted=hinted).toarray()[..., 3] / 255.0


def grey_mass(alpha):
    """Sum of partial coverage: 0 when every pixel is fully on or off."""
    return float(np.minimum(alpha, 1 - alpha).sum())


def search():
    """Fit weight, each letter's width, and its sub-pixel position to the grid.

    The letters don't overlap, so each one is fitted on its own: a small width
    change lets both of the h's stems land on whole pixels, as a type designer
    hinting a single glyph would do. Whole-pixel shifts don't change blur, so
    they're chosen afterwards to keep the font's own letter spacing and centre
    the pair. Width changes are penalised so the letters stay true to the font.
    """
    s, results = scale(), []
    widths = np.round(np.arange(0.88, 1.081, 0.01), 2)
    for weight in range(700, 801, 5):
        g = glyphs(weight)
        best = {}
        for ch in "zh":
            trials = []
            for sx in widths:
                for f in np.arange(0, 1, 0.125):
                    probe = {"weight": weight, f"{ch}_sx": sx, f"{ch}_left": 1 + f}
                    blur = grey_mass(coverage(probe, letters=ch))
                    trials.append((blur + abs(sx - 1) * 4, blur, float(sx), float(f)))
            best[ch] = min(trials)
        z_sx, h_sx = best["z"][2], best["h"][2]
        width = {ch: (g[ch][2][2] - g[ch][2][0]) * s * best[ch][2] for ch in "zh"}
        # The font's own gap: z's right sidebearing plus h's left one.
        natural_gap = (g["z"][3] - g["z"][2][2]) * s * z_sx + g["h"][2][0] * s * h_sx
        for z_int in range(0, 3):
            z_left = z_int + best["z"][3]
            first_h = int(z_left + width["z"])
            for h_int in range(first_h, first_h + 3):
                h_left = h_int + best["h"][3]
                gap = h_left - (z_left + width["z"])
                right = GRID - (h_left + width["h"])
                if not (0.6 <= gap <= 1.8) or min(z_left, right) < 0.25 or abs(right - z_left) > 1.0:
                    continue
                fit = {"weight": weight, "z_sx": z_sx, "h_sx": h_sx, "z_left": float(z_left), "h_left": float(h_left)}
                blur = grey_mass(coverage(fit))
                penalty = abs(gap - natural_gap) + abs(right - z_left) / 2 + (abs(z_sx - 1) + abs(h_sx - 1)) * 4
                results.append((round(blur + penalty, 3), round(blur, 3), round(gap, 3), round(natural_gap, 3), fit))
    results.sort(key=lambda r: r[0])
    print("score   blur    gap     natural parameters")
    for row in results[:12]:
        print("  ".join(f"{v:<6}" if not isinstance(v, dict) else str(v) for v in row))


def svg(fit):
    pen = SVGPathPen(None, ntos=lambda v: f"{v:.3f}".rstrip("0").rstrip("."))
    draw(fit, pen)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {GRID} {GRID}">'
        f"<style>path{{fill:{INK}}}@media (prefers-color-scheme:dark){{path{{fill:{INK_DARK}}}}}</style>"
        f'<path d="{pen.getCommands()}"/></svg>\n'
    )


def png_bytes(image):
    return bytes(image.encodeToData(skia.kPNG, 100))


def ico(frames):
    """An ICO with PNG-compressed frames: [(size, png bytes)]."""
    header = struct.pack("<HHH", 0, 1, len(frames))
    offset, entries, data = 6 + 16 * len(frames), b"", b""
    for size, png in frames:
        entries += struct.pack("<BBBBHHII", size % 256, size % 256, 0, 0, 1, 32, len(png), offset + len(data))
        data += png
    return header + entries + data


def build():
    if None in FIT.values():
        raise SystemExit("FIT has no parameters yet. Run with --search and copy the chosen row into FIT.")
    (PUBLIC / "favicon.svg").write_text(svg(FIT))
    frames = [(n, png_bytes(render(FIT, n, n / GRID, INK))) for n in (16, 32, 48)]
    (PUBLIC / "favicon.ico").write_bytes(ico(frames))
    # 180 px touch icon: the 16-unit design at 9x (144 px) centred on an
    # opaque background, leaving at least 20 px of padding around the mark.
    (PUBLIC / "apple-touch-icon.png").write_bytes(png_bytes(render(FIT, 180, 9, INK, background=PAPER, offset=18)))
    for name in ("favicon.svg", "favicon.ico", "apple-touch-icon.png"):
        print(f"wrote public/{name} ({(PUBLIC / name).stat().st_size} bytes)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--search", action="store_true", help="re-run the pixel-fit search and print candidates")
    args = parser.parse_args()
    search() if args.search else build()
