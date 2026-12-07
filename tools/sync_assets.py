#!/usr/bin/env python3
"""Copy the published mark files from the source projects into assets/.

The source projects build the marks. This repository only publishes a
selected set. Run with --check to list differences without copying.

Usage:
    python3 tools/sync_assets.py           # copy
    python3 tools/sync_assets.py --check   # exit 1 if assets/ is out of date
"""
from __future__ import annotations

import filecmp
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILT = [ROOT / "assets/lockup", ROOT / "assets/guide", ROOT / "assets/applications"]  # built here, not copied
SANDBOX = ROOT.parent

# (source folder, destination folder, glob patterns)
SOURCES = [
    ("wordmark/out/svg", "assets/wordmark/svg", ["*.svg"]),
    ("wordmark/out/pdf", "assets/wordmark/pdf", ["*.pdf"]),
    ("wordmark/out/favicon", "assets/wordmark/favicon", ["*"]),
    ("wordmark/out/guide", "assets/wordmark/guide", ["*.svg"]),
    ("wordmark/out/palette", "assets/palette", ["*.json", "*.mplstyle", "*.R", "*.png"]),
    ("wordmark/out/templates", "assets/templates", ["*.docx", "*.pptx", "*.pdf", "*.svg"]),
    ("wordmark/out/cards", "assets/cards", ["back-navy-*.svg", "back-navy-*.pdf"]),
    ("duck_logo/out/svg", "assets/logo/svg", ["*.svg"]),
    ("duck_logo/out/pdf", "assets/logo/pdf", ["*.pdf"]),
    ("duck_logo/out/favicon", "assets/logo/favicon", ["*"]),
    ("duck_logo/out/guide", "assets/logo/guide", ["*.svg"]),
    ("duck_logo/out/hex", "assets/logo/hex", ["*"]),
    ("duck_mascot/out/svg", "assets/mascot/svg",
     ["duck.svg", "coffee.svg", "book.svg", "conference.svg", "data-engineer.svg"]),
    ("duck_mascot/out/favicon", "assets/mascot/favicon", ["*"]),  # the personal favicon
]


def plan() -> list[tuple[Path, Path]]:
    pairs = []
    for src, dst, patterns in SOURCES:
        src_dir = SANDBOX / src
        if not src_dir.is_dir():
            sys.exit(f"missing source folder: {src_dir}")
        for pattern in patterns:
            for f in sorted(src_dir.glob(pattern)):
                if f.is_file():
                    pairs.append((f, ROOT / dst / f.name))
    return pairs


def main() -> int:
    check = "--check" in sys.argv
    pairs = plan()
    wanted = {d for _, d in pairs}
    stale = [d for d in (ROOT / "assets").rglob("*")
             if d.is_file() and d not in wanted and not any(b in d.parents for b in BUILT)
             and not d.match("assets/cards/front-*")]  # fronts are built by tools/cards.py
    changed = [(s, d) for s, d in pairs if not d.exists() or not filecmp.cmp(s, d, shallow=False)]

    if check:
        for _, d in changed:
            print(f"out of date: {d.relative_to(ROOT)}")
        for d in stale:
            print(f"not in source list: {d.relative_to(ROOT)}")
        return 1 if changed or stale else 0

    for s, d in changed:
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(s, d)
    for d in stale:
        d.unlink()
    print(f"copied {len(changed)}, removed {len(stale)}, total {len(pairs)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
