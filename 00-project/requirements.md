# Vehicle Requirements & Target Spec — DRAFT v0.1

Status: **draft, not frozen.** Numbers here are proposals to argue with, not commitments.
Everything downstream (load cases, part sizing, spring rates, aero targets) inherits from this
document, so getting it wrong here propagates. Review before Phase 1.

## 1. Mission statement

A street-legal Nissan 370Z that behaves like a club-level time-attack car, is driven to the
track under its own power, and is comfortable enough that a 2-hour highway drive is not
punishment. Owner-designed and owner-built parts wherever it is safe and economical to do so;
off-the-shelf for wheels, tires, brake friction and calipers.

**Third goal, confirmed by Q-03 and now explicit:** *engineering development.* This is not
decoration — it changes decisions. Where designing a part and buying a part are close on cost and
lap time, **design it**, because the design work is itself a deliverable. It does not license
designing safety-critical parts badly; the working rule in `../README.md` (custom parts start
non-safety-critical) still governs.

**Explicit non-goals:** drag racing, drifting, show car, chasing a peak dyno number,
class-legality in any specific race series — **confirmed as a non-goal by Q-03, see §6.**

## 2. The central tension

"Track car feel" and "street legal + comfortable" pull in opposite directions on four axes.
Where the build lands on each of these is the single most important set of decisions in the
project, because they cascade into every part.

| Axis | Track wants | Street wants | Proposed position |
|---|---|---|---|
| **Spring rate / damping** | High rate, low travel, stiff bar | Compliance, travel, isolation | **Double-adjustable dampers**, moderate rate. Buy the adjustability, not the stiffness. |
| **Bushings** | Spherical — zero compliance, precise | Rubber/poly — quiet, no NVH | **Hybrid.** Spherical where it buys alignment stability (rear toe/camber, front tension rod). Poly or high-durometer rubber where it sits in a noise path. |
| **Noise** | Loud = light, free-flowing | Legal + not fatiguing | **Valved exhaust** is the direct answer. This is a legitimate custom-part project — see `02-powertrain/exhaust-valved.md`. |
| **Weight** | Strip everything | AC, sound deadening, airbags | **Keep AC.** Remove sound deadening, spare, rear seats-equivalent trim, subwoofer. AC is ~25 lb and makes the car usable. |

## 3. Performance targets (proposed)

| # | Requirement | Target | Threshold (min. acceptable) | How verified |
|---|---|---|---|---|
| R-01 | Curb weight, ready to run, no driver, half tank | 3,000 lb | 3,150 lb | Corner scales |
| R-02 | Front / rear weight distribution | 52 / 48 | 54 / 46 | Corner scales |
| R-03 | Steady-state lateral accel, 200TW tire | 1.15 g | 1.05 g | Skidpad / logged data |
| R-04 | Peak braking decel, 60→0, hot | 1.15 g | 1.05 g | Logged data |
| R-05 | Brake fade over 20-min session | < 10% pedal travel increase, no fluid boil | No fade-out | Track, IR temps |
| R-06 | Engine oil temp, 20-min session, 90 °F ambient | < 250 °F | < 265 °F | Gauge / logged |
| R-07 | Coolant temp, same conditions | < 215 °F | < 230 °F | Gauge / logged |
| R-08 | Diff oil temp, same conditions | < 250 °F | < 280 °F | Gauge / logged |
| R-09 | Power-to-weight, ready to run | ≤ 9.0 lb/hp | ≤ 10.5 lb/hp | Dyno + scales |
| R-10 | Aero balance at 100 mph (Phase 4+) | Downforce, front-neutral, CoP within ±3% of static wt. dist. | No net front lift | CFD + on-track balance |
| R-11 | Full-lock steering, no tire/fender contact at design ride height | Pass | Pass | Physical |
| R-12 | Ground clearance at lowest point, design ride height | ≥ 3.5 in | ≥ 3.0 in | Measured |

**On R-12 / ride height:** this is the requirement that most directly conflicts with everything
else. A 3.0 in minimum front splitter height is roughly the floor for a car that uses public
driveways. Design the splitter to be removable or to break away.

