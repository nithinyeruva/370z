# Wheels & Tires

Off-the-shelf, per requirements. But the *choice* has more downstream consequence than anything
else on the car, so it deserves real thought.

## The tire is the whole car

Every number in `../06-analysis/load-cases.md` scales with tire grip. Every suspension decision
is in service of the contact patch. Tires are the largest single performance variable and the
largest recurring cost.

**200TW is the right class** for a dual-purpose car: dramatically better than a street tire, road
legal, wet-capable enough to drive home, and the class where all the development money goes.

**Budget honestly:** a set of 200TW tires is $1,000–1,400 and lasts 2–5 track days plus street
miles. Over two years that's a real $3,000–6,000. This is the line item people forget, and it
dwarfs most of the parts on the mod list.

## Sizing

Wider is not automatically faster. Constraints:

- **Fender clearance** at full lock and full compression, at the *new* ride height — not stock
- **Offset drives scrub radius**, which changes steering feel and kickback. Big offset changes
  are a handling change, not just a fitment change.
- **Track width change alters lateral load transfer** (`ΔW = m·a·h/t`) — wider track reduces
  transfer, which is good, but it also changes the front/rear balance if you only widen one end
- **Unsprung and rotating mass**: a lighter wheel improves damper response and acceleration more
  than its mass suggests, because rotating inertia counts roughly twice

**Typical Z34 track fitment** to verify against the actual car: 18×9.5 +22 front, 18×10.5 +22
rear, running 265/35-18 and 285/35-18. **18" over 19"** — more sidewall, cheaper tires, wider
selection, lighter, and the extra sidewall protects the wheel from kerbs.

## Wheel selection criteria

1. **Load rating** ≥ your LC-6 corner load with margin. Non-negotiable. Many attractive wheels
   are not rated for a 3,200 lb car being driven hard.
2. **Weight** — target under 22 lb for an 18×9.5 in a flow-formed wheel
3. **Construction** — flow-formed/rotary-forged is the value sweet spot; fully forged is lighter
   and much more expensive; cast is heavier and more brittle
4. **Two sets eventually** — street and track. Saves you mounting costs and lets you run a more
   aggressive track alignment without destroying street tires.

## Data to collect

- **Tire pressures hot and cold, every session.** Hot pressure target is what matters; cold is
  just the means. Around 34–36 psi hot is a common 200TW starting window — find yours.
- **Tire temperatures across the tread** with a pyrometer, immediately off track. Inner/middle/
  outer. This single measurement drives camber, pressure and spring decisions, and it's the
  evidence base for the custom control arms.
- **Wear pattern photos** every few sessions → `08-media/photos/detail`, tagged `tire-wear`

Log all of it into `09-data/tire-temps/`.
