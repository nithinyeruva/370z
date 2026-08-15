# Suspension Strategy

The Z34 runs a **double wishbone front** (upper A-arm, lower L-arm with a separate tension rod)
and a **multi-link rear**. It's good architecture — better than most of its competition — which
means the goal is *unlocking* it, not replacing it.

## What's actually wrong with it from the factory

1. **Not enough camber adjustment.** Factory adjustment tops out well short of what a 200TW tire
   wants on track. This is the #1 reason for custom arms and the easiest one to justify with data
   (tire pyrometer readings across the tread).
2. **No caster adjustment at all.** Caster is free steering feel and free camber-in-roll. The
   tension rod is the place to add it.
3. **Roll centres drop badly when lowered.** This is the one people miss. Lowering the car moves
   the front roll centre down faster than the CG, which *increases* the roll moment arm — so the
   car rolls more despite being lower, and camber gain gets worse. **Roll-centre correction
   (extended lower ball joints) is arguably a higher-value modification than adjustable camber
   arms**, and almost nobody does it first. Do it first.
4. **Bump steer** appears once ride height changes, because the tie rod is no longer parallel to
   its intended path. Needs measuring and correcting with spacers or a corrected tie-rod end.
5. **Rear toe changes under load.** Compliance in the rear links means the rear steers itself
   slightly under lateral and longitudinal load. The rear toe link is the highest-leverage,
   lowest-difficulty custom part in the entire project.

## Design order (easiest → hardest)

| Order | Part | Part no. | Why this position |
|---|---|---|---|
| 1 | **Rear toe link** | `Z34-SUS-001` | A pure two-force member — a tube with a joint at each end. The simplest possible suspension part. Learn the whole workflow (measure → load case → FEA → drawing → vendor → install → validate) on the part where the workflow matters more than the part. |
| 2 | **Rear camber arm** | `Z34-SUS-002` | Same architecture, higher load. |
| 3 | **Front tension rod** | `Z34-SUS-003` | Adds caster adjustment. Two-force member but carries the front longitudinal load — LC-2 governs, and it's a big number. |
| 4 | **Roll-centre correction ball joints** | `Z34-SUS-005` | Small part, huge effect, but safety-critical and needs precise geometry. Consider buying this one. |
| 5 | **Front upper control arm** | `Z34-SUS-004` | An A-arm is *not* a two-force member — it carries bending. Real FEA territory. |
| 6 | **Front lower arm / L-arm** | `Z34-SUS-006` | Highest load in the car, most complex geometry. Last, if ever. |

**Be honest about #4–6:** SPL, Voodoo13, Whiteline and others sell developed, tested versions of
all of these for the Z34 at prices that are competitive with what a one-off will cost you in
material and machining. The reason to make your own is that *you want to have designed a control
arm* — which is a completely legitimate reason for this project. Just don't confuse it with
economics, and don't let it push you into fitting a part you're not confident in.

**Suggested compromise:** buy the front lower arm and the ball joints. Design and make the rear
links and the tension rods. You'll have designed real suspension components, learned the full
process, and the parts that hold the front of the car up on a 1.4 g corner will be from someone
with a test program.

## Bushings vs. spherical — the comfort tradeoff, resolved per-joint

Spherical bearings kill compliance and hold alignment, but they transmit road noise directly
into the chassis and they wear, click, and need replacing. Rubber isolates but deflects. The
answer isn't global — it's per joint:

| Joint | Choice | Reason |
|---|---|---|
| Rear toe link, both ends | **Spherical** | Toe accuracy is worth more than the noise it makes; it's also a low-noise-path location |
| Rear camber arm | **Spherical** | Same |
| Front tension rod, inboard | **Poly or high-durometer rubber** | This joint sits directly in the fore-aft impact path. Spherical here is the single worst NVH offender on a street car. |
| Front UCA | Spherical outboard, poly inboard | Split the difference |
| Subframe mounts | **Keep rubber** | Solid subframe bushings transform road noise. Not worth it for a street car. |
| Differential mounts | Poly | Diff whine into the cabin is real but tolerable; the alignment benefit is worth it |

## Springs, dampers, ride height

See `ride-height-springs-dampers.md`. Summary: **buy adjustability, not stiffness.** A
double-adjustable damper at moderate spring rate gives you a car that works on both surfaces. A
very stiff single-adjustable setup gives you a car that's fast on smooth tracks and miserable
everywhere else.

## Before designing anything

`../06-analysis/load-cases.md` §4 lists the sequence. The gate is **measured hardpoints**. Every
published Z34 geometry figure floating around should be treated as unverified until confirmed
against the actual car. A pickup point that's 8 mm off produces a model that's confidently wrong,
which is worse than no model at all.
