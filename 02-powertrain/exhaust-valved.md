# Valved Exhaust — `Z34-EXH-001`

An excellent early custom project: it directly resolves the loud-vs-comfortable requirement
conflict, it's mechanically simple, the failure mode is benign, and it produces a satisfying
demo. Phase 3.

## Why this is the right answer to the noise problem

The requirements pull in two directions — a track exhaust wants minimum restriction, a street
car wants to not be exhausting to drive and to stay under local noise ordinances, and many
tracks enforce their own sound limits (commonly 92–103 dB, with some strict venues at 92 dB
drive-by). A valve resolves all three: quiet when you need it, open when you don't.

**This is also the strongest legal position.** The valve lets the car meet a static noise test in
closed position. Note the distinction: **exhaust noise limits and emissions law are separate
issues.** A valve helps with noise; it does nothing for emissions. Catalytic converters must stay
regardless (L-03) — removing them is a federal tampering issue independent of any state
inspection.

## ⚠️ Michigan changes the architecture — read this first

**A bypass valve is off the table.** MCL 257.707 is reported to prohibit operating a vehicle
"equipped with a cutout, bypass, amplifier, or a similar device." The prohibition appears to
attach to the *device*, not to the measured output — so "but it's quiet in closed mode" is not
obviously a defence. See EDR-005 (rejected) and EDR-006.

**Caveat, and it matters:** this comes from secondary summaries. I could not load the statute
text directly and I am not a lawyer. Read MCL 257.707 and 257.707c yourself, or ask someone who
does this professionally, before committing metal. Tracked as **Q-10**.

> ### Q-10 answered 2026-07-26 — and the reasoning above is no longer load-bearing
>
> Nithin: *"not too worried about this, ignore it since it is not a safety concern... keep it an
> active issue but don't keep it involved for any design directions."*
>
> Correct call, and worth being explicit about why: this part is Phase 3, which per EDR-008 is
> years out, and the architecture was being decided on a statute reading I could not verify.
>
> **The recommendation does not change, because the venue rules get there independently** (Q-05):
>
> | Venue | Exhaust rule | Effect on a bypass valve |
> |---|---|---|
> | Waterford Hills | <75 dB at property line; **visible muffler mandatory; open exhaust not allowed** 🟡 | Fails on its face |
> | M1 Concourse | No city dB limit; **street-legal exhaust required**, venue self-manages 🟡 | Fails or is at best contested |
>
> So: **design the dual-muffled path**, because your home track requires it whatever Michigan's
> legislature meant. Resolve Q-10 before cutting metal, not before drawing. **Q-10 priority
> dropped to Low; it blocks nothing.** See EDR-006 amendment.

**Concrete design target from Michigan law:** ~80 dB at 50 ft for passenger vehicles, and
**95 dBA measured 20 in from the tailpipe under stationary run-up.** Design the quiet state to
sit comfortably under 95 dBA with margin — meters and operators vary.

## Architecture options

| Approach | Description | Verdict |
|---|---|---|
| ~~Bypass valve~~ | Valve opens a path around the muffler | ❌ **Rejected** — appears to be prohibited in Michigan |
| **Dual muffled path** | Valve selects between a quiet restrictive muffler and a louder free-flowing one. **Exhaust always passes through a noise-dissipative device in both states.** | ✅ **Recommended.** No path bypasses a muffler, so the statute language doesn't bite. Costs some delta and adds a second muffler. |
| In-line restrictor valve | Butterfly in the main pipe, downstream of a muffler | Legal and simple, but the delta between states is small and a partially-closed butterfly is a turbulence source |

**Go with the dual muffled path.** Failsafe closed: on power loss you get the quiet path, which
is the safe state legally and socially. Realistic delta is smaller than a bypass would give —
maybe 5–9 dB rather than 8–12 — which is the price of the legal position.

## Design elements

**Valve body.** 2.5–3" butterfly. Buy the valve itself — vacuum or electric, they're a solved
$150–250 commodity item and a DIY butterfly with a leaky shaft seal is not worth the time. Design
the *housing and integration* around it.

**Actuation.** Electric (motor + worm drive) or vacuum (solenoid + actuator diaphragm). Electric
is easier on a modern car since there's no strong manifold vacuum source you want to tap.

**Control.** This is where the interesting work is:

- Manual switch — always available, always the fallback. Build this first.
- Automatic: open above N rpm, or above M% throttle, or on a mode button
- Read rpm and throttle position from the OBD-II port or from the CAN bus — same infrastructure
  as the louver controller, so build one CAN reader board that serves both projects
- **A "valet"/quiet lockout** that keeps it closed regardless — genuinely useful at 6 am
- Log valve state alongside sound level measurements for the writeup

**Failsafe:** default to the **quiet path** on power loss. Quiet is the safe state legally and socially.

## Measurement plan

Buy or borrow a sound level meter and measure properly rather than by ear:

- **Static test, SAE J1169-style:** meter at 20 in from the tip, 45° off axis, engine at ~3/4 of
  max rpm. This is what most tracks and many police departments actually use.
- **Drive-by, SAE J1492-style:** meter at 50 ft, wide open throttle past the mic.
- Measure both valve states, at several rpm points, and plot it. dB vs. rpm for open and closed
  is a great chart and it's the evidence that the design met its requirement.
- **Also measure interior dB at 70 mph cruise** — that's the number that decides whether the car
  is livable, and nobody measures it.

Target: quiet state comfortably under **95 dBA stationary at 20 in** (the Michigan figure) with
margin, and under whatever your home track enforces (Q-05). Expect a **5–9 dB delta** between
states with the dual-muffled architecture — less than a bypass would give, which is the cost of
staying inside the statute.

## Manufacturing route

1. Print a fitment mock-up of the valve housing and the bypass tee. Check clearance to the
   subframe, the diff, the heat shields, and the underbody at full suspension travel.
2. Model the flange plates → laser cut (SendCutSend or similar) in stainless.
3. Mandrel-bent tube sections purchased to size.
4. Welding: outsource in Phase 3, or do it yourself once welding capability arrives (M-02) — this
   is a good first "real" welding project since the failure mode is a leak, not a crash.
5. Controller: perfboard prototype → simple PCB (JLCPCB) once the logic is settled. This can be
   the same board as the louver controller with different firmware.

## Cost estimate

| Item | Est. |
|---|---|
| Butterfly valve + electric actuator | $180–260 |
| **Second muffler** (dual-path architecture) | $150–350 |
| Stainless tube, mandrel bends | $250–500 |
| Laser-cut flanges | $60–120 |
| Muffler / resonator | $150–400 |
| Welding (outsourced) | $200–500 |
| Controller electronics | $60–120 |
| Sound level meter | $60–150 |
| **Total** | **$1,310–2,650** |

Comparable to an off-the-shelf valved cat-back, but you'll have designed it, measured it, and
have a documented writeup — which is the point.
