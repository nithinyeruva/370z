#!/usr/bin/env python3
"""
make_charts.py - regenerate performance charts from 09-data into 08-media/charts

Charts are BUILD ARTIFACTS. Never hand-edit the output; fix the data or this script.

Usage:
    python3 tools/make_charts.py            # build every chart it has data for
    python3 tools/make_charts.py thermal    # just one family

Expected input formats (CSV with headers):
  09-data/thermal/*.csv       time_s, oil_f, coolant_f, diff_f, [ambient_f]
  09-data/dyno/*.csv          rpm, whp, wtq, [config]
  09-data/track-sessions/*.csv lap, time_s, [config]
  09-data/scales/*.csv        corner, weight_lb, config      (corner: LF,RF,LR,RR)
"""
import sys, csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, OUT = ROOT / "09-data", ROOT / "08-media" / "charts"

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ImportError:
    sys.exit("matplotlib required:  pip install matplotlib --break-system-packages")

OUT.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({"figure.figsize": (10, 5.5), "figure.dpi": 140,
                     "axes.grid": True, "grid.alpha": 0.3, "font.size": 10})


def read(p):
    with p.open() as f:
        return list(csv.DictReader(f))


def fnum(r, k):
    try:
        return float(r[k])
    except (KeyError, TypeError, ValueError):
        return None


def thermal():
    files = sorted((DATA / "thermal").glob("*.csv"))
    for p in files:
        rows = read(p)
        if not rows:
            continue
        t = [fnum(r, "time_s") for r in rows]
        fig, ax = plt.subplots()
        for ch, lbl, limit in (("oil_f", "Engine oil", 250),
                               ("coolant_f", "Coolant", 215),
                               ("diff_f", "Differential", 250),
                               ("ambient_f", "Ambient", None)):
            if ch in rows[0]:
                ax.plot(t, [fnum(r, ch) for r in rows], label=lbl, lw=1.6)
                if limit:
                    ax.axhline(limit, ls="--", lw=0.9, alpha=0.5)
        ax.set_xlabel("Time (s)"); ax.set_ylabel("Temperature (°F)")
        ax.set_title(f"Thermal — {p.stem}\ndashed lines = requirement targets R-06/07/08")
        ax.legend(); fig.tight_layout()
        fig.savefig(OUT / f"{p.stem}-thermal.png"); plt.close(fig)
        print("wrote", f"{p.stem}-thermal.png")


def dyno():
    files = sorted((DATA / "dyno").glob("*.csv"))
    if not files:
        return
    fig, ax = plt.subplots()
    ax2 = ax.twinx(); ax2.grid(False)
    for p in files:
        rows = read(p)
        if not rows:
            continue
        rpm = [fnum(r, "rpm") for r in rows]
        ax.plot(rpm, [fnum(r, "whp") for r in rows], lw=1.8, label=f"{p.stem} whp")
        if "wtq" in rows[0]:
            ax2.plot(rpm, [fnum(r, "wtq") for r in rows], lw=1.2, ls="--", alpha=0.7)
    ax.set_xlabel("Engine speed (rpm)"); ax.set_ylabel("Wheel horsepower")
    ax2.set_ylabel("Wheel torque (lb-ft)   — dashed")
    ax.set_title("Dyno comparison"); ax.legend(loc="upper left"); fig.tight_layout()
    fig.savefig(OUT / "dyno-comparison.png"); plt.close(fig)
    print("wrote dyno-comparison.png")


def laps():
    for p in sorted((DATA / "track-sessions").glob("*.csv")):
        rows = read(p)
        times = [fnum(r, "time_s") for r in rows if fnum(r, "time_s")]
        if not times:
            continue
        fig, ax = plt.subplots()
        ax.plot(range(1, len(times) + 1), times, marker="o", lw=1.4)
        best = min(times)
        ax.axhline(best, ls="--", lw=1, alpha=0.6)
        ax.annotate(f"best {best:.2f}s", (1, best), textcoords="offset points",
                    xytext=(4, 6), fontsize=9)
        ax.set_xlabel("Lap"); ax.set_ylabel("Lap time (s)")
        ax.set_title(f"Lap times — {p.stem}"); fig.tight_layout()
        fig.savefig(OUT / f"{p.stem}-laps.png"); plt.close(fig)
        print("wrote", f"{p.stem}-laps.png")


def scales():
    for p in sorted((DATA / "scales").glob("*.csv")):
        rows = read(p)
        if not rows:
            continue
        order = ["LF", "RF", "LR", "RR"]
        w = {r["corner"]: fnum(r, "weight_lb") for r in rows}
        vals = [w.get(c, 0) for c in order]
        total = sum(vals)
        fig, ax = plt.subplots(figsize=(7, 5))
        ax.bar(order, vals)
        for i, v in enumerate(vals):
            ax.text(i, v, f"{v:.0f}", ha="center", va="bottom")
        cross = (w.get("LF", 0) + w.get("RR", 0)) / total * 100 if total else 0
        frontpct = (w.get("LF", 0) + w.get("RF", 0)) / total * 100 if total else 0
        ax.set_ylabel("Corner weight (lb)")
        ax.set_title(f"Corner weights — {p.stem}\n"
                     f"total {total:.0f} lb · front {frontpct:.1f}% · cross {cross:.1f}%")
        fig.tight_layout(); fig.savefig(OUT / f"{p.stem}-scales.png"); plt.close(fig)
        print("wrote", f"{p.stem}-scales.png")


ALL = {"thermal": thermal, "dyno": dyno, "laps": laps, "scales": scales}
if __name__ == "__main__":
    which = sys.argv[1:] or list(ALL)
    for k in which:
        if k in ALL:
            try:
                ALL[k]()
            except Exception as e:
                print(f"[{k}] skipped: {e}")
    print("\nCharts →", OUT)
