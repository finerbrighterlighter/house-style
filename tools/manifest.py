#!/usr/bin/env python3
"""Write manifest.json and stamp.json: every guide page and asset file, with change hashes.

stamp.json is the stamp/1 change signal (tools/STAMP.md) for consumers such as duck_station.
manifest.json adds page titles and asset groups; its "kit" block stays for now.

A site (duck_station) keeps the "kit.hash" it last synced. A different value
means a page or file was added, removed or replaced. Compare the per-item
hashes to see which.

Hashed: guide pages (.md) and text assets (.svg, .json). Binary files (PNG,
PDF, ICO, DOCX, PPTX, ...) are listed without a hash: they follow from the SVG
or the source projects, and their bytes depend on tool versions.

    python3 tools/manifest.py           # write manifest.json
    python3 tools/manifest.py --check   # exit 1 if manifest.json is out of date
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

from stamp import item_hash, write_stamp  # tools/stamp.py, a copy of duck_screens/tools/stamp.py

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "manifest.json"
STAMP = ROOT / "stamp.json"  # stamp/1 (tools/STAMP.md): every guide page and asset file, by bytes
MASCOT = ROOT.parent / "duck_mascot/out"  # upstream of assets/mascot/
STAMP_ORIGIN = ROOT.parent / "duck_screens/tools"  # owner of stamp.py and STAMP.md; our copies must match
HASHED = {".md", ".svg", ".json"}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def build() -> dict:
    pages = {}
    for p in sorted((ROOT / "guide").glob("*.md")):
        title = next((ln[2:].strip() for ln in p.read_text().splitlines() if ln.startswith("# ")), p.stem)
        pages[p.stem] = {"title": title, "file": f"guide/{p.name}", "hash": digest(p)}
    groups: dict[str, dict] = {}
    for p in sorted((ROOT / "assets").rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(ROOT).as_posix()
        group = p.relative_to(ROOT / "assets").parts[0]
        entry = {"hash": digest(p)} if p.suffix in HASHED else {}
        groups.setdefault(group, {})[rel] = entry
    kit = hashlib.sha256()
    for name, e in pages.items():
        kit.update(f"page {name}:{e['hash']}\n".encode())
    for group, files in groups.items():
        for rel, e in files.items():
            kit.update(f"file {rel}:{e.get('hash', '-')}\n".encode())
    count = len(pages) + sum(len(f) for f in groups.values())
    return {"pages": pages, "assets": groups, "kit": {"count": count, "hash": kit.hexdigest()[:16]}}


def stamp_items() -> dict[str, str]:
    """Every file a site copies: README, guide pages, assets. Item hash = bytes (stamp/1)."""
    files = [ROOT / "README.md", *sorted((ROOT / "guide").glob("*.md")),
             *sorted(p for p in (ROOT / "assets").rglob("*") if p.is_file())]
    return {p.relative_to(ROOT).as_posix(): item_hash(p.read_bytes()) for p in files}


def stamp_inputs() -> dict[str, Path]:
    for name in ("stamp.json", "manifest.json"):  # manifest.json: transition, read as a stamp
        if (MASCOT / name).is_file():
            return {"duck-mascot": MASCOT / name}
    return {}


def main() -> int:
    text = json.dumps(build(), indent=1, ensure_ascii=False) + "\n"
    if "--check" in sys.argv:
        same = MANIFEST.exists() and MANIFEST.read_text() == text
        items = stamp_items()
        ok_stamp = STAMP.exists() and json.loads(STAMP.read_text()).get("items") == items
        print("manifest up to date" if same else "manifest out of date: run python3 tools/manifest.py")
        print("stamp up to date" if ok_stamp else "stamp out of date: run python3 tools/manifest.py")
        drift = [n for n in ("stamp.py", "STAMP.md")
                 if (STAMP_ORIGIN / n).is_file() and (STAMP_ORIGIN / n).read_bytes() != (ROOT / "tools" / n).read_bytes()]
        for n in drift:
            print(f"tools/{n} differs from {STAMP_ORIGIN / n}: copy it, then run python3 tools/manifest.py")
        return 0 if same and ok_stamp and not drift else 1
    MANIFEST.write_text(text)
    s = write_stamp(STAMP, "house-style", stamp_items(), stamp_inputs())
    print(f"manifest: kit {json.loads(text)['kit']}")
    print(f"stamp: {s['count']} items, hash {s['hash']}, inputs {list(s['inputs'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
