# Control Arms — Design Notes

Detailed design lives in the per-part PDRs. This is the shared engineering context.

## Material selection

| Material | Sy (MPa) | Su (MPa) | ρ (g/cm³) | Weldable | Verdict for this project |
|---|---|---|---|---|---|
| **4130 chromoly, normalized** | ~460 | ~670 | 7.85 | Yes (TIG) | **Default choice.** True endurance limit, forgiving, cheap, well-documented, repairable. |
| 1026 DOM mild steel | ~350 | ~485 | 7.85 | Very | Cheaper, heavier, entirely adequate. Underrated. |
| 6061-T6 | 276 | 310 | 2.70 | Yes, but loses temper at the weld | Fine for brackets, poor for a link — weld HAZ drops it to ~T4 properties unless re-heat-treated, which you can't do |
| 7075-T6 | 503 | 572 | 2.81 | **No** | Billet-only. Strong, but notch-sensitive, poor corrosion resistance, and no endurance limit. |
| 4340 | ~700+ | ~1000+ | 7.85 | Yes, fussy | Overkill unless there's a packaging reason to be small |

**Recommendation: 4130 tube with machined threaded inserts, TIG welded, for every link.**

The reasoning, which is the important part: **aluminium alloys have no true fatigue endurance
limit.** They accumulate damage at any stress amplitude and will eventually fail — the S-N curve
never flattens. Steel does flatten, so a steel part designed below its endurance limit lasts
indefinitely. On a part you designed yourself, with no fatigue test program, no NDT, and a
failure mode that puts the car into a wall, that distinction is decisive. This is also why
production cars use steel arms and why a shiny billet 7075 arm from an unknown source is a
*worse* part than a plain steel tube one from a known one.

Corollary: the weight saving people chase with aluminium arms is small in absolute terms — a few
pounds of unsprung mass per corner — and it's the wrong place to spend risk budget. Save weight
in the interior, where failure costs nothing.

## Rod ends and spherical bearings

- Size on the manufacturer's **static radial load rating** with SF 1.5 against the LC-6 kerb case
- Use **studded/high-misalignment** ends where the link swings through significant angle
- Never load a rod end in bending. If the FBD shows bending at the joint, the geometry is wrong
- Use **left/right thread pairs** so length adjusts without disconnecting the link — a huge
  quality-of-life win at the track, and it costs nothing at design time
- **Thread engagement minimum: 1.5× thread diameter.** Design the jam nut position so
  under-engagement is physically visible. Under-engaged rod ends are a classic failure.
- Use a safety washer / retention washer on the ball so a failed ball can't release the joint
- Brands with published ratings: Aurora, FK, QA1. Buy from a distributor, not a marketplace.

## Tube sizing

For a two-force member, the governing check is usually **buckling in compression**, not tension.
Euler critical load: `P_cr = π²EI / (KL)²` with `K ≈ 1.0` for pin-pin (which spherical ends
approximate well). Check both:

1. Tensile yield: `σ = P/A ≤ Sy / 1.5`
2. Buckling: `P ≤ P_cr / 2.0` (buckling gets the bigger factor — it's a sudden failure with no
   warning, unlike yield)

Thin-wall large-diameter tube beats thick-wall small-diameter for the same mass, up to the point
where local wall crippling takes over. Keep D/t under about 50 for steel.

## Manufacturing route (given: no welding yet, subtractive outsourced)

**Phase 3, pre-welding:**
- Bolt-together designs: machined billet ends with a clamping or through-bolted joint to a tube
- Or: fully machined from bar stock (simple links only — the material waste is significant)
- Or: send the tube and the machined inserts to a local fabricator for the welding only

**Post-welding-capability:** design a **weld fixture** for every link — a simple plate with
locating bosses that holds both ends at the correct length and clocking. Print the fixture, then
have it laser-cut in steel. Fixtures are the difference between a repeatable part and a
one-off, and they're an ideal early use of the 3D printer.

## FEA guidance

- Model the joints as they actually are: pin/spherical constraints, not encastre. An encastre
  constraint invents stiffness that doesn't exist and hides the real stress.
- Mesh refinement at every fillet and every weld toe — those are where cracks start
- Run every load case, not just the biggest one — LC-4 usually writes the fatigue life
- **Hand-calculate first, then FEA.** If they disagree by more than ~20 %, find out why before
  believing either. FEA is for confirming and refining, not for discovering.
- Report the mesh, element type, constraints and material model in the PDR. An FEA plot without
  its boundary conditions stated is decoration, not analysis.
