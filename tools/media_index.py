#!/usr/bin/env python3
"""
media_index.py - audit and maintain 08-media/manifest.csv

Usage:
    python3 tools/media_index.py audit     # report unindexed / orphaned / misnamed files
    python3 tools/media_index.py scaffold  # append rows for unindexed files (caption left blank)
    python3 tools/media_index.py stats     # counts by subsystem, phase, portfolio flag
"""
import csv, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MEDIA = ROOT / "08-media"
MANIFEST = MEDIA / "manifest.csv"
EXTS = {".jpg", ".jpeg", ".png", ".heic", ".mp4", ".mov", ".svg", ".pdf", ".tif"}
NAME_RE = re.compile(r"^(\d{8})-([A-Z]{3})-(.+?)-(\d{2})-([a-z0-9-]+)$")
COLS = ["id", "path", "date", "type", "subsys", "part_no", "phase",
        "caption", "tags", "portfolio", "related_doc"]
TYPE_BY_DIR = {"photos": "photo", "video": "video", "renders": "render",
               "charts": "chart", "diagrams": "diagram", "scans": "scan",
               "cad-screens": "cad-screen"}


def walk():
    for p in MEDIA.rglob("*"):
        if p.is_file() and p.suffix.lower() in EXTS:
            yield p


def load():
    if not MANIFEST.exists():
        return []
    with MANIFEST.open() as f:
        return list(csv.DictReader(f))


def audit():
    rows = load()
    indexed = {r["id"] for r in rows}
    on_disk, bad_names, unindexed = set(), [], []
    for p in walk():
        stem = p.stem
        on_disk.add(stem)
        if "inbox" in p.parts:
            continue
        if not NAME_RE.match(stem):
            bad_names.append(str(p.relative_to(ROOT)))
        if stem not in indexed:
            unindexed.append(str(p.relative_to(ROOT)))
    orphans = [r["id"] for r in rows if r["id"] not in on_disk]
    inbox = [str(p.relative_to(ROOT)) for p in walk() if "inbox" in p.parts]
    nocap = [r["id"] for r in rows if not r.get("caption", "").strip()]

    def show(title, items, note=""):
        print(f"\n{title}: {len(items)}" + (f"  ({note})" if note else ""))
        for i in items[:25]:
            print("   ", i)
        if len(items) > 25:
            print(f"    ... and {len(items)-25} more")

    print(f"Assets on disk: {len(on_disk)}   Manifest rows: {len(rows)}")
    show("MISNAMED", bad_names, "does not match YYYYMMDD-SUBSYS-topic-NN-slug")
    show("UNINDEXED", unindexed, "on disk, missing from manifest")
    show("ORPHANED", orphans, "in manifest, missing on disk - moved or deleted?")
    show("IN INBOX", inbox, "rename and file these")
    show("NO CAPTION", nocap, "caption them while you still remember")
    ok = not (bad_names or unindexed or orphans or inbox)
    print("\nCLEAN" if ok else "\nAction needed.")
    return 0 if ok else 1


def scaffold():
    rows = load()
    indexed = {r["id"] for r in rows}
    added = 0
    with MANIFEST.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        for p in sorted(walk()):
            stem = p.stem
            if stem in indexed or "inbox" in p.parts:
                continue
            m = NAME_RE.match(stem)
            date = f"{m.group(1)[:4]}-{m.group(1)[4:6]}-{m.group(1)[6:]}" if m else ""
            subsys = m.group(2) if m else ""
            top = p.relative_to(MEDIA).parts[0]
            w.writerow({"id": stem, "path": str(p.relative_to(ROOT)), "date": date,
                        "type": TYPE_BY_DIR.get(top, ""), "subsys": subsys,
                        "part_no": "", "phase": "", "caption": "", "tags": "",
                        "portfolio": "N", "related_doc": ""})
            added += 1
    print(f"Added {added} row(s). Now fill in caption/phase/tags - blank captions are useless later.")


def stats():
    rows = load()
    if not rows:
        print("Manifest empty.")
        return
    def tally(k):
        d = {}
        for r in rows:
            d[r.get(k) or "(blank)"] = d.get(r.get(k) or "(blank)", 0) + 1
        return dict(sorted(d.items(), key=lambda x: -x[1]))
    print(f"Total assets indexed: {len(rows)}")
    for k in ("type", "subsys", "phase"):
        print(f"\nBy {k}:")
        for a, b in tally(k).items():
            print(f"  {a:<16} {b}")
    pf = sum(1 for r in rows if r.get("portfolio", "").upper() == "Y")
    print(f"\nPortfolio-flagged: {pf} ({pf/len(rows)*100:.0f}%)")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "audit"
    sys.exit({"audit": audit, "scaffold": scaffold, "stats": stats}.get(cmd, audit)() or 0)
