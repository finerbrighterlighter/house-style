#!/usr/bin/env python3
"""Build the application mockups into assets/applications/.

Each mockup puts the real mark files on a typical surface. Standard library only.
    python3 tools/mockups.py
"""
from __future__ import annotations

import re

from figures import A, BLACK, FONT, NAVY, WHITE, YELLOW, mark, size, text

OUT = A / "applications"
GREY, LINE, BG = "#4A5568", "#D5D9DF", "#EEF0F3"
CHART = ["#1D4DA3", "#BC5B02", "#8E2B6B"]

LK = A / "lockup/svg/lockup-single-navy.svg"
LK_STACK = A / "lockup/svg/lockup-stacked-navy.svg"
TILE = A / "wordmark/svg/tile-crop-navy.svg"
DUCK_W = A / "logo/svg/duck-white.svg"
CARD_BACK = A / "cards/back-navy-85x55.svg"  # 91 x 61 mm with 3 mm bleed
HEX = A / "logo/hex/hex-sticker.svg"
MASCOT = A / "mascot/svg/duck.svg"


def doc(w: int, h: int, body: str, bg: str = BG) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">'
            '<defs><filter id="s" x="-10%" y="-10%" width="120%" height="130%">'
            '<feDropShadow dx="0" dy="4" stdDeviation="6" flood-opacity="0.18"/></filter></defs>'
            f'<rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>\n')


