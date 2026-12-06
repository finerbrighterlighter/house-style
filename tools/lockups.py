#!/usr/bin/env python3
"""Build the duck + wordmark lockups into assets/lockup/.

This is the merge step: it reads the wordmark SVG files and draws the logo
duck with the duck_logo package. Run it in the duck_logo conda env:

    ~/miniconda3/bin/conda run -n duck_logo python tools/lockups.py

Rules (tested by the owner with mock-ups and blind reviews):
- The duck stands left of the wordmark; the duck bottom sits on the ink
  bottom of the wordmark ("teza" baseline).
- Duck height: 1.15 x the single-line ink height, 0.85 x the stacked ink height.
- Gap: 0.3 x the wordmark ink height.
- The duck cells take the wordmark ink; the beak follows the duck beak table.
- Hollow pairs with hollow of the same line weight.
- Clear space: the larger of 1 wordmark x-height and 1 duck cell.
Only the duck + wordmark pairs are made. The ht monogram is never paired.
"""
from __future__ import annotations

import io
import os
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

from PIL import Image

from duck_logo import grid, hollow, svg
from duck_logo.colour import BARE, GROUNDS, PALETTE

ROOT = Path(__file__).resolve().parent.parent
WORDMARK_DIR = Path(os.environ.get("WORDMARK_SVG_DIR", ROOT.parent / "wordmark/out/svg"))
OUT = ROOT / "assets/lockup"

LAYOUTS = ["single", "stacked"]
STYLES = ["", "mono", "hollow", "hollow-thin"]
DUCK_HEIGHT = {"single": 1.15, "stacked": 0.85}  # x wordmark ink height
GAP = 0.3  # x wordmark ink height
WORDMARK_MM = {"single": 120, "stacked": 60}  # print width of the wordmark part, as the wordmark PDFs
PDFS = ["navy", "mono-black", "hollow-navy", "hollow-black"]
PNG_WIDTHS = [1024, 2048]
PNGS = ["navy-on-white", "white-on-navy"]

Bounds = tuple[float, float, float, float]


def _viewbox(text: str) -> tuple[float, float, float, float]:
    return tuple(float(v) for v in re.search(r'viewBox="([^"]+)"', text).group(1).split())


def _alpha(path: Path, width: int) -> Image.Image:
    png = subprocess.run(["rsvg-convert", "-w", str(width), str(path)], capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(png)).convert("RGBA").getchannel("A")


@lru_cache(maxsize=None)
def source(layout: str, style: str) -> tuple[str, str, Bounds]:
    """(file name, inner markup in navy, ink bounds in file units)."""
    suffix = f"-{style}" if style in hollow.BANDS else ""
    name = f"{layout}{suffix}-navy.svg"
    path = WORDMARK_DIR / name
    if not path.exists():
        sys.exit(f"wordmark file missing: {path}")
    text = path.read_text()
    vx, vy, vw, _ = _viewbox(text)
    alpha = _alpha(path, 2000)
    l, t, r, b = alpha.point(lambda a: 255 if a > 128 else 0).getbbox()
    s = vw / alpha.width
    inner = re.sub(r"^\s*<svg[^>]*>|</svg>\s*$", "", text.strip())
    navy = re.compile(re.escape(PALETTE["navy"]), re.IGNORECASE)
    if not navy.search(inner):
        sys.exit(f"no navy {PALETTE['navy']} to recolour in {path}")
    inner = navy.sub(PALETTE["navy"], inner)
    return name, inner, (vx + l * s, vy + t * s, (r - l) * s, (b - t) * s)


@lru_cache(maxsize=None)
def stem(layout: str) -> float:
    """Width of the h stem in file units, sampled 15 % down from the ink top."""
    path = WORDMARK_DIR / f"{layout}-navy.svg"
    _, _, (wx, wy, ww, wh) = source(layout, "")
    vw = _viewbox(path.read_text())[2]
    alpha = _alpha(path, 4000)
    s = vw / alpha.width
    y = int((wy + 0.15 * wh) / s)
    row = [alpha.getpixel((x, y)) > 128 for x in range(alpha.width)]
    start = row.index(True)
    return (row.index(False, start) - start) * s


