# Phase Plan

Ordering principle: **the cheapest lap time on a 3,300 lb car is not horsepower.** Tires,
brakes, cooling, and driver come first; power is the most expensive second-per-dollar on the
list. The plan reflects that, and it deliberately puts the engine swap last.

Second ordering principle: **custom parts start non-safety-critical.** The first things you
design and make should be parts that, if they fail, cost you a session — not a car.

---

## Phase 0 — Now → purchase (cost: ~$0) · **re-baselined 2026-07-26, EDR-008**

You are here, and you are here for **roughly 18–30 months**, not a few months.

> ### The arithmetic, stated plainly
>
> Q-13: current savings rate is **~$200/month**, held in investments. Q-11: graduating Michigan
> State **spring 2027**, likely return offer at Atomic Industries, staying in Troy ~3 years.
>
> | | |
> |---|---|
> | Saved between now and graduation (10 mo × $200) | **~$2,000** |
> | Months to reach $22,000 at $200/month | **110 months — 9.2 years** |
> | Months to reach $22,000 at $1,500/month (post-employment) | **~15 months** |
>
> The car is bought with **employment income**, not with pre-graduation savings. Realistic
> purchase window: **late 2027 if financed, mid/late 2028 if cash.** The stated "$25k ±10k over
> the first 1–2 years" is a *post-employment* budget measured from purchase, not from today.
>
> **This is good news for the engineering.** Phase 0 is the cheapest phase and the highest
> skill-per-dollar one, and Q-03 names engineering development as an explicit goal. An 18–30
> month Phase 0 should be *deeper*, not just longer. That's the point of the rewrite below.

**Core (unchanged):**

- [ ] Freeze requirements (`requirements.md`)
- [x] Resolve the state-legality question (Q-01) → **Michigan**
- [ ] Pick CAD + FEA + CFD toolchain and get fluent (`06-analysis/toolchain.md`)
- [ ] Buying-guide checklist and a **saved search running now** (`01-vehicle/buying-guide.md`)
- [ ] Save money — and answer **Q-14** (finance vs. cash), which decides how much of the
      post-purchase budget actually reaches the parts

**Expanded, because there is now time to do it properly:**

- [ ] Build a parametric Z34 suspension model from *published* geometry as a placeholder, flagged
      unverified — then build the **measurement jig and procedure** that will replace it in
      Phase 1. Designing the measurement is half the work and costs nothing.
- [ ] Valved exhaust **controller** — schematic, firmware, bench rig. Architecture-agnostic, so
      it proceeds regardless of Q-10 (EDR-006 amendment).
- [ ] **CAN reverse-engineering rig.** Buy a $30 MCP2515 and a used Z34 ECU/cluster off eBay, or
      practice on any CAN bus you can reach. This unblocks both the louver controller and the
      data logging plan, and it is a strong standalone portfolio piece.
- [ ] **Louver CFD study, run before the car exists.** The EDR-010 gate (30 lb at 65 mph) can be
      evaluated on a generic Z34 body model today. If it fails, you have saved Phase 4 money and
      produced a publishable negative result. Do this early.
- [ ] Data-logging plan and channel list
- [ ] **Get fluent in FEA on a part you'll actually make** — the rear toe arm (`Z34-SUS-001`) is
      a two-force member and is the right first model
- [ ] **Seat time is the cheapest lap time and you don't need the car for it.** Autocross a
      borrowed/rented car, do a school, or kart. See Q-17.

**Deliverable:** a design backlog with real analysis behind it, plus a working controller bench
rig and a completed CFD gate decision, so that Week 1 of ownership isn't spent reading forums.

## Phase 1 — Purchase + baseline (~$1,500–3,000 on top of the car)

Goal: know exactly what you bought, and don't break it.

- [ ] Buy the car (≤ $30k, target ≤ $22k)
- [ ] Full fluids, brake fluid to a high-temp DOT4, inspect everything
- [ ] **Corner-scale the car and measure it.** Ride heights, corner weights, and — critically —
      **measure the suspension hardpoints** off the actual car. This is the single most
      valuable data-collection act in the project; everything you design later depends on it.
- [ ] Install data logging (AiM Solo 2 DL / RaceBox / or OBD-II + GPS) and gauges for
      oil temp, oil pressure, coolant, diff temp
- [ ] Baseline track day on stock everything. Log it. This is your control experiment.
- [ ] Baseline dyno pull

**Do not modify anything before the baseline session.** Without it you have no way to measure
whether any of your own parts actually worked.

## Phase 2 — Survive + grip (~$9,000–13,000)

This phase produces the largest lap-time gain of the whole project and almost none of it is
custom. That's fine — buy the solved problems, spend your engineering on the unsolved ones.

