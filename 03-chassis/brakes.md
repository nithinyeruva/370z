# Brakes

**Buy the friction and the calipers. Build the cooling.** Off-the-shelf brake hardware is mature,
cheap relative to development cost, and safety-critical in the most direct way. Cooling ducting
is unsolved for any specific car, is non-safety-critical, and is a perfect early custom part.

## Get the Sport package car (Q-02)

The Sport package brings Akebono 4-piston front / 2-piston rear calipers with larger rotors. This
is a substantially better starting point than the base brakes and retrofitting it later costs
more than the price difference between the two cars. Treat it as a hard filter when buying.

## Order of operations — do not skip steps

Most people who think they need a big brake kit actually need better fluid and pads. Work down
this list in order and stop when the problem is solved:

1. **High-temperature brake fluid.** A dry boiling point above ~600 °F. Fluid boil is the most
   common "brake failure" on a first track day, and it presents as a pedal that goes to the
   floor. Flush annually and after every hot event. **$25.** Do this before anything else.
2. **Track pads.** The single biggest change in braking performance you can buy. Pick by
   *operating temperature window*, not by peak μ: a pad that needs 400 °F to work is dangerous
   on the street. For a dual-purpose car, an endurance-type pad that works cold is the right
   choice even though it gives up ultimate bite.
3. **Stainless braided lines.** Firms up the pedal, removes hose expansion. **$120.**
4. **Ducting.** See below. This is where the custom work is.
5. **Two-piece rotors.** Lower unsprung and rotating mass, better thermal management, replaceable
   ring. Meaningful and worth doing.
6. **Big brake kit.** Usually *last* and usually unnecessary. A BBK does not increase the grip
   available — the tire sets that. It increases thermal capacity and changes pedal feel. If
   steps 1–5 solved the fade, you don't need it.

**Note on pedal feel:** changing caliper piston area without changing the master cylinder alters
the pedal ratio and can produce a long, soft pedal. Compute total piston area before and after
any caliper change. This is the most common way a BBK makes a car *worse*.

## Brake cooling — `Z34-BRK-001`, the first custom part

This is the ideal first project. It's non-safety-critical, its benefit is directly measurable
against Phase 1 baseline data, it suits FDM printing plus laser-cut brackets, and it produces a
before/after chart that's genuinely portfolio-worthy.

**System elements:**

1. **Inlet** in the front bumper or undertray, in a high-pressure region. Location matters more
   than size — an inlet in a low-pressure zone does nothing regardless of its area.
2. **Ducting** to the wheel well. 3" flexible high-temp hose is the standard. Minimise bends;
   every bend is pressure loss.
3. **Backing plate / deflector** that directs air into the **rotor vane inlet at the hub**, not
   at the outside face. This is the detail that separates ducting that works from ducting that
   looks right. A vented rotor is a centrifugal pump — feed it at the centre and it pulls air
   through itself. Blowing air at the rotor face accomplishes very little.
4. **Outlet path** — air has to leave. Fender venting helps here and doubles as front-lift
   reduction (see `../04-aero/`).

**Materials:** the backing plate sits in a hot zone. FDM PLA/PETG will not survive. Use nylon-CF,
PPS or high-temp resin for prototypes, then have the final part water-jet in aluminium or
stainless. Print the prototype to validate fitment and clearance through full steering lock and
full suspension travel — that's what printing is *for* here.

**Validation:** rotor temperature paint or thermal stickers, plus IR gun immediately after a
session, plus thermocouple in the duct if you get ambitious. Compare against Phase 1 baseline on
the same track, same ambient, same pads. Target: 15–25 % reduction in peak rotor temperature.

## Sizing check

Brake energy per stop: `E = ½ m (v₁² − v₂²)`. From 120 mph to 40 mph at 1,450 kg:
`½ × 1450 × (53.6² − 17.9²) = 1.85 MJ`, ~70 % of which goes into the front rotors.

At a typical track that's every 40–60 seconds for 20 minutes. The question isn't whether the
brakes can do one stop — it's whether they can shed that energy between stops. **Which is a
cooling problem, not a caliper problem.** That's the whole argument for putting ducting ahead of
a big brake kit.
