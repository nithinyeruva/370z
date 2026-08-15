# Powertrain Strategy — Options, Tradeoffs, Recommendation

Status: analysis · Decision: **deferred to Phase 5** (EDR-003)
Gated by: **Q-01, state emissions/inspection regime.** Read that first — it may eliminate half
of this document.

---

## 1. What you're starting with

The VQ37VHR is a 3.7 L 60° V6, aluminium block and heads, DOHC, with Nissan's **VVEL**
(Variable Valve Event and Lift) system on the intake side — a mechanical continuously-variable
lift mechanism, not just cam phasing. Factory output is ~332 hp / 270 lb-ft in most Z34s and
350 hp / 276 lb-ft in the Nismo (different exhaust manifolds and ECU calibration).

**What's good about it:** it revs to 7,500, makes power high, sounds decent, and it's already
in the car. Aftermarket support is broad and mature. Realistically ~280–300 whp stock.

**What's bad about it, specifically on track:**

1. **It is a heat problem, not a power problem.** Oil temperatures of 270 °F+ are routinely
   reported on track, with more extreme cases near 290 °F. Nissan themselves added a factory oil
   cooler from 2012 onward, which is a tacit admission. The VVEL system is hydraulically
   sensitive and has high lubrication demand, so hot thin oil isn't a minor issue — it's
   an operating-mechanism issue.
2. **The differential runs hot too.** The Z34 carries the same short-nose R200 in the same
   airflow-starved position as the 350Z. Sustained sessions beyond ~20–30 minutes are commonly
   reported to require monitoring diff temps, and the diff is a known limiter on long sessions.
3. **The block is not a boost monster.** Community consensus lands around 400–500 hp as a
   conservative stock-internals ceiling with the rods generally called out as the weak link;
   people quote 550 hp / 400 lb-ft as an aggressive upper bound before forged rods become
   sensible. Treat any single forum number with suspicion, but the *shape* of the consensus is
   consistent.
4. **Oil consumption** is a known VQ family trait; budget for it and monitor it.

**The strategic read:** ~$2,000 of cooling work makes the stock engine survive a track weekend.
That is a far better first move than any power adder, and it's required regardless of which
branch you eventually take — so it's never wasted money.

---

## 2. The option tree

### Branch A — Keep it N/A, fix the heat (the recommended Phase 1–4 path)

| Item | Est. cost | Gain |
|---|---|---|
| Upgraded radiator (e.g. triple-pass) | $600–900 | 20–30 °F coolant |
| Oil cooler + thermostatic sandwich plate | $500–800 | 30–50 °F oil |
| Differential cooler + pump, or at minimum a diff cover with fins & ducting | $400–900 | Session length |
| Baffled oil pan / Accusump | $500–1,200 | Prevents the failure that ends the engine |
| Long-tube headers + high-flow cats + tune | $1,800–3,000 | ~+25–40 whp, mostly midrange |
| Intake + tune only | $600–1,000 | ~+10–15 whp |

**Realistic result:** ~310–330 whp, and — much more importantly — a car that can run a full
20-minute session in summer without the oil temp gauge dictating your driving.

**Cost/benefit verdict:** the cooling half of this list is mandatory in every branch. Do it
first. The header/tune half is optional and is the money you'd throw away if you later swap.

### Branch B — Supercharge the VQ37

Centrifugal (Stillen/Vortech-type) kits are the established path. Community-reported outcomes
land in the **450–550 hp** range on stock internals with adequate intercooling and fueling.

**Pros:** biggest power jump per dollar that keeps the car legal and OEM-ish; keeps the factory
ECU strategy and OBD-II readiness; retains the stock engine's packaging, mounts, cooling
routing, and driveshaft.

**Cons:** centrifugal boost arrives high in the rev range, which is the *least* useful place for
a track car — you want torque at corner exit. Heat soak on track is a real problem and gets
worse the longer the session, which is precisely the wrong direction for this car's existing
weakness. And you've now added ~60 % more power to a stock cooling system, stock clutch, stock
diff.

