#!/usr/bin/env python3
"""project_status.py - roll up budget, BOM weight, and doc counts into one summary."""
import csv, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

def rows(p):
    p = ROOT / p
    if not p.exists():
        return []
    with p.open() as f:
        return [r for r in csv.DictReader(f) if any(v.strip() for v in r.values() if v)]

def f(r, k):
    try:
        return float(r.get(k) or 0)
    except ValueError:
        return 0.0

bom = rows("05-parts/BOM.csv")
spent = sum(f(r, "cost_usd") * (f(r, "qty") or 1) for r in bom if r.get("status") in ("purchased", "installed"))
planned = sum(f(r, "cost_usd") * (f(r, "qty") or 1) for r in bom if r.get("status") not in ("purchased", "installed"))
added = sum(f(r, "weight_lb") * (f(r, "qty") or 1) for r in bom if r.get("status") == "installed")
removed = sum(f(r, "weight_removed_lb") * (f(r, "qty") or 1) for r in bom if r.get("status") == "installed")

print("=" * 52)
print("  PROJECT Z34 — STATUS")
print("=" * 52)
print(f"BOM lines           {len(bom)}")
print(f"Spent               ${spent:>12,.2f}")
print(f"Planned (not yet)   ${planned:>12,.2f}")
print(f"Committed total     ${spent+planned:>12,.2f}")
print(f"\nWeight added        {added:>8.1f} lb")
print(f"Weight removed      {removed:>8.1f} lb")
print(f"Net change          {added-removed:>+8.1f} lb")
for label, pat in (("EDRs", "00-project/decision-log.md"), ):
    p = ROOT / pat
    if p.exists():
        n = len(re.findall(r"^### EDR-[0-9]+", p.read_text(), re.M))
        print(f"\n{label:<20}{n}")
print(f"{'PDRs':<20}{len(list(ROOT.glob('0*/PDR-*.md')))}")
print(f"{'Research briefs':<20}{len(list((ROOT/'07-research').glob('RB-*.md')))}")
print(f"{'Test logs':<20}{len(list((ROOT/'01-vehicle/logs').glob('TL-*.md')))}")
print(f"{'Journal entries':<20}{len(list((ROOT/'00-project/journal').glob('20*.md')))}")
print(f"{'Media indexed':<20}{len(rows('08-media/manifest.csv'))}")
print("=" * 52)
