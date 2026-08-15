# Portfolio — Presenting This as an Engineering Project

Separate from the working KB on purpose. The KB is written for you and is allowed to be messy,
uncertain, and full of open questions. The portfolio is written for a reader who wasn't there —
a hiring manager, an admissions committee, a forum, a client.

**The build is not the portfolio. The reasoning is.** Anyone can bolt on coilovers. What
distinguishes this is the documented chain: requirement → load case → analysis → design →
manufacture → test → *did the prediction match reality?* That last link is what almost nobody
does, and it's the entire value of the exercise.

---

## Structure

| Folder | Contents |
|---|---|
| `writeups/` | One markdown file per finished piece. Self-contained, sourced, illustrated. |
| `assets/` | Only assets used in a writeup, copied (not linked) from `08-media/` so a writeup stays portable |
| `exports/` | Rendered PDF/HTML/site output. Build artifacts. |

## Anatomy of a good part writeup

Follow this and every piece will read like engineering rather than like a build thread:

1. **The problem, quantified.** Not "I wanted more camber" — "factory adjustment range topped out
   at −1.8° front camber; tire temperature data showed 34 °F higher outer-shoulder temperature
   than inner, indicating the outside edge was carrying the load."
2. **Requirements and constraints.** What it had to do, what it couldn't cost, what it had to
   fit inside, what you could actually manufacture.
3. **Load case derivation.** Show the numbers and where they came from. This is the section that
   separates engineering from fabrication.
4. **Concepts considered and rejected.** With the reason. Rejected concepts demonstrate judgment
   better than the chosen one does.
5. **Analysis.** FEA/CFD plots with the boundary conditions stated. State the mesh, the
   constraints, the assumptions. Unstated assumptions are the most common tell of an amateur
   FEA plot.
6. **Design for manufacture.** Why these features exist. What you changed because of what the
   vendor could actually make.
7. **Manufacture.** Photos, vendor, cost, lead time, what went wrong.
8. **Validation.** Measured data against prediction. **Include where you were wrong.** A writeup
   that says "predicted 0.28 mm deflection, measured 0.41 mm, here's why the model was stiff"
   is worth ten that only report successes.
9. **What you'd do differently.** Two or three real sentences.

## Writeup backlog

| # | Title | Depends on | Status |
|---|---|---|---|
| P-01 | Designing a track cooling package for the VQ37VHR, measured | Phase 2 thermal data | Not started |
| P-02 | Brake ducting from first principles: sizing, printing, and 90 °F of rotor temperature | Phase 2 | Not started |
| P-03 | A rear toe link, properly: load cases, 4130 vs. 7075, and fatigue | Phase 3 | Not started |
| P-04 | Why I didn't build a straight-cut gearbox | — | **Ready to write** — source material in `02-powertrain/transmission-straight-cut.md` |
| P-05 | Active wheel-arch pressure control: CFD, control loop, and on-car validation | Phase 4 | Not started |
| P-06 | Building a valved exhaust that passes a noise meter and flows on track | Phase 3 | Not started |
| P-07 | Two years of data: what actually made the car faster | Phase 4 end | Not started |

P-04 is writable today with zero hardware — a well-argued *negative* decision, with a decision
matrix and cost analysis, is a legitimate and unusually credible portfolio piece. Most people
only publish what they bought.

## Presentation formats, in order of effort

1. **Markdown → PDF** via the `pdf` skill. Cheapest, works everywhere.
2. **Static site.** Each writeup a page, chronological build journal as a feed.
3. **Slide deck** for interviews — one part, ten slides, ending on the validation chart.
4. **Video** with data overlay for the on-track pieces.

## Rules

- No claim without a number or a source
- Every chart labelled with axes and units — every one
- Every FEA image states its boundary conditions
- Never present a render as if it were a photograph of a real part
- Cite vendors and prior art. Someone solved part of this before you; say so.