## 4. Legal & compliance requirements

| # | Requirement | Notes |
|---|---|---|
| L-01 | ~~Passes state safety inspection~~ | ✅ **N/A — Michigan has no periodic safety inspection** (Q-01). VIN inspection at out-of-state/rebuilt registration only. |
| L-02 | ~~Passes state emissions inspection~~ | ✅ **N/A — Michigan has no I/M emissions program** (Q-01). **This does not relax L-03.** |
| L-03 | Catalytic converters retained | Federal tampering rules apply regardless of state inspection |
| L-04 | Exhaust noise at legal limit in "quiet" valve position | Michigan: ~80 dB @ 50 ft; **95 dBA stationary @ 20 in** is the design target. 🟡 |
| L-04a | **Visible muffler; exhaust passes through a noise-dissipative device in every valve state** | ⬆️ **New, added 2026-07-26 (Q-05).** Waterford Hills requires a visible muffler and bans open exhaust; M1 Concourse requires street-legal exhaust. This is a *venue* requirement and holds independently of MCL 257.707 — see EDR-006 amendment. It is what actually forces the dual-muffled architecture. 🟡 |
| L-05 | DOT-approved lighting, glass, tires retained | Wheel/tire package must be DOT |
| L-06 | Aero devices must not project hazardously | Some states regulate protruding bodywork; splitter/wing overhang matters |

## 5. Design & manufacturing constraints (from owner capability)

| # | Constraint | Consequence for design |
|---|---|---|
| M-01 | In-house = FDM now, **SLA planned** (Q-11), hand tools | Printed parts are prototypes, fixtures, ducts, and non-structural aero only. SLA adds fine-detail masters and fixtures, not load paths. |
| M-02 | Welding available in ~1–2 years, not now | Phase 1–3 parts must be bolt-together or vendor-welded |
| M-03 | Subtractive (CNC, laser, waterjet, turning) outsourced — **outsourcing explicitly accepted** (Q-11) | Design for 3-axis, sheet-flat patterns, standard stock sizes. Avoid 5-axis and exotic setups. Metro Detroit vendor density is a genuine advantage; get real quotes early. |
| M-06 | **Employer shop access is not a design assumption** (Q-11) | Q-11 notes makerspace access at Atomic Industries. Treat as a bonus, never as a dependency: employment can end, and personal use of employer equipment plus IP-assignment language is a real question that should be checked before any part of a public portfolio is made there. See **Q-16**. |
| M-04 | No in-house heat treat, anodize, or NDT | Buy pre-treated stock, or spec vendor-supplied finishing. Safety-critical parts get vendor-certified material. |
| M-05 | No wind tunnel, no chassis dyno at home | Validation = CFD + on-car pressure/tuft testing + logged data. Rent dyno time. |

**Implication:** the natural first custom parts are *sheet-metal-and-fastener* parts and
*printed ducting* — not machined uprights. See `00-project/phase-plan.md`.

## 6. ✅ Resolved: no class-based competition (Q-03, 2026-07-26)

Q-03: *"mostly for trackdays, having fun (legally) on the streets, engineering development."*

**No rule set applies.** Two consequences, in opposite directions, and both should be recorded:

- ✅ **Active aero is unblocked.** The louver system `Z34-AER-008` is not banned by anything.
  Its remaining risk is technical, not regulatory.
- ⚠️ **But Q-05 replaced the rules constraint with a physics one.** The likely home track is short
  and slow, so the *performance* case for aero is weak even though the *legal* case is now clear.
  The louver system is reclassified as an engineering-development project (**EDR-010**), and
  Phase 4's speed-sensitive parts are deferred (**EDR-009**).
- Engine swaps are not class-penalised — but per **EDR-003 amendment 2** the swap is now blocked
  by arithmetic instead.

**What still constrains aero:** L-06 (protruding bodywork on a street-legal car) and each venue's
tech inspection. Neither is a design driver at the sizes contemplated.

## 7. Requirement change control

Change a target → note it in the decision log with the date and reason → propagate to
`06-analysis/load-cases.md` if it touches mass, grip, or ride height. Those three drive
essentially every structural number in the project.
