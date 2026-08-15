# Material Allowables

> **Corrosion is a hard constraint, not a preference — EDR-007, FIRMED 2026-07-26 (Q-11).**
> Troy, Michigan for ~3 years on a keep-forever car means salt exposure is a *known* condition.
> Every material choice below carries a coating obligation: no bare 4130 on the car, aluminium
> isolated from stainless fasteners, drain paths in every enclosed section. Specify the finish on
> the drawing, not after the part exists. Relaxes only if Q-08 comes back "stored October–April."

Reference values for design. **Always verify against the actual mill cert for safety-critical
parts** — these are nominal handbook values and real stock varies.

## Metals

| Material | Condition | Sy (MPa/ksi) | Su (MPa/ksi) | E (GPa) | ρ (g/cm³) | Endurance limit | Weldable |
|---|---|---|---|---|---|---|---|
| 4130 | Normalized | 460 / 67 | 670 / 97 | 205 | 7.85 | ~0.5·Su | TIG, yes |
| 4130 | Q&T (varies) | 700+ / 100+ | 900+ / 130+ | 205 | 7.85 | ~0.5·Su | Post-weld treat needed |
| 4340 | Q&T | 700–1100 | 1000–1300 | 205 | 7.85 | ~0.5·Su | Fussy |
| 1026 DOM | As-drawn | 350 / 51 | 485 / 70 | 205 | 7.85 | ~0.5·Su | Very |
| 6061 | T6 | 276 / 40 | 310 / 45 | 69 | 2.70 | **None** | Yes — HAZ drops to ~T4 |
| 7075 | T6 | 503 / 73 | 572 / 83 | 72 | 2.81 | **None** | **No** |
| 304 SS | Annealed | 215 / 31 | 505 / 73 | 193 | 8.00 | — | Yes |
| Ti-6Al-4V | Annealed | 880 / 128 | 950 / 138 | 114 | 4.43 | ~0.5·Su | Specialist |

**The line that matters most in this table is "Endurance limit."** Steels have one — below that
alternating stress, the part lasts indefinitely. Aluminium alloys do not; they accumulate fatigue
damage at any stress amplitude. For a self-designed suspension component with no fatigue test
program, that's decisive. See `../03-chassis/control-arms.md`.

## Polymers (printed parts)

| Material | HDT (°C) | Tensile (MPa) | UV | Use here |
|---|---|---|---|---|
| PLA | ~55 | 50–60 | Poor | **Mock-ups and fixtures only.** Will deform in a hot car, let alone an engine bay. |
| PETG | ~70 | 45–55 | Fair | Interior brackets, cool-zone ducting, prototypes |
| ASA | ~95 | 40–50 | **Good** | Exterior parts, ducting — the right default for anything outside |
| ABS | ~95 | 40–45 | Poor | Similar to ASA but worse UV; use ASA instead |
| Nylon (PA12) | ~95 | 45–50 | Fair | Tough, ductile, good for clips and impact parts. Hygroscopic — dry before printing. |
| **PA-CF** | ~140 | 80–110 | Fair | **The workhorse for real underhood/duct parts.** Stiff, dimensionally stable. |
| PC | ~120 | 60–70 | Fair | Heat-resistant, difficult to print well |
| PPS / PEEK | 200+ | 90+ | Good | Genuine high-temp. Expensive, needs a capable printer. |

**Rules for printed parts on a car:**

1. **Nothing structural or safety-critical is printed.** Ducts, shrouds, covers, brackets in
   non-critical paths, fixtures, mock-ups. That's the list.
2. **Layer adhesion is the weak axis.** Orient so the primary load is in-plane, never across
   layers. This single decision changes part strength by 2–3×.
3. Underhood ambient can exceed 100 °C. PLA and PETG are not candidates there. Check the actual
   temperature with a thermocouple before assuming.
4. UV and heat cycling degrade printed parts over months, not days. Inspect them; treat them as
   consumables and design them to be re-printable.
5. **Print prototypes of parts you'll have machined.** Checking fit, clearance and steering-lock
   interference in $3 of filament before a $400 machining order is the highest-value use of the
   printer in the whole project.

## Fasteners

| Grade | Proof (MPa) | Su (MPa) | Notes |
|---|---|---|---|
| Grade 5 / Class 8.8 | 585 | 830 | General |
| **Grade 8 / Class 10.9** | 830 | 1040 | **Suspension default** |
| Class 12.9 | 970 | 1220 | High strength, more notch-sensitive |
| ARP / aerospace | varies | 1300+ | Rolled threads after heat treat — genuinely better fatigue life |
| Stainless A2/A4 | ~210 | ~500 | **Weaker than grade 5.** Corrosion resistance, not strength. Never in a suspension link. |

- Bolts in a suspension joint should be in **double shear** wherever possible
- Preload matters — a properly torqued joint carries load by friction, not by the bolt in shear
- Use nyloc or castellated + cotter for anything safety-critical. Not a lock washer.
- **Galvanic pairing:** aluminium against stainless will corrode. Isolate, or use a compatible
  coating.

## ⚠️ Michigan corrosion rules (EDR-007)

Road salt on a car intended to be kept indefinitely. Corrosion protection is nearly free as a
line on a drawing and very expensive to retrofit. Every custom part gets these checked **at
design time**:

1. **No bare 4130, anywhere.** It rusts fast. Specify the coating on the drawing — powder coat,
   e-coat, zinc plate, or paint over epoxy primer. Powder coat is usually the best value from an
   outsourced vendor and many will do it in the same order as the cutting.
2. **Isolate galvanic pairs.** Aluminium against stainless is the common offender on a car like
   this — it appears wherever you bolt a stainless fastener into an aluminium bracket. Use an
   isolating washer, a coating, or match the materials.
3. **Design drain paths into every enclosed section.** A tube, a splitter box or an undertray
   without a drain is a salt reservoir that you cannot inspect. Put a hole at the low point.
4. **Sealed tube assemblies** — if a 4130 tube link is welded closed at both ends, purge and seal
   it, or leave a drain. Internal rust in a suspension link is invisible until it isn't.
5. **Fasteners:** stainless resists corrosion but is *weaker than grade 5* — never substitute it
   into a structural joint for corrosion reasons. Use a coated grade 8 and re-coat as needed.
6. **Design for re-coating.** Assume every part comes off eventually. Blind pockets that trap
   salt and can't be cleaned are a design defect here even though they'd be fine in Arizona.

Relaxes considerably if the car turns out to be summer-only and stored over winter (Q-08).
