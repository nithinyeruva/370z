# Active Louver / Wheel-Arch Pressure Control — `Z34-AER-008`

The most technically interesting idea in the project, the highest risk, and the one most likely
to become the centrepiece of a portfolio. Phase 4+.

> **Status changed 2026-07-26 — EDR-010.** Q-03 (no class competition) **removed the ban risk
> entirely**; this is no longer rules-gated. But Q-05 (short, slow home track) **removed most of
> the performance case.** The system is retained and *reclassified*: it is justified by the
> mechatronics, CAN reverse-engineering, CFD and on-car measurement work, **not by lap time.**
> The CFD kill-gate moves from 30 lb at 100 mph to **30 lb at 65 mph** — see below. Say this
> plainly in any portfolio writeup; a project honestly framed as a development exercise is more
> credible than one that overclaims lap time it cannot demonstrate.

## The physics you're exploiting

The wheel arch is a high-pressure region. Air is forced into it by the rotating wheel and by flow
around the bodywork, and that pressure pushes *up* on the underside of the fender — front lift.
It also chokes the air trying to get out of the radiator and brake ducts, which is why cooling
flow and lift are the same problem.

**Venting the arch does three things simultaneously:**

1. Relieves pressure under the fender → **reduces front lift** (equivalently, adds effective
   front downforce)
2. Unchokes the radiator and brake duct exit path → **improves cooling**
3. Changes the pressure field around the front wheel → alters drag, sometimes favourably

A *fixed* vent gives you all three permanently, including on the straight where you'd rather
have low drag, and in the wet where you'd rather not spray water. An *active* vent lets you
schedule the tradeoff: closed for low drag on the straight, open for downforce and cooling in
the corners and under braking.

That's the thesis. It's sound. The question is whether the achievable delta is large enough to
be worth the mechanism — which is exactly what the project should try to answer, and the answer
is publishable either way.

## System architecture

```
   SENSORS                CONTROLLER              ACTUATORS
   ───────                ──────────              ─────────
   Vehicle speed  ─┐
   Steering angle ─┤
   Lateral accel  ─┼──►  MCU (Teensy 4.1     ──►  Servo / linear actuator
   Yaw rate       ─┤      or STM32) +CAN          per louver bank (L/R)
   Brake pressure ─┤      + state machine
   Coolant temp   ─┤      + failsafe timer   ◄──  Position feedback
   Oil temp       ─┤
   Arch ΔP        ─┘                              Spring return to failsafe
```

**Signal sourcing:** the Z34's VDC/ABS module already computes yaw rate, lateral acceleration,
steering angle and individual wheel speeds, and broadcasts much of it on CAN. Reading the
factory bus with an MCP2515/TJA1050 transceiver is far better than adding your own sensors —
fewer parts, factory-quality signals, and it's a genuinely interesting reverse-engineering
sub-project. Reverse-engineering the Z34 CAN IDs is itself a great writeup (`07-research/`).

**Do not transmit on the factory bus.** Read only. A stray frame on a chassis bus can do
unpleasant things to ABS and stability control.

## Control strategy

Start simple. A lookup-table state machine beats a clever controller you can't debug at a track
day:

| State | Trigger | Louver position |
|---|---|---|
| **Cruise** | speed > 40 mph, \|steer\| < 10°, brake off, temps OK | **Closed** — minimum drag |
| **Braking** | brake pressure > threshold | **Open** — max front downforce + brake cooling |
| **Cornering** | \|lateral accel\| > 0.4 g | **Open** — front grip |
| **Thermal** | coolant > X or oil > Y | **Open**, overrides everything |
| **Low speed** | speed < 25 mph | **Open** — no drag penalty, helps cooling in the pits |
| **Fault** | any sensor timeout, power loss | **Open** (failsafe) |

**Failsafe is open, and it should be mechanical.** A spring that returns the louver to open when
power is lost means the worst-case electrical failure leaves you with a car that cools well and
has slightly more drag. The alternative failure — stuck closed — could cook the engine. Design
the spring so it overcomes the actuator, not the other way round.

**Add hysteresis and rate limiting.** A louver that chatters open/closed at the threshold will
destroy itself and be maddening to drive behind. Minimum dwell time in each state, minimum
2–3 % deadband, and a slew-rate limit on the actuator command.

