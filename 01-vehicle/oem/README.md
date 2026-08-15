# OEM Reference Data

Factory data for the Z34. Having this organised and local is worth a surprising amount — half of
"is this normal?" is answered by a torque spec or a factory tolerance.

| Folder | Contents |
|---|---|
| `fsm/` | Factory Service Manual sections, split by system and named by section code |
| `spec-sheets/` | Nissan press/spec sheets, dimensions, weights, gear ratios, capacities |
| `part-diagrams/` | Exploded parts-catalog diagrams with OEM part numbers |
| `wiring/` | Wiring diagrams and pinouts — essential for the exhaust valve and louver controllers, which need to tap chassis signals |
| `geometry/` | Suspension pickup points, alignment specs and ranges, published and (later) measured |

## `oem-specs.csv`

Machine-readable table of factory specifications so documents can cite one authoritative number
instead of each restating it. Columns: `system, parameter, value, unit, trim_applicability,
source, confidence`.

**Confidence codes:** `🟢 factory-documented` · `🟡 credible-secondary` · `🔴 forum/unverified`.
Nothing rated 🔴 gets used as a design input. This matters more than it sounds — Z34 suspension
geometry figures circulating online are frequently wrong, and a wrong pickup point silently
invalidates every calculation downstream of it.

## What to collect, in priority order

1. Torque specifications for every fastener you'll touch — prevents the most common expensive mistake
2. Suspension alignment specifications and adjustment ranges — the baseline your custom arms must beat
3. Suspension hardpoint geometry (then **verify against the actual car**)
4. Cooling system capacities, thermostat opening temps, fan trigger points — inputs to the cooling work
5. CAN bus pinout and signal list — inputs to the louver and exhaust controllers
6. Brake system specs: rotor dimensions, piston areas, master cylinder bore, pedal ratio —
   required to size any brake change without wrecking pedal feel
7. Chassis dimensions and body datum points — required for aero and for verifying a straight car