@lru_cache(maxsize=None)
def x_height(layout: str) -> float:
    """Wordmark clear space (1 x-height): the margin in its on-white file."""
    bare = _viewbox((WORDMARK_DIR / f"{layout}-navy.svg").read_text())[2]
    grounded = _viewbox((WORDMARK_DIR / f"{layout}-navy-on-white.svg").read_text())[2]
    return (grounded - bare) / 2


def build(layout: str, style: str, ink: str, ground: str | None) -> str:
    name, inner, (wx, wy, ww, wh) = source(layout, style)
    inner = inner.replace(PALETTE["navy"], PALETTE[ink])
    dw, dh = grid.size()
    k = DUCK_HEIGHT[layout] * wh / dh
    if style in hollow.BANDS:
        body, _, _ = hollow.duck_body(style, ink, ground, band=hollow.RATIO[style] * stem(layout) / k)
    else:
        body, _, _ = svg.duck_body(style, ink, ground)
    gap = GAP * wh
    H = max(dh * k, wh)
    T = dw * k + gap + ww
    duck = f'<g data-part="duck" transform="translate(0 {H - dh * k:g}) scale({k:g})">{body}</g>'
    word = (f'<g data-part="wordmark" data-source="{name}" '
            f'transform="translate({dw * k + gap - wx:g} {H - (wy + wh):g})">{inner}</g>')
    clear = max(x_height(layout), grid.CELL * k)
    return svg.document(duck + word, T, H, ground, clear=clear)


def name_of(layout: str, style: str, ink: str, ground: str | None) -> str:
    return "-".join(p for p in ("lockup", layout, style, ink) if p) + (f"-on-{ground}" if ground else "")


def matrix():
    for layout in LAYOUTS:
        for style in STYLES:
            pairs = [(i, None) for i in BARE] + list(GROUNDS)
            if style == "":
                pairs = [(i, g) for i, g in pairs if i != "black"]
            for ink, ground in pairs:
                yield layout, style, ink, ground


def main() -> int:
    for sub in ("svg", "pdf", "png"):
        (OUT / sub).mkdir(parents=True, exist_ok=True)
        for f in (OUT / sub).iterdir():
            f.unlink()
    n = 0
    for layout, style, ink, ground in matrix():
        (OUT / "svg" / f"{name_of(layout, style, ink, ground)}.svg").write_text(build(layout, style, ink, ground))
        n += 1
    for layout in LAYOUTS:
        wvw = _viewbox((WORDMARK_DIR / f"{layout}-navy.svg").read_text())[2]
        for tag in PDFS:
            src = OUT / "svg" / f"lockup-{layout}-{tag}.svg"
            mm = WORDMARK_MM[layout] * _viewbox(src.read_text())[2] / wvw
            subprocess.run(["rsvg-convert", "-f", "pdf", f"--width={mm:.2f}mm", "--keep-aspect-ratio",
                            str(src), "-o", str(OUT / "pdf" / f"lockup-{layout}-{tag}.pdf")], check=True)
        for tag in PNGS:
            src = OUT / "svg" / f"lockup-{layout}-{tag}.svg"
            for w in PNG_WIDTHS:
                subprocess.run(["rsvg-convert", "-w", str(w), str(src),
                                "-o", str(OUT / "png" / f"lockup-{layout}-{tag}-{w}.png")], check=True)
    print(f"svg {n}, pdf {len(LAYOUTS) * len(PDFS)}, png {len(LAYOUTS) * len(PNGS) * len(PNG_WIDTHS)}")
    print({l: {"x_height": round(x_height(l), 1), "duck_cell": round(grid.CELL * DUCK_HEIGHT[l] * source(l, '')[2][3] / grid.size()[1], 1)} for l in LAYOUTS})
    return 0


if __name__ == "__main__":
    sys.exit(main())
