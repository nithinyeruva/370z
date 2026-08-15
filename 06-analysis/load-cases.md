# Design Load Cases — MASTER

**This is the single source of truth for design loads.** Every PDR references cases from this
document by number. No part invents its own loads. If a vehicle parameter changes (mass, grip,
CG height, ride height), it changes *here* and every dependent part gets re-checked.

Status: **v0.1 — preliminary.** Built on target values from `../00-project/requirements.md` and
published Z34 dimensions. **All of it must be re-derived from measured data after Phase 1**
(corner scales + measured hardpoints). Treat as design guidance, not as certification.

---

## 1. Vehicle parameters

| Symbol | Parameter | Value | Source / confidence |
|---|---|---|---|
| m | Mass, ready to run + driver | 1,450 kg (3,197 lb) | Target R-01 + 180 lb driver — 🟡 assumed |
| L | Wheelbase | 2,550 mm (100.4 in) | Published Z34 — 🟢 |
| t_f | Track, front | 1,549 mm (61.0 in) | Published, stock wheels — 🟡 will change with offset |
| t_r | Track, rear | 1,560 mm (61.4 in) | Published, stock wheels — 🟡 |
| h | CG height | 480 mm | 🔴 **ESTIMATE ONLY.** Must be measured. Dominates every transfer calc. |
| %f | Static front weight fraction | 53 % | Target R-02 — 🟡 |
| μ_max | Peak tire friction coeff., 200TW hot | 1.30 | 🟡 conservative; slicks would be ~1.5 |
| K_φf | Front roll stiffness share | 55 % | 🔴 estimate; set by spring/bar choice, iterate |

Derived, static:

- Total weight W = 14,224 N (3,198 lbf)
- Front axle 7,539 N → **847 lbf per front corner**
- Rear axle 6,686 N → **751 lbf per rear corner**

> ⚠️ **CG height is the weak link.** Every load transfer number below scales linearly with h. A
> 480 mm estimate that's actually 520 mm makes all transfer figures 8 % low. Measuring CG height
> (raise one axle, re-weigh) is a Phase 1 must-do and it costs nothing but an afternoon.

---

## 1.1 Operating speed envelope — added 2026-07-26 (Q-05, EDR-009)

**Structural bounds and performance design points are different numbers.** Conflating them is
how you either over-build everything or evaluate aero at a speed the car never sees.

| | Speed | Used for |
|---|---|---|
| **Performance design point** | **65–75 mph** | Deciding whether an aero or grip device is *worth buying*. Representative corner speed at the likely home tracks. |
| **Structural bound (LC-9)** | **130 mph** | Sizing splitter mounts, wing uprights, tethers. Unchanged — Gingerman and Grattan exist, and a mount that fails at 130 fails regardless of how rarely 130 happens. |

Home-track candidates (Q-05), nearest first from Troy MI:

| Venue | Length | Character | 🟢/🟡 |
|---|---|---|---|
| M1 Concourse, Pontiac | 1.5 mi, 9 turns | Short, tight, ~10 mi from Troy. No city dB limit; street-legal exhaust required. | 🟡 |
| Waterford Hills, Clarkston | 1.42 mi | Short, tight, residential-adjacent. <75 dB at property line, visible muffler mandatory, open exhaust banned. | 🟡 |
| Gingerman, South Haven | 2.14 mi | Faster, ~3 h away | 🟡 |
| Grattan, Belding | 2.0 mi | Faster, elevation, ~2.5 h away | 🟡 |

**Downforce as a function of speed.** `F = ½ρv²·C_L·A`, ρ = 1.225 kg/m³, on a 3,000 lb car:

| Speed | C_L·A = 1.0 | C_L·A = 1.5 | % of vehicle weight (C_L·A = 1.0) |
|---|---|---|---|
| 50 mph | 69 lb | 103 lb | 2.3 % |
| 60 mph | 99 lb | 149 lb | 3.3 % |
| **70 mph** | **135 lb** | **202 lb** | **4.5 %** |
| 80 mph | 176 lb | 264 lb | 5.9 % |
| 100 mph | 275 lb | 413 lb | 9.2 % |
| 130 mph | 465 lb | 698 lb | 15.5 % |

> **The consequence:** at home-track corner speeds a full club aero package is worth roughly
> **3–5 % added vertical load**, against a tire/damper/brake package that acts at every speed on
> the lap. This is the basis for EDR-009 de-prioritising Phase 4 below Phase 2, and for EDR-010
> re-setting the active-louver CFD gate to 65 mph.

---

## 2. Load case definitions

| Case | Description | Long. | Lat. | Vert. | Use |
|---|---|---|---|---|---|
| **LC-1** | Static | 0 | 0 | 1.0 g | Datum |
| **LC-2** | Max braking, straight | 1.30 g | 0 | 1.0 g | Front uprights, lower arms, tension rods, brake mounts |
| **LC-3** | Max cornering, steady | 0 | 1.40 g | 1.0 g | All lateral links, both axles |
| **LC-4** | Combined trail-brake | 0.90 g | 0.90 g | 1.0 g | Realistic worst combined — usually the fatigue driver |
| **LC-5** | Corner exit, power-on | −0.60 g | 1.10 g | 1.0 g | Rear links, subframe, diff mounts |
| **LC-6** | Kerb strike, single wheel | 0 | 0.5 g | **3.5 g** | Vertical/bump path — often the true peak load |
| **LC-7** | Kerb strike, ultimate | 0 | 0 | **5.0 g** | Ultimate check: no fracture, permanent set acceptable |
| **LC-8** | Jacking / lift point | 0 | 0 | 1.0 g at 2 pts | Sill and control-arm handling loads |
| **LC-9** | Aero, 130 mph max downforce | 0 | 0 | +DF | Splitter, wing mounts, uprights (Phase 4) |

