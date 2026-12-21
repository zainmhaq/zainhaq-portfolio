"""Build the site's web fonts from TeX Gyre Heros.

TeX Gyre Heros is the GUST e-foundry's extended version of URW Nimbus Sans, the
free counterpart to Helvetica. This script keeps the Latin characters the site
needs and writes WOFF2 files. The GUST Font License asks that changed versions
carry a different name, so the output is named "Heros Web".

Source fonts: https://www.gust.org.pl/projects/e-foundry/tex-gyre/heros
(on Debian and Ubuntu, the fonts-texgyre package)

Usage, from the repository root (see the README for the environment):
  .venv-scripts/bin/python scripts/fonts/build.py /path/to/tex-gyre

Output: src/fonts/heros-web-{regular,italic,bold}.woff2
"""

import sys
from pathlib import Path

from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont

OUT = Path(__file__).resolve().parents[2] / "src/fonts"
UNICODES = [*range(0x20, 0x7F), *range(0xA0, 0x180), 0x2010, 0x2011, 0x2013, 0x2014,
            0x2018, 0x2019, 0x201C, 0x201D, 0x2022, 0x2026, 0x20AC, 0x2122, 0x2212]


def build(source, style):
    font = TTFont(source / f"texgyreheros-{style}.otf")
    options = Options()
    options.layout_features = ["kern", "liga", "tnum", "lnum", "ccmp", "locl", "mark"]
    options.name_IDs = ["*"]
    subsetter = Subsetter(options)
    subsetter.populate(unicodes=UNICODES)
    subsetter.subset(font)
    for record in font["name"].names:
        if record.nameID in (1, 3, 4, 6, 16):
            text = record.toUnicode().replace("TeX Gyre Heros", "Heros Web").replace("TeXGyreHeros", "HerosWeb")
            record.string = text
    font["CFF "].cff.fontNames = [f"HerosWeb-{style.capitalize()}"]
    font.flavor = "woff2"
    out = OUT / f"heros-web-{style}.woff2"
    font.save(out)
    print(f"wrote {out.name} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    for style in ("regular", "italic", "bold"):
        build(Path(sys.argv[1]), style)
