# Weight Budget

Target R-01: **3,000 lb** ready to run, no driver, half tank. Threshold 3,150 lb.
Starting point: roughly 3,300–3,400 lb depending on trim.

**Rules:**
1. Every BOM line carries `weight_lb` (added) and `weight_removed_lb` (deleted). No exceptions.
2. `python3 tools/project_status.py` reports the running total. If it's not in the BOM, it
   doesn't exist.
3. Weigh parts before installing. A kitchen scale and a luggage scale cover almost everything.
4. **Removing weight low and at the ends is worth more than removing it high and in the middle** —
   it lowers CG and reduces polar moment. A pound out of the rear bumper beam does more than a
   pound out of the seat.

## Candidate removals (street-legal-compatible)

| Item | Est. lb | Legal? | Comfort cost | Notes |
|---|---|---|---|---|
| Sound deadening (floor, tunnel, rear) | 30–50 | ✅ | **High** — this is where road noise comes from | The classic tradeoff. Do it incrementally and stop when it's annoying. |
| Spare tire, jack, tools | 30–40 | ✅ | Low | Carry a plug kit and inflator instead |
| Rear cargo/strut cover trim | 10–15 | ✅ | Low | |
| Factory audio, subwoofer, amp | 20–35 | ✅ | Medium | |
| Factory seats → fixed-back buckets | 25–45 | ✅ (DOT-compatible mounts) | Medium on long drives | Also a safety and driving-position upgrade |
| Lighter battery (LiFePO4) | 20–30 | ✅ | Low | Also relocatable — CG and distribution benefit |
| Lighter wheels | 15–25 (unsprung!) | ✅ | None | **Unsprung and rotating — worth ~2× its weight in effect** |
| Two-piece rotors | 8–15 (unsprung) | ✅ | None | |
| Lightweight exhaust | 15–25 | ✅ | None | Comes free with the valved exhaust project |
| Carbon/fiberglass hood | 15–25 | ✅ | None | Also enables venting; pins required |
| A/C system | 25–35 | ✅ | **Unacceptable** | ❌ Explicitly retained per requirements |
| Airbags, ABS, stability control | varies | ❌ | — | ❌ Not removed. Street car. |

**Realistic total: 150–250 lb removed**, landing at ~3,100–3,200 lb. Hitting the 3,000 lb target
while retaining AC, airbags, and full interior comfort is genuinely difficult — expect to land
between the target and the threshold, and be honest in the requirements review about which one
you actually achieved.

## Things that add weight

Track it honestly. A roll bar, a big brake kit, coolers, aero, and a wing all add. It's common to
add 100 lb of hardware while removing 200 lb of interior and end up disappointed at the scales.

## Weight distribution and CG

Corner-scale after every significant change (`09-data/scales/`, then
`python3 tools/make_charts.py scales` for the chart).

**Measure CG height in Phase 1.** Raise one axle a known amount, re-weigh, and solve. It takes an
afternoon and it's an input to *every* load transfer calculation in
`06-analysis/load-cases.md` — where it's currently a 🔴 estimate that all the structural numbers
depend on.
