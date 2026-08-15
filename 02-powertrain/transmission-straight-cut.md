# Straight-Cut Gearbox — Pros, Cons, and Recommendation

Recommendation: **don't.** Reasoning below. Recorded as EDR-002.

---

## 0. First, an important disentangling

Three separate things get conflated in this conversation, and separating them is most of the
answer:

| Property | What it actually is | What it buys | What it costs |
|---|---|---|---|
| **Straight-cut (spur) gears** | Teeth parallel to the shaft axis | Efficiency, no thrust load, torque capacity | **Noise.** The famous whine. |
| **Dog engagement** | Blunt engagement dogs instead of synchro cones | Instant, clutchless, flat shifts | Harsh engagement, wear, skill required |
| **Sequential actuation** | Barrel/drum shift instead of an H-pattern | Fast, unmissable shifts, ergonomics | Very high cost |

**The whine you're picturing comes from straight-cut. The lap time comes from dog engagement.**
They are independent choices. You can have a straight-cut synchro box (loud, no faster to shift)
or a helical dog box (quiet-ish, shifts instantly). If what you want is fast shifts, straight-cut
gears are not the feature you're shopping for — and they're the one that ruins the street car.

---

## 1. Pros of straight-cut gears

**Efficiency.** Helical teeth generate an axial thrust component proportional to tan(helix
angle). That thrust has to be reacted by tapered roller or thrust bearings, and reacting it costs
power. Eliminating it recovers roughly **1–3 % of driveline loss**. On ~300 whp that's on the
order of 3–9 whp. Real, but small.

**No thrust load on bearings.** Simpler, lighter bearing arrangements; less case deflection;
the shafts stay where they're supposed to under load. This matters a lot at 800+ hp and very
little at 300.

**Torque capacity per unit face width.** A spur tooth carries load across its full face
immediately. For the same width and material, a spur gear generally handles more torque than
a helical one before tooth-root bending failure. This is why very high-power applications go
spur — the gearbox physically can't be made wide enough otherwise.

**Tolerance of deflection.** Under extreme load, shafts bend and cases flex. Spur teeth
degrade more gracefully in misalignment than helical ones.

**Cheaper to cut, per gear.** Simpler machining, simpler grinding.

## 2. Cons of straight-cut gears

**Noise — and this is the disqualifying one for your requirements.** With helical teeth, contact
begins at one end of the tooth and sweeps across, so load transfer between tooth pairs is
gradual. With spur teeth, an entire tooth face engages essentially at once, which is a step
excitation at tooth-mesh frequency. That's the whine. It is not a "character" you tune out; it is
inherent to the tooth form, it's present at every speed in every gear, and it comes straight
through the tunnel into the cabin. On a car with the sound deadening removed — which yours will
be — it is genuinely fatiguing on a two-hour highway drive. This directly contradicts the stated
"still want it somewhat comfortable" requirement.

**Cost.** A quality straight-cut gearset for a strong box is roughly **$4,000–8,000** installed;
a full dog box or sequential conversion is **$8,000–18,000+**. That is 20–70 % of the entire
stated first-phase budget for a change worth single-digit horsepower.

**No lap time by itself.** Straight-cut synchro gears do not shift faster than helical synchro
gears. The efficiency gain is within the noise of a dyno pull. You would be paying thousands of
dollars and all your NVH margin for something you cannot measure at the timing beam.

**Service life and rebuild cadence.** Race gearsets are designed for a rebuild interval, not for
100,000 street miles. Add a maintenance obligation you don't currently have.

**If paired with dogs (which is the only version that's actually faster):** engagement is harsh,
low-speed drivability is poor, reverse and 1st become an event in a parking lot, and mis-shifts
break expensive things. Dog boxes are wonderful on a car that gets trailered and unpleasant on
a car that gets driven to work.

---

## 3. Why the factory box doesn't need replacing anyway

The Z34's 6-speed (the CD00A, part of the same family as the 350Z's CD009) is unusually strong
for a production unit — strong enough that the American hot-rod world routinely adapts *it* into
other cars behind V8s, which is why every 370Z LS swap kit on the market is built around keeping
the factory transmission. That's the market's verdict on its torque capacity, and it's the same
transmission that would survive any of the power branches in `powertrain-strategy.md`.

You already own the strong gearbox. The upgrade you're contemplating is a lateral move that
trades comfort for noise.

---

## 4. What to spend the money on instead

Ranked by lap-time-per-dollar within the driveline:

1. **Differential cooling** ($400–900). The diff is a documented session-length limiter on this
   platform. This is a real constraint being hit, unlike gear noise.
2. **Transmission fluid, correct spec** ($60). Genuinely affects shift feel hot. Do this first,
   it's free by comparison.
3. **Short-throw shifter + solid bushings** ($250–500). Most of the "race gearbox feel" people
   actually want is shifter *linkage* feel, not gear tooth form. This is the cheap 80 % of the
   sensation you're after.
4. **Clutch and lightweight flywheel** ($900–1,800). A lighter flywheel changes throttle response
   and blip behaviour more noticeably than anything a gearset does. Note the tradeoff: lighter
   flywheel = more low-speed stall sensitivity on the street.
5. **Final drive ratio change** ($700–1,500) — *only if the data says so.* Log a session first,
   look at where you're topping out and what gear the slow corners land in. Changing final drive
   on a hunch is how people end up bouncing off the limiter on the back straight.
6. **Driveshaft** — only if power grows substantially.

## 5. When to revisit this

Reopen EDR-002 if **all three** become true:

- The car becomes competition-only or trailered, so the comfort requirement is dropped
- Power exceeds roughly 550–600 whp sustained, approaching the factory box's practical ceiling
- Shift time is demonstrated by logged data to be a meaningful fraction of lap time

Until then, this is a want dressed as an upgrade — which is fine, but it should be spent
knowingly, and it should be spent after the car is fast.

---

## Appendix — what the factory box actually is

The Z34 unit is a **CD00A**, the later designation in the same family as the 350Z's **CD009**
(CD009 covers roughly mid-2004–2006 units; CD00A from 2006 on). The Z34 version uses a
three-piece synchro design on 1st–4th and a hydraulic concentric release bearing, and is
generally described as the strongest variant of the family — it doesn't carry the synchro
problems of the earlier boxes.

Two practical consequences:

- **Interface differences from the Z33.** The Z34 uses an internal concentric slave cylinder
  with no clutch fork, unlike the Z33. This matters for clutch selection and for any swap
  planning, and the CSC is a known service item (see `../01-vehicle/buying-guide.md`).
- **Dog gearsets exist for this case** (close-ratio dog-engagement gearsets are sold for the
  CD001/CD008/CD009/CD00A family). So the option is real and available — the argument against it
  is the requirements conflict laid out above, not availability.

### Sources

- [JDM Distro — Nissan 350Z/370Z Z33/Z34 HR CD009/CD00A gearbox](https://jdmdistro.com/products/nissan-350z-370z-z33-z34-hr-cd009-gearbox-5)
- [VAZ Auto Solutions — CD009 transmission, 350Z/370Z/G35/G37 fitment](https://vazautosolutions.com/cd009-manual-transmission-for-sale/)
- [Speedtek — close-ratio dog gearset for CD001/CD008/CD009/CD00A](https://speedtekautoracing.com/products/6-speed-nissan-350z-370z-z33-z34-close-ratio-dog-engagement-gearset-dogbox-cd001-cd008-cd009-cd00a-jk40)
- [Collins Performance Technologies — CD009 swap kits](https://collinsperformancetechnologies.com/collections/ls)
