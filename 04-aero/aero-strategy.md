# Aero Strategy

Phase 4. Deliberately after the mechanical platform is stable, because tuning aero on a car whose
mechanical balance is still moving means you learn nothing from either.

## Principles

1. **Balance beats magnitude.** A car with 200 lb of downforce split correctly is faster and far
   more drivable than one with 400 lb split wrong. Aero that moves the centre of pressure away
   from the weight distribution creates a car that's unpredictable *as a function of speed*,
   which is the worst kind of unpredictable.
2. **Front downforce is cheap, rear downforce is expensive.** A splitter is a piece of flat
   material. A wing that produces equivalent rear load is a much bigger, draggier, more
   complicated object. This asymmetry is why so many amateur cars end up understeer-limited at
   high speed — they added the cheap end and not the expensive end.
3. **Reducing lift is easier than creating downforce.** A production car body generates
   significant lift, especially at the front. Sealing the front, venting the wheel arches and
   flattening the floor buys a lot before any wing exists.
4. **Order matters:** splitter + air dam → floor/undertray → diffuser → wing → canards. Canards
   are a *balance trim*, not a starting point. Adding canards to an unbalanced car is treating
   a symptom.
5. **Downforce scales with v².** `F = ½ρv²SC_L`. At 60 mph you have a quarter of what you have at
   120. Aero doesn't help in slow corners. If your track is tight, spend the money on tires.

## Cooling and aero are the same problem

Every hole in the front of the car is drag, and every bit of air that goes through the radiator
has to leave somewhere. Ducting the radiator exit out through the hood does three things at once:
improves cooling flow, reduces underhood pressure (which reduces front lift), and removes hot air
from the engine bay. **Hood venting is one of the highest-value single modifications on a track
370Z** and it directly attacks the platform's known heat problem.

This is the intersection where the active louver idea lives — see `active-louvers.md`.

## Parts list, Phase 4

| Part | No. | Notes |
|---|---|---|
| Front splitter + air dam | `Z34-AER-001` | The air dam under the bumper matters as much as the splitter ahead of it — it's what stops air going under the car |
| Splitter support rods | `Z34-AER-002` | Tension rods to the bumper beam. Must resist LC-9 plus the impact case of hitting a kerb. Design to fail predictably. |
| Flat floor / partial undertray | `Z34-AER-003` | Big, cheap gains. Also affects cooling and heat management — check exhaust clearance carefully. |
| Rear diffuser | `Z34-AER-004` | Only works if the floor ahead of it is flat. Diffuser on a stock underbody is decoration. |
| Rear wing + uprights | `Z34-AER-005` | **Chassis-mounted, not trunk-mounted.** A trunk lid cannot carry wing load. |
| Canards | `Z34-AER-006` | Balance trim, last |
| Hood/fender venting | `Z34-AER-007` | High value, also serves cooling |
| Active louver system | `Z34-AER-008` | See `active-louvers.md` |

## Validation without a wind tunnel

- **CFD** — OpenFOAM (free), SimScale (free tier). A rough model of the whole car with a moving
  ground plane and rotating wheels tells you *directions* reliably and *magnitudes* poorly. Use
  it to compare A vs. B, not to predict absolute downforce.
- **Tuft testing** — wool tufts taped in a grid, GoPro, drive at speed. Crude, cheap, and it
  shows separation and reattachment directly. The single best value-per-dollar aero tool
  available to a private builder.
- **Pressure taps** — differential pressure sensors at points of interest, logged. This is how
  you get real numbers, and it's the input the active louver controller needs anyway, so it's
  dual-purpose.
- **Ride-height change under load** — measure with damper potentiometers or with a simple
  zip-tie-on-the-shaft trick. Downforce compresses the suspension; measured compression plus
  known wheel rate gives you actual downforce. **This is the cheapest way to measure real
  downforce on a real car** and it's a great portfolio result.
- **Balance on track** — the driver's report of how the car behaves at 100+ mph vs. 50 mph is a
  legitimate aero measurement. If it understeers only at high speed, the front is lifting.

## ✅ Rules check — RESOLVED 2026-07-26 (Q-03)

**No class-based competition.** Q-03: *"mostly for trackdays, having fun (legally) on the streets,
engineering development."* Club aero regulations therefore do not apply, and the
**active-aero ban objection against `Z34-AER-008` is gone entirely.** Requirements §6 is closed.

What still binds: DOT/street-legality on protruding bodywork (L-06), and each venue's own tech
inspection. Nothing here is rule-limited.

---

## ⚠️ Speed envelope — this is now the binding constraint (Q-05, EDR-009)

Q-03 removed the rules objection. Q-05 replaced it with a harder one: **the home track is slow.**
M1 Concourse is 1.5 mi / 9 turns and Waterford Hills is 1.42 mi — the two closest to Troy are
also the two least aero-sensitive. Principle 5 above is no longer a caution, it is the governing
fact.

Full table in `../06-analysis/load-cases.md` §1.1. The short version, on a 3,000 lb car with a
plausible club package (C_L·A ≈ 1.0):

- **70 mph → 135 lb → 4.5 % of vehicle weight**
- 100 mph → 275 lb → 9.2 %
- 130 mph → 465 lb → 15.5 %

**Re-ordered Phase 4 priority.** The parts split cleanly into speed-insensitive and
speed-sensitive, and the money should follow that split:

| Priority | Parts | Why |
|---|---|---|
| **1 — build these** | Hood/fender venting `AER-007`, flat floor/undertray `AER-003`, air dam `AER-001` | Dual-purpose with cooling, attack *lift* rather than create downforce, and cooling benefit is speed-insensitive. These earn their money at 60 mph. |
| **2 — build if budget allows** | Front splitter `AER-001`, splitter supports `AER-002` | Cheap per pound of front load, but the load is small at home-track speed |
| **3 — defer** | Rear wing `AER-005`, diffuser `AER-004`, canards `AER-006` | Most expensive, most drag, most speed-sensitive. Poor value below 80 mph. Revisit if Q-15 makes Gingerman or Grattan the home track. |

**Structural sizing does not change.** LC-9 stays at 130 mph. Anything that gets built gets built
to survive the fastest track you might visit, not the one you visit most.
