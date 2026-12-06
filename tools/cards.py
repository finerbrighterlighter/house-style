#!/usr/bin/env python3
"""Build the business card front (lockup) as SVG and print PDF.

Page = trim + 3 mm bleed on each side, in mm. The printer adds crop marks.
The back is the wordmark crop tile, copied from the wordmark project.

    python3 tools/cards.py

Public files (placeholder text) go to assets/cards/.
If private/card.json exists, a print PDF with the real text goes to exports/
(both folders are git-ignored). card.json keys: "lines" (list of strings, the
first is set bold) and "muted" (indexes of lines set in grey, default [1]).
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORDMARK_SRC = Path(os.environ.get("WORDMARK_SRC", ROOT.parent / "wordmark/src"))
sys.path.insert(0, str(WORDMARK_SRC))
from wordmark.pdfbox import set_print_boxes  # noqa: E402  (pure Python: TrimBox + BleedBox)
LOCKUP = ROOT / "assets/lockup/svg/lockup-single-navy.svg"
FONT_DIR = Path(os.environ.get("HOUSE_FONT_DIR", ROOT.parent / "wordmark/fonts"))
OUT, EXPORT, PRIVATE = ROOT / "assets/cards", ROOT / "exports", ROOT / "private/card.json"

NAVY, GREY = "#00205B", "#4A5568"
BLEED = 3.0  # mm
SIZES = ((85, 55), (90, 55))
MARK_W = 45.0  # mm, lockup width (guide chapter 6)
XH = 481.0  # wordmark x-height in lockup file units (clear space of the lockup)
FAMILY = "'Atkinson Hyperlegible Next', Verdana, sans-serif"
TEXT_PT, LINE = 7.0, 1.45  # point size, line step / size
PT = 25.4 / 72  # mm per point
CAP, DESC = 0.668, 0.316  # Atkinson Hyperlegible Next: cap height, typo descender (em)
PLACEHOLDER = ["Role", "Department · Institution", "name@example.org", "example.org · ORCID 0000-0000-0000-0000"]


def front(size_mm: tuple[int, int], lines: list[str], muted: list[int] = (1,)) -> str:
    w, h = size_mm
    text = LOCKUP.read_text()
    vb = re.search(r'viewBox="([^"]+)"', text).group(1)
    vw, vh = (float(v) for v in vb.split()[2:])
    k = MARK_W / vw
    inset = XH * k  # 1 x-height from the trim: clear space, more than the 4 mm safe margin
    x, y = BLEED + inset, BLEED + inset
    inner = re.sub(r"^\s*<svg[^>]*>|</svg>\s*$", "", text.strip())
    body = [f'<svg x="{x:.3f}" y="{y:.3f}" width="{MARK_W:.3f}" height="{vh * k:.3f}" viewBox="{vb}">{inner}</svg>']
    size = TEXT_PT * PT
    last = BLEED + h - inset - DESC * size
    for i, line in enumerate(reversed(lines)):
        n = len(lines) - 1 - i
        weight, fill = (700, NAVY) if n == 0 else (400, GREY if n in muted else NAVY)
        body.append(f'<text x="{x:.3f}" y="{last - i * LINE * size:.3f}" font-family="{FAMILY}" '
                    f'font-size="{size:.3f}" font-weight="{weight}" fill="{fill}">{escape(line)}</text>')
    pw, ph = w + 2 * BLEED, h + 2 * BLEED
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{pw:g}mm" height="{ph:g}mm" viewBox="0 0 {pw:g} {ph:g}">'
            f'<rect width="{pw:g}" height="{ph:g}" fill="#FFFFFF"/>{"".join(body)}</svg>\n')


def pdf(svg: Path, dst: Path, env: dict) -> None:
    subprocess.run(["rsvg-convert", "-f", "pdf", str(svg), "-o", str(dst)], check=True, env=env)
    set_print_boxes(dst, BLEED)  # TrimBox = trim, BleedBox = trim + 3 mm


def main() -> int:
    if not (FONT_DIR / "AtkinsonHyperlegibleNext[wght].ttf").exists():
        raise SystemExit(f"font missing in {FONT_DIR}")
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        conf = Path(tmp) / "fonts.conf"
        conf.write_text('<?xml version="1.0"?><fontconfig><include ignore_missing="yes">/etc/fonts/fonts.conf</include>'
                        f'<dir>{FONT_DIR}</dir><cachedir>{tmp}/fc</cachedir></fontconfig>')
        env = {**os.environ, "FONTCONFIG_FILE": str(conf), "SOURCE_DATE_EPOCH": "1764979200"}  # repeatable PDFs
        for s in SIZES:
            name = f"front-{s[0]}x{s[1]}"
            (OUT / f"{name}.svg").write_text(front(s, PLACEHOLDER))
            pdf(OUT / f"{name}.svg", OUT / f"{name}.pdf", env)
        if PRIVATE.exists():
            data = json.loads(PRIVATE.read_text())
            lines, muted = data["lines"], data.get("muted", [1])
            EXPORT.mkdir(exist_ok=True)
            for s in SIZES:
                svg = Path(tmp) / "card.svg"
                svg.write_text(front(s, lines, muted))
                pdf(svg, EXPORT / f"card-front-{s[0]}x{s[1]}.pdf", env)
                subprocess.run(["rsvg-convert", "-w", "1200", str(svg), "-o", str(EXPORT / f"card-front-{s[0]}x{s[1]}.png")],
                               check=True, env=env)
            print(f"private print files in {EXPORT.relative_to(ROOT)}/")
    print("public card fronts in assets/cards/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