**Verdict:** defensible, but it aggravates the car's actual limitation. If forced induction is
wanted, a **turbo** is the better track answer despite worse packaging, because you can size it
for midrange and it doesn't parasitically load the crank.

### Branch C — Turbocharge the VQ37

Single or twin, 500–600 hp is the commonly cited window with the right setup.

**Pros:** tuneable torque curve, can be sized for a fat midrange, better thermal efficiency than
a blower.
**Cons:** Z34 engine bay is tight; a V6 twin-turbo means two of everything; underhood heat rises
sharply, which again hits the oil-temperature weakness. Manifold and downpipe fabrication is
significant work. Emissions legality is harder than a blower in strict states.

### Branch D — LS swap

The well-trodden path. Multiple vendors sell engineered kits for the Z34 — **Sikky** (Stage 1
mounts + oil pan + filter relocation; Stage 2 adds headers), **Collins Performance
Technologies**, and **LOJ Conversions** (whose 370Z/G37 LSx basic kit with Z34 transmission
adapter is listed around **$4,270**). That kit price is *just the adapter hardware* — not the
engine, not the cooling, not the wiring, not the tune.

**Realistic all-in cost, done properly:**

| Line | Low | High |
|---|---|---|
| Engine (used LS3 / LQ4 / 5.3 truck motor at the low end) | $2,500 | $9,000 |
| Swap kit (mounts, crossmember, pan, headers, driveshaft) | $2,500 | $6,000 |
| Clutch + flywheel adapter | $800 | $2,000 |
| Wiring harness + standalone or adapted ECU | $1,200 | $3,500 |
| Fuel system (pump, lines, rails, injectors) | $600 | $1,800 |
| Cooling (radiator, fans, oil cooler, plumbing) | $900 | $2,000 |
| Exhaust from headers back | $800 | $2,500 |
| Tune (dyno) | $600 | $1,500 |
| Miscellaneous — always the biggest lie in any swap budget | $1,500 | $4,000 |
| **Total** | **$11,400** | **$32,300** |

**Pros:** torque everywhere, which is what actually makes a track car fast out of corners;
parts are cheap and available forever; the LS is simple, reliable, and thermally well-behaved
compared to the VQ; enormous knowledge base; dry-sump options exist off the shelf; the CD00A
transmission is *already* the transmission the LS-swap world adapts to, so that interface is
completely solved.

**Cons, in order of severity:**

1. **Legality.** This is the big one and it's state-dependent (Q-01). In a strict-emissions
   state this can be genuinely infeasible without meticulous work.
2. **Cost consumes the whole budget** and delivers less lap time than the same money in Phase 2–4.
3. **Downtime.** Weeks to months of a car on stands, needing space (Q-04).
4. **Weight distribution.** An LS3 dressed is broadly in the same weight class as the VQ37 —
   this is *not* a big weight saving, contrary to common belief. The real gain is that the LS
   can be set back further, which helps distribution, and that's a function of the kit you pick.
5. **You lose the car's character.** Worth naming — the VQ's 7,500 rpm ceiling is part of what
   a Z is. Some people regret this.

**Verdict:** the strongest swap option by a wide margin *if* a swap happens. Gate it on Q-01
and on budget growth past Phase 4.

### Branch E — Other swaps, briefly

| Engine | Verdict |
|---|---|
| **LT1 / LT4** (Gen V) | More power and better tech than LS, but direct injection makes wiring/fueling and standalone control meaningfully harder, and cost is much higher. Not worth the extra complexity here. |
| **Coyote (Ford 5.0)** | Great engine, but wide, heavy, tall, and there's no established Z34 kit. You'd be engineering the swap itself, which is a whole project on top of a project. |
| **2JZ-GTE** | Enormous cost now, huge tuning ceiling. Pure heart-over-head. No cost justification. |
| **RB26/RB25** | Same, plus a very tall, heavy iron-block inline six that hurts the front end and CG. |
| **VK56 (Nissan V8)** | Cheap and it's "still a Nissan," which helps in some emissions regimes. But heavy, low-revving, and thin aftermarket. |
| **VQ35HR / VQ37 rebuilt & built** | Forged internals + boost. Keeps everything legal and packaged. This is the quiet, sensible power answer for a street-legal car in a strict state. |