## Actuator selection

| Option | Pros | Cons |
|---|---|---|
| **OEM grille-shutter actuator** (salvage, Ford/GM/Chrysler) | Automotive-grade, sealed, cheap, designed for exactly this duty cycle and environment, has position feedback | Slow (~1–2 s full travel), limited torque, need to reverse-engineer the control interface |
| **Industrial/robotics servo** (high-torque digital) | Fast, easy PWM control, well documented | Not automotive-rated for temp/vibration/water; needs its own protection |
| **Linear actuator w/ potentiometer feedback** | Strong, positive positioning, easy to mount | Slow, heavy, bulky |
| **Pneumatic** (small compressor + solenoid) | Very fast, high force, elegant | Whole extra subsystem: compressor, tank, lines, water in the air |

**Recommendation: start with the OEM grille-shutter actuator.** It's the boring correct answer —
someone already solved the environmental engineering. If speed proves inadequate (measure it),
move to servo.

## Development sequence

1. **CFD first.** Model closed vs. open at 60/100/130 mph. Extract the front-lift delta and the
   drag delta. **Gate: if the downforce delta at 65 mph is under ~30 lb, stop and build a fixed
   vent instead.**

   > ⚠️ **The gate was wrong as originally written, and this is the correction.** It used to read
   > "under ~30 lb" with the implied evaluation at 100 mph. Downforce scales with v², so 30 lb at
   > 100 mph is `30 × (65/100)² =` **12.7 lb at 65 mph** — 0.4 % of vehicle weight, which is
   > nothing. A gate a useless mechanism can pass is not a gate. Evaluated at the speed the car
   > actually corners (`../06-analysis/load-cases.md` §1.1), the bar is roughly **2.4× harder**,
   > and this system may well fail it. That is the correct outcome, and the negative result is
   > publishable — arguably more publishable than a marginal pass.
2. **Static pressure mapping on the real car.** Tap the arch with pressure sensors, drive, log.
   Verify CFD directionally before trusting it.
3. **Bench prototype.** Print the louver mechanism, run it on the bench for 10,000 cycles.
   Mechanisms fail from cycles, not from load. Find that out on a bench, not at 130 mph.
4. **Passive fixed-vent version on car.** Prove the aerodynamic benefit exists in the simplest
   possible form, with data.
5. **Add actuation.** Open-loop, manual switch first — driver-commanded.
6. **Add the automatic control loop.** Log everything.
7. **A/B test on track.** Same day, same tires, same fuel load, alternating sessions.

**Steps 1 and 4 are the ones that will be tempting to skip and the ones that determine whether
this is engineering or a gadget.** Step 4 in particular — proving the passive benefit before
adding the mechanism — is the difference between "I built active aero" and "I measured a 41 lb
front lift reduction and then built a mechanism to schedule it."

## Risk register

| Risk | Severity | Mitigation |
|---|---|---|
| Louver departs at speed | **High** | Redundant retention, tether, mechanical stops, cycle testing |
| Fails closed, engine overheats | High | Spring-return-to-open failsafe, thermal override, warning light |
| Aero benefit too small to measure | Medium | Gate at step 1 with CFD; kill it early and write that up |
| ~~Banned in competition~~ | — | ✅ **Retired 2026-07-26.** Q-03: no class competition. Keep the 15-minute removability anyway — it is good for A/B testing. |
| Aero delta too small at home-track speed | **High** | The real risk now. Gate at 65 mph per step 1, not 100. Fixed vent for cooling remains worthwhile regardless — that case is thermal, not aerodynamic. |
| Mechanism fouls with debris/water | Medium | Seal, drain paths, generous clearances, wide-open-tolerant geometry |
| Complexity eats the whole budget | Medium | Hard cap the spend; it's a Phase 4 nice-to-have, not a requirement |

## Prior art to research (`07-research/`)

Production active grille shutters (widespread since ~2011 for fuel economy), the active aero on
various hypercars, and — most relevant — the fender venting and louvering used in GT3/GT4 and
Time Attack cars, which is almost universally *passive*. That last observation is worth taking
seriously: professional teams with real budgets vent arches but generally don't actuate them.
Understanding why is the most valuable research you can do before committing to this.