def sheet(x, y, w, h, fill=WHITE) -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" filter="url(#s)"/>'


def bars(x, y, n, w, gap=13, h=5) -> str:
    return "".join(f'<rect x="{x}" y="{y + i * gap}" width="{w * (0.55 if i % 3 == 2 else 1):g}" height="{h}" rx="2" fill="{LINE}"/>'
                   for i in range(n))


def cv() -> str:
    px, py, pw, ph = 80, 40, 595, 842
    b = [sheet(px, py, pw, ph)]
    m = 50
    b.append(mark(LK, px + m, py + m, w=50 * pw / 210))  # 50 mm on A4 (chapters 6 and 11)
    b.append(text(px + pw - m, py + m + 12, "htunteza.com", 11, NAVY, anchor="end"))
    b.append(text(px + pw - m, py + m + 28, "ORCID 0000-0002-1076-9513", 11, GREY, anchor="end"))
    b.append(f'<rect x="{px + m}" y="{py + 110}" width="{pw - 2 * m}" height="2" fill="{NAVY}"/>')
    col = px + m + (pw - 2 * m) / 3
    y = py + 145
    for head, n in [("Research interests", 3), ("Education", 6), ("Experience", 8), ("Publications", 12), ("Conferences", 6)]:
        b.append(text(px + m, y + 8, head, 13, NAVY, "bold"))
        b.append(bars(col, y, n, pw - m - (col - px)))
        y += n * 13 + 30
    return doc(755, 922, "".join(b))


def cards() -> str:
    k = 4  # px per mm
    cw, ch = 85 * k, 55 * k
    b = []
    fx, fy = 40, 50
    b.append(sheet(fx, fy, cw, ch))
    b.append(mark(LK, fx + 4 * k, fy + 4 * k, w=45 * k))
    ty = fy + ch - 4 * k - 46
    b.append(text(fx + 4 * k, ty, "PhD Research Fellow", 14, NAVY, "bold"))
    b.append(text(fx + 4 * k, ty + 18, "Clinical epidemiology · Health data science", 11, GREY))
    b.append(text(fx + 4 * k, ty + 36, "htunteza.com · ORCID 0000-0002-1076-9513", 11, NAVY))
    bx = fx + cw + 40
    b.append(sheet(bx, fy, cw, ch, NAVY))
    inner = re.sub(r"^\s*<svg[^>]*>|</svg>\s*$", "", CARD_BACK.read_text().strip())
    b.append(f'<svg x="{bx}" y="{fy}" width="{cw}" height="{ch}" viewBox="3 3 85 55">{inner}</svg>')
    b.append(text(fx + cw / 2, fy + ch + 34, "Front", 14, GREY, anchor="middle"))
    b.append(text(bx + cw / 2, fy + ch + 34, "Back", 14, GREY, anchor="middle"))
    return doc(bx + cw + 40, fy + ch + 60, "".join(b))


def slides() -> str:
    sw, sh = 640, 360
    b = []
    x1, y1 = 40, 40
    b.append(sheet(x1, y1, sw, sh))
    g = 640 / 1920
    b.append(mark(LK_STACK, x1 + 87 * g, y1 + 87 * g, w=320 * g))
    b.append(text(x1 + 29, y1 + 210, "Causal machine learning for", 30, NAVY, "bold"))
    b.append(text(x1 + 29, y1 + 248, "migraine treatment effects", 30, NAVY, "bold"))
    b.append(f'<rect x="{x1 + 29}" y="{y1 + 266}" width="80" height="5" fill="{YELLOW}"/>')
    b.append(text(x1 + 29, y1 + 300, "Htun Teza · Event name · 2027", 16, GREY))
    x2 = x1 + sw + 40
    b.append(sheet(x2, y1, sw, sh))
    b.append(mark(TILE, x2, y1, w=96 * g))
    b.append(text(x2 + 29, y1 + 80, "Effect on", 24, NAVY, "bold"))
    b.append(text(x2 + 29, y1 + 108, "sick leave", 24, NAVY, "bold"))
    b.append(bars(x2 + 29, y1 + 135, 5, sw / 3 - 50, gap=14))
    cx, cy, cwid, chh = x2 + sw / 3, y1 + 60, sw * 2 / 3 - 40, 250
    b.append(f'<line x1="{cx}" y1="{cy + chh}" x2="{cx + cwid}" y2="{cy + chh}" stroke="{GREY}" stroke-width="1.5"/>')
    vals = [[0.55, 0.8, 0.4], [0.7, 0.5, 0.35], [0.9, 0.6, 0.5], [0.45, 0.75, 0.3]]
    gw = cwid / len(vals)
    for i, grp in enumerate(vals):
        for j, v in enumerate(grp):
            bw = gw / 5
            b.append(f'<rect x="{cx + i * gw + gw / 8 + j * (bw + 4):g}" y="{cy + chh - v * (chh - 20):g}" '
                     f'width="{bw:g}" height="{v * (chh - 20):g}" fill="{CHART[j]}"/>')
    b.append(text(x1 + sw / 2, y1 + sh + 30, "Title slide", 14, GREY, anchor="middle"))
    b.append(text(x2 + sw / 2, y1 + sh + 30, "Content slide", 14, GREY, anchor="middle"))
    return doc(x2 + sw + 40, y1 + sh + 56, "".join(b))


def badge(x, y, label, msg, colour, label_colour="#555555") -> tuple[str, float]:
    lw, mw = 7 * len(label) + 12, 7 * len(msg) + 12
    msg_fill = NAVY if colour == YELLOW else WHITE
    s = (f'<rect x="{x}" y="{y}" width="{lw}" height="20" rx="3" fill="{label_colour}"/>'
         f'<rect x="{x + lw}" y="{y}" width="{mw}" height="20" fill="{colour}"/>'
         f'<rect x="{x + lw + mw - 3}" y="{y}" width="3" height="20" rx="0" fill="{colour}"/>'
         + text(x + lw / 2, y + 14, label, 11, WHITE, anchor="middle", family="Verdana, sans-serif")
         + text(x + lw + mw / 2, y + 14, msg, 11, msg_fill, anchor="middle", family="Verdana, sans-serif"))
    return s, lw + mw


def readme(x, y, w, h, art, art_w, name, tagline, badges) -> str:
    b = [sheet(x, y, w, h), f'<rect x="{x}" y="{y}" width="{w}" height="40" fill="#F6F8FA"/>',
         f'<line x1="{x}" y1="{y + 40}" x2="{x + w}" y2="{y + 40}" stroke="{LINE}"/>',
         text(x + 16, y + 26, "README.md", 14, "#24292F", "bold", family="Verdana, sans-serif")]
    b.append(mark(art, x + (w - art_w) / 2, y + 62, w=art_w))
    ty = y + 62 + size(art, art_w) + 44
    b.append(text(x + w / 2, ty, name, 28, "#24292F", "bold", "middle", family="Verdana, sans-serif"))
    b.append(f'<line x1="{x + 30}" y1="{ty + 12}" x2="{x + w - 30}" y2="{ty + 12}" stroke="{LINE}"/>')
    b.append(text(x + w / 2, ty + 40, tagline, 14, "#24292F", anchor="middle", family="Verdana, sans-serif"))
    parts, widths = [], []
    for args in badges:
        s, bw = badge(0, 0, *args)
        parts.append(s)
        widths.append(bw)
    total = sum(widths) + 6 * (len(widths) - 1)
    bx = x + (w - total) / 2
    for s, bw in zip(parts, widths):
        b.append(f'<g transform="translate({bx:g} {ty + 60:g})">{s}</g>')
        bx += bw + 6
    return "".join(b)


def github() -> str:
    w, h = 560, 430
    b = readme(40, 40, w, h, MASCOT, 130, "duck-screens", "Wallpapers and a screensaver from the duck kit.",
               [("code", "MIT", NAVY), ("art", "CC BY 4.0", NAVY), ("live", "htunteza.com", YELLOW)])
    b += readme(40 + w + 40, 40, w, h, HEX, 110, "cohort-tools", "Build research cohorts from hospital records.",
                [("python", "3.12", NAVY), ("licence", "MIT", NAVY), ("docs", "htunteza.com", YELLOW)])
    b += text(40 + w / 2, 40 + h + 32, "Side project: mascot", 14, GREY, anchor="middle")
    b += text(80 + w * 1.5, 40 + h + 32, "Research software: hex sticker (example name)", 14, GREY, anchor="middle")
    return doc(2 * w + 120, h + 96, b)


def email() -> str:
    w, h = 640, 400
    x, y = 40, 40
    b = [sheet(x, y, w, h), f'<rect x="{x}" y="{y}" width="{w}" height="44" fill="#F6F8FA"/>',
         text(x + 20, y + 28, "Re: Data request for the cohort study", 15, "#24292F", "bold")]
    b.append(text(x + 20, y + 80, "Dear colleague,", 14, "#24292F"))
    b.append(bars(x + 20, y + 98, 5, w - 60, gap=15))
    b.append(text(x + 20, y + 190, "Best regards,", 14, "#24292F"))
    sy = y + 220
    b.append(f'<rect x="{x + 20}" y="{sy}" width="3" height="128" fill="{NAVY}"/>')
    b.append(text(x + 36, sy + 18, "Htun Teza", 15, NAVY, "bold"))
    b.append(text(x + 36, sy + 38, "PhD Research Fellow · NTNU", 13, GREY))
    b.append(text(x + 36, sy + 58, "htunteza.com · ORCID 0000-0002-1076-9513", 13, NAVY))
    b.append(mark(LK, x + 36, sy + 78, w=150))
    return doc(w + 80, h + 80, "".join(b))


MOCKUPS = {"cv": cv, "cards": cards, "slides": slides, "github": github, "email": email}


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob("*.svg"):
        f.unlink()
    for name, fn in MOCKUPS.items():
        (OUT / f"{name}.svg").write_text(fn())
    print(f"mockups {len(MOCKUPS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
