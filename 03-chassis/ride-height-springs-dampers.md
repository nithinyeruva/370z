# Ride Height, Springs, Dampers

## The governing principle

**Buy adjustability, not stiffness.** For a car that has to be both a track car and a road car,
a double-adjustable damper (separate compression and rebound) at a moderate spring rate is worth
far more than a stiff single-adjustable one. You can soften a car with adjustment; you cannot
soften a spring.

Second principle: **stiffness is a mechanical-grip tax you pay to control aero platform.** Until
Phase 4 puts real downforce on the car, there's no aero platform to control, so there's no reason
to be stiff. Spring rate should *increase* as aero arrives, not before.

## Ride height

The requirement floor is R-12: ≥ 3.0 in at the lowest point. This is not a stylistic constraint —
it's what lets the car use a driveway, a gas station apron, and a track's paddock entry without
destroying a splitter.

**Lowering has a cost most people don't account for:** roll centres drop faster than the CG,
which increases the roll moment arm. A lowered car on stock geometry rolls *more* per g and gets
worse camber gain. Below roughly 1.0–1.5 in of drop on this platform, roll-centre correction
stops being optional. Budget the correction into the lowering decision rather than treating it
as a later upgrade.

Target: **1.0–1.5 in below stock**, with roll-centre correction, rather than 2+ in without.

## Spring rate — first estimate

Rate selection needs measured motion ratios and corner weights, so this is a placeholder method,
not an answer.

Ride frequency is the useful currency because it normalises out weight:

```
f = (1 / 2π) · √(k_wheel / m_corner)
```

| Application | Front ride freq. | Rear ride freq. |
|---|---|---|
| Road car | 1.0–1.5 Hz | +0.1–0.2 Hz over front |
| Fast road / occasional track | 1.5–2.0 Hz | +0.1–0.2 Hz |
| **This car (target)** | **2.0–2.4 Hz** | **2.2–2.6 Hz** |
| Downforce track car | 2.5–3.5 Hz | 2.7–3.7 Hz |
| Aero-heavy | 3.5–5.0+ Hz | — |

Rear slightly higher than front is the conventional starting point for a rear-drive car — it
helps the car settle after a bump rather than pitching.

**Wheel rate ≠ spring rate.** `k_wheel = k_spring · MR²` where MR is the motion ratio
(wheel travel per unit damper travel). Motion ratio must be *measured* — published figures are
frequently wrong and it's squared in the equation, so a 5 % error in MR is a 10 % error in wheel
rate.

## Dampers

**Shortlist criteria, in priority order:**

1. **Rebuildable and revalvable** — this is the one that matters over a decade of ownership.
   A non-rebuildable coilover is a consumable.
2. Double adjustable (compression + rebound) as separate knobs
3. Separate ride-height and preload adjustment (so you can corner-balance without changing rate)
4. Available spring rates and lengths so you can re-rate later
5. Sensible dust/debris protection — this car sees rain and road salt

Category, not brand-specific: Fortune Auto 500/510, KW V3/Clubsport, Ohlins Road & Track, MCS,
JRZ, Penske. Cost climbs steeply; the practical sweet spot for a dual-purpose car sits in the
$2,500–3,500 band.

**Don't buy dampers before Phase 1 baseline data.** Damper selection made on forum consensus
rather than measured corner weights and motion ratios is the most commonly wasted money in this
category.

## Anti-roll bars

Adjustable bars are the cheapest way to move handling balance and the first thing to reach for
at the track. A stiff bar with softer springs often gives better mechanical grip than the
reverse, because springs control single-wheel bump too and bars don't.

Custom bar design is a viable later project: the bar rate for a solid bar is
`k = πGd⁴ / 32L_eff` — very sensitive to diameter (4th power), so small diameter changes move
rate a lot. Blade-adjustable bars are an excellent Phase 3/4 custom part: high visual and
engineering interest, moderate difficulty, non-catastrophic failure mode.

## Alignment starting point

To be refined with tire temperature data, but as an opening position for a 200TW track setup:

| Parameter | Front | Rear |
|---|---|---|
| Camber | −3.0 to −3.5° | −2.0 to −2.5° |
| Toe | 0 to 1/16" out total | 1/16 to 1/8" in total |
| Caster | Max available, matched side to side | — |

**Then let the pyrometer decide.** Measure across the tread — inner, middle, outer — immediately
after a session. If the outer edge is hotter than the inner by more than ~15 °F, you need more
negative camber. That measurement is the entire justification for building custom camber arms,
and it's the number to put in the portfolio writeup.