---

## 3. Decision matrix

Weighted for *this* project's stated priorities (track pace, street legality, comfort, budget
$25k ±10k over 1–2 yrs, long-term ownership).

| Criterion | Wt | A: N/A + cooling | B: Supercharge | C: Turbo | D: LS swap | E: Built VQ + boost |
|---|---|---|---|---|---|---|
| Lap time per dollar | 25% | 5 | 3 | 3 | 2 | 2 |
| Fits stated budget | 20% | 5 | 3 | 3 | 1 | 1 |
| Street legality risk | 20% | 5 | 4 | 3 | 2 | 4 |
| Reliability on track | 15% | 4 | 3 | 3 | 5 | 3 |
| Downtime / space needs | 10% | 5 | 4 | 3 | 1 | 2 |
| Ceiling / long-term headroom | 10% | 2 | 3 | 4 | 5 | 4 |
| **Weighted score** | | **4.65** | **3.30** | **3.10** | **2.25** | **2.45** |

Scores 1–5, higher better. The matrix is only as good as the weights — **if the weights are
wrong, change them, and the answer may flip.** If "ceiling" were weighted 40 %, LS wins.

---

## 4. Recommendation

**Phase 1–4: Branch A.** Fix the heat, add a header/tune only if the budget allows after chassis
work, and spend the real money on tires, brakes, dampers and aero. The car will be dramatically
faster and it will be a car you can actually drive while you develop parts for it.

**Phase 5+: revisit with data.** By then you'll have a season of logged temperatures, lap
times, and a clear answer to Q-01. If the state allows it and the budget has grown, LS is the
best swap. If the state doesn't, a built VQ with moderate boost is the sensible ceiling.

**The trap to avoid:** spending Phase 2 money on VQ-specific power parts (headers, intake,
supercharger) and then swapping in Phase 5, throwing all of it away. Cooling, chassis, brakes
and aero carry across every branch. Engine-specific parts don't.

---

## 5. Supporting documents

- `transmission-straight-cut.md` — the gearbox question, answered in detail
- `exhaust-valved.md` — valved exhaust as a custom-build project
- `cooling.md` — the heat problem and how to size the fix
- `../06-analysis/load-cases.md` — drivetrain torque cases feeding mount and arm design

## Sources

- [MotoIQ — 370Z engine & diff oil temps, hype or reality](https://motoiq.com/nissan-370z-bad-news-buzz-high-engine-diff-oil-temps-the-300-oil-change-engine-clatter-and-more-hype-or-reality/4/)
- [MotoIQ — Project 370Z, CSF triple-pass radiator testing](https://motoiq.com/project-370z-heated-battle-testing-the-csf-triple-pass-radiator/3/)
- [Grassroots Motorsports — Tech Tips: Nissan 370Z](https://grassrootsmotorsports.com/articles/tech-tips-nissan-370z/)
- [370Z oil temp issues thread — 370z.com forums](http://www.370z.com/Forums/tabid/88/aff/7/aft/205/afv/topic/Default.aspx)
- [Drifted — VQ37VHR motor guide](https://www.drifted.com/vq37vhr/)
- [MY350Z — how much HP can stock internals handle](https://my350z.com/forum/forced-induction/555766-how-much-hp-can-stock-internals-handle.html)
- [SIKKY — Nissan 370Z LSx swap kits](https://www.sikky.com/product-category/lsx-swap-kits/nissan-swap-kits/370z-nissan-swap-kits/)
- [Collins Performance Technologies — LS swap kits](https://collinsperformancetechnologies.com/collections/ls)
- [LOJ Conversions — 370Z/G37 LSx basic swap kit, Z34 transmission](https://lojkits.com/products/370z-g37-lsx-basic-swap-kit-z34-transmission)
