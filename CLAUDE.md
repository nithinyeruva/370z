# Project Z34 — 370Z build

A long-horizon project: buy a used Nissan 370Z, then design, analyze, and
manufacture custom performance parts for it. Track-biased, street legal second.
Documented to a standard that holds up as a public engineering portfolio.

## Status: dormant by design

Phase 0 — pre-purchase, design only. **The car has not been bought and the
purchase is a couple of years out.** Nithin is deliberately working on cheaper,
shorter projects first and does not want to do extensive planning here yet.

Do not prompt him to advance this project, add tasks, or fill in empty sections.
When he does work here, it will be because he chose to.

## The five record types

Every piece of work is one of these. Templates in `templates/`.

| Record | Lives in | Purpose |
|---|---|---|
| **EDR** — Engineering Decision Record | `00-project/decision-log.md` | One decision, why, what was rejected |
| **PDR** — Part Design Record | `0X-<subsystem>/PDR-<partno>.md` | One custom part, requirement through validation |
| **RB** — Research Brief | `07-research/RB-YYYY-MM-DD-<topic>.md` | One question, answered, with sources |
| **TL** — Test Log | `01-vehicle/logs/TL-YYYY-MM-DD.md` | One session of data plus context |
| **Journal** | `00-project/journal/YYYY-MM-DD.md` | What happened that day, including what broke |

Follow the existing template rather than inventing a format. Borrowed numbers
carry confidence codes (🟢 factory/measured · 🟡 credible secondary · 🔴 estimate).

## Layout

Numbered folders `00-project` through `10-portfolio`, plus `cad/`, `tools/`,
`templates/`. See `README.md` for what each holds.

## Conventions

- Git LFS handles STEP, STL, f3d, sldprt, images, video, PDF, xlsx. CSV stays
  plain text so it diffs. Rules are in `.gitattributes` — don't commit large
  binaries without checking they match a pattern.
- Raw video is gitignored entirely; it's backed up separately.
- `00-project/notion-integration.md` is **gitignored on purpose** — it contains
  direct Notion workspace URLs and this repo is public. Keep it that way.
- The repo is public. Assume anything committed here is readable by employers.
