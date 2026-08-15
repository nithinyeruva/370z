# Cooling — The Actual Priority

If only one thing gets done to this powertrain, it's this. The VQ37VHR's limiting factor on
track is heat rejection, not power, and heat is cheap to fix relative to everything else on the
list. Cooling work also carries across every powertrain branch — nothing here is wasted if the
car is later swapped or boosted.

## The documented problem

- Oil temperatures of 270 °F+ are routinely reported on track, with extreme cases near 290 °F.
- Nissan added a **factory oil cooler from the 2012 model year**, which is a strong signal about
  the earlier cars. If buying a pre-2012 car, budget an oil cooler as mandatory, not optional.
- The **VVEL system is hydraulically actuated** and the engine has high lubrication demand, so hot
  thin oil isn't just a wear concern — it degrades the operation of the valvetrain mechanism.
- The **differential** is a documented session-length limiter: same short-nose R200 as the 350Z, in
  the same airflow-starved position. Sessions beyond ~20–30 minutes commonly require monitoring.
- Coolant temperature climbs on road courses, and upgraded radiators (triple-pass designs) have
  been shown to help meaningfully.

## The package

| Item | Est. cost | Priority | Target effect |
|---|---|---|---|
| **Oil cooler + thermostatic sandwich plate** | $500–800 | 1 | −30 to −50 °F oil |
| **Baffled oil pan or Accusump** | $500–1,200 | 1 | Prevents oil starvation in long corners — this is the failure that ends engines, and it's a *pressure* problem not a temperature one |
| **Upgraded radiator** | $600–900 | 2 | −20 to −30 °F coolant |
| **Differential cooler** or finned cover + ducting | $400–900 | 2 | Session length |
| **Ducting and shrouding** | Custom, ~$100 mat'l | 2 | Multiplier on everything above |
| **Hood venting** | $400–900 | 3 | Underhood temp, and reduces front lift |
| **Transmission cooler** | $300–600 | 4 | Only if data says so |

**The thermostatic plate matters.** An unthermostatted oil cooler makes the car worse on the
street and in cold weather — the oil never reaches operating temperature, which causes its own
wear and condensation problems. Spend the extra $80.

## The part everyone skips: ducting

A cooler that air doesn't flow through is a heavy decoration. Air takes the path of least
resistance and will happily go around your cooler rather than through it. **Shrouding and sealing
routinely doubles the effectiveness of the same core.**

This is where the custom work is, it suits printing plus sheet metal, and it's directly
measurable:

- Seal the radiator to the core support so no air bypasses it
- Duct the oil cooler with a dedicated inlet and a defined exit path
- Give hot air somewhere to go — a cooler with no exit path builds back-pressure and stalls flow
- Duct air to the differential; it currently sits in dead air

Sequence: **baseline data → seal and duct what's there → measure again → only then buy more core
area.** Half the time the sealing alone solves it, and you'll have the data to prove it, which is
a better story than "I bought a bigger radiator."

## Instrumentation — do this in Phase 1

You cannot fix what you don't measure, and you can't prove your ducting worked without a
baseline:

- Oil temperature — sandwich plate or pan sensor
- Oil **pressure** — the one that warns you of the failure that actually kills the engine
- Coolant temperature — real sensor, not the factory gauge, which is heavily damped and
  effectively lies to you
- Differential temperature — cover-mounted sensor
- Intake air temperature
- Log all of it to `09-data/thermal/`, then `python3 tools/make_charts.py thermal`

Targets are R-06 (oil < 250 °F), R-07 (coolant < 215 °F), R-08 (diff < 250 °F).

## Sources

- [MotoIQ — 370Z engine & diff oil temps](https://motoiq.com/nissan-370z-bad-news-buzz-high-engine-diff-oil-temps-the-300-oil-change-engine-clatter-and-more-hype-or-reality/4/)
- [MotoIQ — CSF triple-pass radiator testing on Project 370Z](https://motoiq.com/project-370z-heated-battle-testing-the-csf-triple-pass-radiator/3/)
- [Grassroots Motorsports — Tech Tips: Nissan 370Z](https://grassrootsmotorsports.com/articles/tech-tips-nissan-370z/)
