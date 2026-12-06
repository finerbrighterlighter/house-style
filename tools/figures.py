#!/usr/bin/env python3
"""Build the house-style guide figures into assets/guide/.

The figures use the real mark files from assets/. Standard library only.
    python3 tools/figures.py
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "assets"
OUT = A / "guide"

NAVY, RED, YELLOW, DARK, WHITE, BLACK = "#00205B", "#BA0C2F", "#FFDC00", "#0B0E14", "#FFFFFF", "#000000"
FONT = "'Atkinson Hyperlegible Next', Verdana, sans-serif"
W, H = 600, 260  # misuse panel, same as the wordmark and duck guides

COLOURS = [
    # name, hex, rgb, cmyk, pantone, role, primary
    ("Navy", NAVY, "0, 32, 91", "100, 81, 0, 51", "281 C", "Mark colour", True),
    ("Red", RED, "186, 12, 47", "0, 100, 73, 22", "200 C", "Ground only", False),
    ("Yellow", YELLOW, "255, 220, 0", "3, 9, 93, 2", "none", "Ground, beak", False),
    ("Dark", DARK, "11, 14, 20", "screen only", "none", "Screen ground", False),
    ("White", WHITE, "255, 255, 255", "0, 0, 0, 0", "none", "Mark on dark", False),
    ("Black", BLACK, "0, 0, 0", "0, 0, 0, 100", "none", "One-colour print", False),
]


def mark(path: Path, x: float, y: float, w: float | None = None, h: float | None = None,
         ink: str | None = None) -> str:
    """Embed an SVG file as a nested <svg>, scaled to width w or height h."""
    text = path.read_text()
    vb = re.search(r'viewBox="([^"]+)"', text).group(1)
    vw, vh = (float(v) for v in vb.split()[2:])
    if w is None:
        w = h * vw / vh
    h = w * vh / vw
    inner = re.sub(r"^\s*<svg[^>]*>|</svg>\s*$", "", text.strip())
    if ink:
        inner = re.sub(re.escape(NAVY), ink, inner, flags=re.IGNORECASE)
    return f'<svg x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" viewBox="{vb}">{inner}</svg>'


def size(path: Path, w: float) -> float:
    vw, vh = (float(v) for v in re.search(r'viewBox="([^"]+)"', path.read_text()).group(1).split()[2:])
    return w * vh / vw


def text(x, y, s, size=18, fill=NAVY, weight="normal", anchor="start", family=FONT, extra=""):
    return (f'<text x="{x:g}" y="{y:g}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>')


def cross() -> str:
    return ('<g id="not-allowed"><circle cx="566" cy="34" r="24" fill="#BA0C2F" stroke="#FFFFFF" stroke-width="3"/>'
            '<path d="M555.2 23.2L576.8 44.8M576.8 23.2L555.2 44.8" stroke="#FFFFFF" '
            'stroke-width="5.28" stroke-linecap="round"/></g>')


def panel(body: str, ground: str = WHITE) -> str:
    edge = '<rect x="1" y="1" width="598" height="258" fill="none" stroke="#C9CDD3" stroke-width="2"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">'
            f'<rect width="{W}" height="{H}" fill="{ground}"/>{body}{edge if ground == WHITE else ""}{cross()}</svg>\n')


def centred(path: Path, w: float, ink: str | None = None) -> str:
    return mark(path, (W - w) / 2, (H - size(path, w)) / 2, w=w, ink=ink)


WM = A / "wordmark/svg/single-navy.svg"
LK = A / "lockup/svg/lockup-single-navy.svg"
DUCK = A / "logo/svg/duck-navy.svg"
MONO = A / "wordmark/svg/monogram-navy.svg"
MASCOT = A / "mascot/svg/duck.svg"


def colour_cards() -> str:
    cw, ch, gap = 280, 300, 20
    out = []
    for i, (name, hx, rgb, cmyk, pms, role, primary) in enumerate(COLOURS):
        x, y = gap + (i % 3) * (cw + gap), gap + (i // 3) * (ch + gap)
        out.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="6" fill="#FFFFFF" stroke="#C9CDD3" stroke-width="2"/>')
        out.append(f'<rect x="{x + 1}" y="{y + 1}" width="{cw - 2}" height="140" rx="5" fill="{hx}"/>')
        if hx == WHITE:
            out.append(f'<line x1="{x}" y1="{y + 141}" x2="{x + cw}" y2="{y + 141}" stroke="#C9CDD3" stroke-width="2"/>')
        if primary:
            out.append(f'<rect x="{x + 16}" y="{y + 16}" width="92" height="28" rx="14" fill="{YELLOW}"/>')
            out.append(text(x + 62, y + 36, "PRIMARY", 14, NAVY, "bold", "middle"))
        ty = y + 176
        out.append(text(x + 16, ty, name, 24, NAVY, "bold"))
        out.append(text(x + cw - 16, ty, role, 14, "#4A5568", anchor="end"))
        for j, (k, v) in enumerate([("HEX", hx), ("RGB", rgb), ("CMYK", cmyk), ("PMS", pms)]):
            out.append(text(x + 16, ty + 30 + j * 24, k, 14, "#4A5568", "bold"))
            out.append(text(x + 80, ty + 30 + j * 24, v, 15, NAVY))
    tw, th = gap + 3 * (cw + gap), gap + 2 * (ch + gap)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {tw} {th}">'
            f'<rect width="{tw}" height="{th}" fill="#F4F5F7"/>{"".join(out)}</svg>\n')


def page_lines(x, y, n, w, gap=16):
    return "".join(f'<rect x="{x}" y="{y + i * gap}" width="{w * (0.6 if i % 4 == 3 else 1):g}" height="6" rx="3" fill="#D5D9DF"/>'
                   for i in range(n))


FIGURES = {
    # colour
    "misuse-colour-navy-on-red": lambda: panel(centred(WM, 420), RED),
    "misuse-colour-navy-on-dark": lambda: panel(centred(WM, 420), DARK),
    "misuse-colour-white-on-yellow": lambda: panel(centred(WM, 420, ink=WHITE), YELLOW),
    "misuse-colour-red-ink": lambda: panel(centred(WM, 420, ink=RED)),
    "misuse-colour-yellow-text": lambda: panel(
        text(60, 110, "Results", 40, YELLOW, "bold") + text(60, 150, "Yellow text on a light ground cannot be read.", 20, YELLOW)),
    # type
    "misuse-type-caps": lambda: panel(
        text(60, 100, "RISK PREDICTION FOR SEVERE", 24, NAVY) + text(60, 132, "PERIODONTITIS IN A THAI", 24, NAVY)
        + text(60, 164, "POPULATION: METHODS AND DATA", 24, NAVY)),
    "misuse-type-serif": lambda: panel(
        text(60, 110, "Risk prediction models", 32, NAVY, "bold", family="Georgia, 'Times New Roman', serif")
        + text(60, 150, "Body text set in another typeface.", 20, NAVY, family="Georgia, 'Times New Roman', serif")),
    "misuse-type-grey": lambda: panel(
        text(60, 110, "Risk prediction models", 32, "#C9CDD3", "bold") + text(60, 150, "Light grey text on white is too faint.", 20, "#C9CDD3")),
    "misuse-type-tight": lambda: panel(
        "".join(text(60, 96 + i * 17, s, 20, NAVY) for i, s in enumerate(
            ["Lines that sit too close together", "make a block that is hard to read,", "because the eye loses its place", "between one line and the next."]))),
    # lockup
    "misuse-lockup-monogram": lambda: panel(
        mark(MONO, 70, 0, h=86) .replace('y="0"', f'y="{(H - 86) / 2 - 3:g}"') + mark(WM, 70 + 86 * 1.6 + 26, (H - size(WM, 300)) / 2, w=300)),
    "misuse-lockup-order": lambda: panel(
        mark(WM, 70, (H - size(WM, 330)) / 2, w=330) + mark(DUCK, 70 + 330 + 24, (H - size(WM, 330)) / 2 + size(WM, 330) - size(DUCK, 80), w=80)),
    "misuse-lockup-size": lambda: panel(
        mark(DUCK, 60, 50, w=180) + mark(WM, 260, (H - size(WM, 280)) / 2, w=280)),
    "misuse-lockup-colour": lambda: panel(
        mark(DUCK, 80, (H - size(DUCK, 100)) / 2 + 12, w=100) + mark(WM, 200, (H - size(WM, 320)) / 2, w=320, ink=BLACK)),
    "misuse-lockup-mascot": lambda: panel(
        mark(MASCOT, 70, (H - size(MASCOT, 130)) / 2, w=130) + mark(WM, 220, (H - size(WM, 320)) / 2, w=320)),
    # mascot
    "misuse-mascot-cv": lambda: panel(
        '<rect x="200" y="14" width="200" height="232" fill="#FFFFFF" stroke="#C9CDD3" stroke-width="2"/>'
        + mark(LK, 216, 30, w=110) + page_lines(216, 66, 9, 168) + mark(MASCOT, 330, 182, w=56), "#EEF0F3"),
    "misuse-mascot-beside": lambda: panel(
        mark(LK, 60, (H - size(LK, 340)) / 2, w=340) + mark(MASCOT, 430, (H - size(MASCOT, 110)) / 2, w=110)),
    "misuse-mascot-institution": lambda: panel(
        '<rect x="60" y="90" width="200" height="80" fill="#FFFFFF" stroke="#4A5568" stroke-width="2" stroke-dasharray="8 6"/>'
        + text(160, 137, "Institution logo", 18, "#4A5568", anchor="middle")
        + mark(MASCOT, 320, (H - size(MASCOT, 120)) / 2, w=120)),
}


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob("*.svg"):
        f.unlink()
    (OUT / "colour-cards.svg").write_text(colour_cards())
    for name, fn in FIGURES.items():
        (OUT / f"{name}.svg").write_text(fn())
    print(f"figures {len(FIGURES) + 1}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