Grip cases use μ = 1.40 as an upper bound rather than the 1.30 nominal, giving ~8 % margin on
the tire assumption itself before any safety factor is applied.

---

## 3. Worked results — front outside corner vertical load

Load transfer, longitudinal: `ΔW = m·a·h / L`
Load transfer, lateral: `ΔW = m·a·h / t`, distributed front/rear by roll stiffness share.

| Case | Front-outside F_z | Notes |
|---|---|---|
| LC-1 static | 3,769 N (847 lbf) | |
| LC-2 braking 1.30 g | **5,510 N (1,239 lbf)** | Transfer +3,481 N onto the front axle |
| LC-3 cornering 1.40 g | **7,164 N (1,610 lbf)** | Total transfer 6,171 N, 55 % to front |
| LC-4 combined 0.9/0.9 | **7,156 N (1,609 lbf)** | Essentially ties LC-3 — and happens far more often |
| LC-6 kerb 3.5 g | **13,193 N (2,966 lbf)** | Governs the vertical/bump load path |

**Design vertical load, front corner: F_z,max = 13.2 kN (LC-6).**
**Design lateral load at the contact patch: F_y = μ · F_z = 1.4 × 7,164 ≈ 10.0 kN (LC-3).**
**Design longitudinal load at the contact patch: F_x ≈ 1.3 × 5,510 ≈ 7.2 kN (LC-2).**

> **Note that LC-4 ties LC-3.** This matters more than it looks: peak cornering happens a few
> times a lap, but combined trail-braking load happens at every corner entry. LC-4 is the case
> that writes the fatigue spectrum, and fatigue — not static yield — is what actually breaks
> suspension parts.

---

## 4. From contact patch to link loads — the method

The numbers above are at the tire contact patch. Converting them to loads *in a specific link*
requires the actual 3D hardpoint coordinates, which we do not yet have. The procedure, in order:

1. **Measure hardpoints.** Get the inboard and outboard pickup coordinates in a car-fixed frame.
   Methods, cheapest first: plumb-bob + tape + string grid on a level floor (±3 mm, adequate for
   first pass); photogrammetry from a calibrated target set (±1–2 mm); a borrowed portable CMM
   or FARO arm (±0.1 mm, ideal).
2. **Build the kinematic model.** Any of: a spreadsheet with vector statics, a free multibody
   tool, or a parametric CAD sketch. The front is a double wishbone (upper A-arm + lower L-arm
   with a separate tension rod); the rear is a multi-link.
3. **Resolve the FBD.** Each link is a two-force member (axial only) *if* it has spherical joints
   at both ends. An A-arm with two inboard bushings and one outboard ball joint is not, and
   carries bending. This distinction decides whether the part is a tube or a fabrication.
4. **Extract per-link axial loads** for each LC.
5. **Apply safety factors** (§5) and size.
6. **FEA to confirm** — never to discover. If FEA is telling you something your hand calc didn't
   predict, one of them is wrong and you need to find out which before trusting either.

**Bounding estimate for early sizing, front lower arm:** for typical double-wishbone geometry
the lower lateral link sees roughly **1.5–2.5×** the contact-patch lateral force, because the
upper arm reacts a smaller opposing force at a shorter moment arm. That puts the front lower
arm in the **15–25 kN** range at LC-3. Use 25 kN as a placeholder for concept sizing and
replace it with the real number after step 4. **Do not manufacture anything off a placeholder.**

---

## 5. Safety factors

| Part class | vs. Yield | vs. Ultimate | Fatigue |
|---|---|---|---|
| Safety-critical (control arms, uprights, hubs, steering, brake mounts) | **1.5** | 2.5 | Infinite life at LC-4 spectrum |
| Structural non-critical (aero mounts, brackets, bracing) | 1.5 | 2.0 | 10⁶ cycles |
| Non-structural (ducts, shrouds, trim) | 1.2 | — | — |

**On fatigue, since it's the thing that actually kills these parts:** design safety-critical
components for infinite life — keep the alternating stress under the endurance limit for the
LC-4 spectrum. Note that **aluminium has no true endurance limit** — it will eventually fail at
any stress amplitude. That's the single strongest argument for steel (4130) over aluminium in a
suspension link that you personally designed without access to fatigue testing. It's also why
production cars use stamped steel arms and why a billet 7075 arm made by someone without
test data is a worse part than a plain 4130 tube one.

**Additional rules for safety-critical parts:**

- No welds in the highest-stress region if avoidable; weld in low-stress zones
- Certified material with a mill cert, not eBay "chromoly"
- Minimum two independent load paths where practical, or a design where failure is
  progressive and visible rather than sudden
- Design for inspection — you should be able to see a crack starting
- Rod ends and spherical bearings sized on the **manufacturer's static radial rating** with the
  same SF, and never loaded in a way that puts bending into the ball

---

## 6. Aero loads (Phase 4, placeholder)

Downforce scales with v²: `F = ½ · ρ · v² · S · C_L`. At sea level ρ = 1.225 kg/m³.
At 130 mph (58.1 m/s), dynamic pressure q = 2,068 Pa. A splitter of 0.35 m² frontal projected
area at C_L = 1.5 produces roughly 1,085 N (244 lbf) — and that load is applied at the far end
of a cantilever, so the moment into the mounts is what sizes them, not the force.

Fill in properly once CFD exists. Until then, treat any aero mount as needing to survive
**3× the CFD-predicted load**, because the CFD will be wrong and the failure mode (splitter
departing at speed) is severe.
