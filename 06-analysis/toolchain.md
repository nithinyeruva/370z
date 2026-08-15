# Design & Analysis Toolchain

Phase 0 work: pick these and get fluent *before* the car arrives. Learning CAD while a car sits
on stands is expensive in a way that learning it now is not.

## CAD

| Tool | Cost | Verdict |
|---|---|---|
| **Onshape (free)** | $0 | Browser-based, real parametric modeling, excellent version control, built-in collaboration. **Catch: free tier makes all documents public.** For a personal project intended to be published anyway, that's arguably a feature. |
| **Fusion 360 personal** | $0 | Full parametric CAD + basic FEA + CAM in one package. Personal-use license is capability-limited and Autodesk has narrowed it over time. Still the best free integrated option. |
| **SolidWorks for Makers** | ~$48/yr | Industry standard. If the portfolio is aimed at employers, SolidWorks fluency is the single most transferable skill here. Strong argument for this one. |
| FreeCAD | $0 | Fully open, no restrictions, improving fast. Rougher workflow. |

**Recommendation: SolidWorks for Makers**, because the portfolio goal makes industry-standard
tooling worth $48/yr. Fusion 360 if you want FEA and CAM integrated for free.

## FEA

| Tool | Cost | Verdict |
|---|---|---|
| Fusion 360 simulation | Included | Adequate for static structural. Easiest path. |
| **PrePoMax / CalculiX** | $0 | Genuinely capable open-source solver with a decent GUI. Full control, real element types, no license nonsense. |
| Ansys Student | $0 | Industry-standard, node-count limited. Excellent to have on a résumé. |
| SolidWorks Simulation | Included w/ Makers | Convenient if you're already in SolidWorks |

**Recommendation: start in whatever your CAD includes, learn PrePoMax in parallel.** Being able
to say you ran a proper CalculiX analysis with stated element types and boundary conditions is a
different signal than "I clicked simulate."

## CFD

| Tool | Cost | Verdict |
|---|---|---|
| **OpenFOAM** | $0 | The real thing. Steep learning curve, total control, industry-credible. Vehicle aero is a well-documented use case. |
| SimScale | Free tier | Browser-based OpenFOAM front end. Free tier makes projects public and limits core-hours. Good entry point. |
| Autodesk CFD | — | Expensive, limited free access |

**Reality check:** external vehicle aero CFD is hard to do *well*. Mesh quality, turbulence model
choice, moving ground plane, and rotating wheels all matter enormously. Treat early results as
**directional A-vs-B comparisons**, not absolute predictions, and say so explicitly in any
writeup. Overstating CFD confidence is the fastest way to lose credibility with anyone who knows
the field; stating its limits correctly does the opposite.

## Suspension kinematics

| Tool | Cost | Notes |
|---|---|---|
| Spreadsheet + vector statics | $0 | Underrated. Fully transparent, and you'll actually understand it. Start here. |
| CAD sketch, parametric | $0 | Drive the geometry with the suspension motion and read camber/toe/roll centre directly |
| OptimumKinematics / SusProg | $$ | Purpose-built; worth it later if the geometry work gets deep |

**Start with the spreadsheet.** Building the vector statics yourself is the single best way to
actually understand what the linkage is doing, and it's the knowledge the whole suspension
program rests on.

## Electronics (exhaust valve, louver controller, logging)

- **MCU:** Teensy 4.1 (fast, well-supported, easy) or STM32 (more professional, steeper curve)
- **CAN:** MCP2515 + TJA1050 transceiver, or a Teensy 4.1's built-in CAN
- **PCB:** KiCad (free, excellent) → JLCPCB
- **Enclosure:** printed prototype → aluminium if it needs to survive underhood
- **Logging:** SD card on the MCU, plus a commercial logger for vehicle dynamics channels

Build **one CAN reader board** that serves both the exhaust and louver projects. Different
firmware, same hardware.

## Documentation

Markdown, this repo, `pandoc` for PDF export, Mermaid for diagrams (text-source, so it diffs).
Charts via `tools/make_charts.py`.

## Phase 0 learning plan

1. **CAD fluency** — model something real and complete. Suggestion: model the valved exhaust
   assembly. It's a real deliverable and it teaches assemblies, sheet metal, and tube routing.
2. **FEA fundamentals** — take a simple beam, hand-calculate it, then FEA it. Make them agree.
   If you can't make a cantilever beam match theory, you can't trust a control arm result.
3. **Suspension kinematics** — build the spreadsheet from published geometry. Wrong numbers, right
   method. Swap the numbers when you measure the car.
4. **CFD basics** — run a tutorial case, then a simple body. Learn what a bad mesh looks like.
5. **CAN bus** — get an OBD-II reader talking to a Teensy on any car you have access to.

All five are doable with no car, and all five are prerequisites for the parts you want to build.