| Item | Est. | Custom? |
|---|---|---|
| Coilovers, double-adjustable | $2,500–3,500 | Off-shelf |
| Wheels, 18×9.5 / 18×10.5, lightweight | $1,600–2,600 | Off-shelf |
| Tires, 200TW, 2 sets | $1,600–2,400 | Off-shelf |
| Brake pads f/r + SS lines + high-temp fluid | $700–1,100 | Off-shelf |
| Two-piece front rotors | $900–1,500 | Off-shelf |
| Oil cooler + upgraded radiator + diff cooler | $1,400–2,300 | Partly custom (ducting) |
| Baffled oil pan or Accusump | $500–1,200 | Off-shelf |
| Alignment + corner balance | $300–500 | — |
| Seat + harness + harness bar | $900–1,800 | Off-shelf |

**First custom parts land here:** brake cooling ducts, radiator/oil-cooler shrouding, hood/fender
venting. Printed and sheet-metal. Low risk, high value, immediately measurable against Phase 1
baseline temps.

## Phase 3 — Own-design mechanical (~$4,000–8,000)

Now you have measured hardpoints, baseline data, and a car that survives a session.

- [ ] Valved exhaust system — `Z34-EXH-001` (see `02-powertrain/exhaust-valved.md`)
- [ ] Adjustable rear camber + toe arms — `Z34-SUS-001/002`
- [ ] Front tension rods (caster adjustment) — `Z34-SUS-003`
- [ ] Front upper control arms w/ camber & caster — `Z34-SUS-004`
- [ ] Roll-center correction — extended lower ball joints — `Z34-SUS-005`
- [ ] Bracing / structural stiffening as measured to be needed

Sequenced so that the *simplest* arm (rear toe: a straight two-force member) is designed and
made first, and each subsequent part is harder. Learn the process on the easy one.

## Phase 4 — Aero (~$3,000–6,000) · **de-prioritised 2026-07-26, EDR-009**

Only after the mechanical platform is stable, because aero changes are meaningless if the
car's mechanical balance is still moving.

> **Re-ordered by Q-05.** The likely home tracks (M1 Concourse 1.5 mi, Waterford Hills 1.42 mi)
> are short and slow, and downforce scales with v². Build the speed-*insensitive* items —
> hood/fender venting, undertray, air dam — which double as cooling and attack lift. **Defer the
> wing, diffuser and canards**, which are the expensive, draggy, speed-sensitive end. Detail in
> `../04-aero/aero-strategy.md` and `../06-analysis/load-cases.md` §1.1.

- [ ] Splitter + air dam + splitter supports, front
- [ ] Flat floor / partial undertray
- [ ] Rear diffuser
- [ ] Rear wing + uprights (chassis-mounted, not trunk-mounted)
- [ ] Canards — **last**, they're a balance trim tool, not a starting point
- [ ] Active louver system — `Z34-AER-00X` (highest technical risk item in the project)

## Phase 5 — Power (deferred; $6,000–25,000+ depending on branch)

Deliberately last. See `02-powertrain/powertrain-strategy.md` for the full branch analysis.
The short version: a well-executed LS swap consumes essentially the entire stated first-phase
budget by itself, and does nothing for you that Phases 2–4 don't do better per dollar.

---

## Budget reality check against the stated $25k ± $10k / 1–2 years

| | Low | High |
|---|---|---|
| Phase 1 | $1,500 | $3,000 |
| Phase 2 | $9,000 | $13,000 |
| Phase 3 | $4,000 | $8,000 |
| Phase 4 | $3,000 | $6,000 |
| **Subtotal, Phases 1–4** | **$17,500** | **$30,000** |
| Consumables: tires, pads, fluids, entry fees, 2 yrs | $3,000 | $7,000 |
| **Total** | **$20,500** | **$37,000** |

Phases 1–4 fit the budget. **Phase 5 does not fit inside it.** That's the honest read, and it's
why the swap is scheduled as a Year 3+ decision rather than a Year 1 one.

The consumables line is the one people underestimate. Two sets of 200TW tires a year plus pads
plus entry fees is a real $2–4k/yr that isn't parts.

### ⚠️ What this table still gets wrong — added 2026-07-26 (Q-13, EDR-008)

**The table above has no financing row, and it should.** If the car is financed, a $400–500/month
payment is **$4,800–6,000/year that Phases 2–4 never see** — comparable to the entire Phase 4
line. On a post-tax engineer's salary saving ~$1,200–1,500/month toward the car, Phases 1–4 take
**17–30 months** cash, and a car payment pushes that toward the high end or past it.

Three things follow:

1. **"$25k over the first 1–2 years" is achievable only at the low end of every phase, and only
   if the car is bought outright.** Financed, plan on 3 years for Phases 1–4. Answer **Q-14**.
2. **Phase 2 outranks Phase 4 for the money.** EDR-009: at home-track speeds the Phase 4 aero
   package buys ~3–5 % vertical load, while Phase 2 acts at every speed on a 1.4-mile lap. If
   the budget compresses, **Phase 4's wing/diffuser end is what gets cut**, not Phase 2.
3. **Tooling needs its own line (Q-07), and its priority is now higher, not lower.** At $200/month
   a $600 laser-cut order is three months of income. It cannot stay buried inside "Phase 3 custom
   parts" where it competes invisibly with material cost.
