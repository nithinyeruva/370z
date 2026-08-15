# Project Z34 — Custom Track-Biased Street 370Z

**Owner:** Nithin · **Started:** 2026-07-26 · **Status:** Phase 0 — pre-purchase, design only

A long-horizon build: buy a used Nissan 370Z (Z34), then design, analyze, manufacture and
assemble custom performance parts for it. Target character is **track car first, street legal
and tolerable second**. Intended to be documented to a standard that stands up as a public
engineering portfolio.

---

## Layout

```
00-project/     Requirements, phase plan, decision log, open questions, build journal
01-vehicle/     The car: buying guide, weight budget, OEM reference data, test logs
02-powertrain/  Engine strategy, swap analysis, transmission, exhaust, cooling
03-chassis/     Suspension, control arms, springs/dampers, brakes, wheels & tires
04-aero/        Aero strategy, active louver system
05-parts/       BOM.csv, budget.csv, vendors, quotes, datasheets, receipts
06-analysis/    Load cases, materials, toolchain, FEA, CFD, hand calcs
07-research/    Dated research briefs — one question each, sourced
08-media/       Photos, video, renders, charts, diagrams + manifest.csv (the index)
09-data/        Logged data: track sessions, dyno, thermal, alignment, scales, tire temps
10-portfolio/   Public-facing writeups and their assets
cad/            Native CAD, STEP exports, drawings
tools/          Scripts: media indexing, chart generation, status rollup
templates/      Copy these to start a new part, test, or research brief
```

## The five record types

| Record | Lives in | Purpose | Template |
|---|---|---|---|
| **EDR** — Engineering Decision Record | `00-project/decision-log.md` | One decision, why, what was rejected | inline |
| **PDR** — Part Design Record | `0X-<subsystem>/PDR-<partno>.md` | One custom part: requirement → validated | `templates/part-design-record.md` |
| **RB** — Research Brief | `07-research/RB-YYYY-MM-DD-<topic>.md` | One question, answered, with sources | `templates/research-brief.md` |
| **TL** — Test Log | `01-vehicle/logs/TL-YYYY-MM-DD.md` | One session of data + context | `templates/test-log.md` |
| **Journal** | `00-project/journal/YYYY-MM-DD.md` | What happened that day, incl. what broke | inline |

## Part numbering

`Z34-<SS>-<NNN>-<REV>` — e.g. `Z34-SUS-001-A` = first suspension part, revision A.

| SS | Subsystem | SS | Subsystem |
|---|---|---|---|
| SUS | Suspension / control arms | AER | Aerodynamics |
| BRK | Brakes & cooling | ELE | Electronics / control |
| PWR | Engine & induction | EXH | Exhaust |
| DRV | Trans / driveline | CHS | Chassis / structure |
| CLG | Cooling | INT | Interior / safety |

Revisions: `A` first drawn · `B` after analysis change · `C` after test. **Never overwrite a rev
that was manufactured** — supersede it.

## Media & data naming

```
08-media:  YYYYMMDD-<SUBSYS>-<partno-or-topic>-<seq>-<slug>.<ext>
09-data:   YYYYMMDD-<type>-<venue-or-config>-<seq>.csv
```

Details in `08-media/README.md` and `09-data/README.md`. Every media file gets a row in
`08-media/manifest.csv` — the binaries are replaceable, the index isn't.

## Tools

```bash
python3 tools/media_index.py audit      # find unindexed, misnamed, orphaned media
python3 tools/media_index.py scaffold   # add manifest rows for new files
python3 tools/make_charts.py            # regenerate all charts from 09-data
python3 tools/project_status.py         # spend, weight delta, document counts
```

## Working rules

1. **Nothing gets designed without a written load case.** `06-analysis/load-cases.md` is the
   single source of truth. Parts reference it; they don't invent their own numbers.
2. **Custom parts start non-safety-critical.** Ducts and brackets first; control arms only after
   measured hardpoints and real FEA.
3. **Every purchase gets a BOM row** — including the weight column. The weight budget is only
   real if it's fed.
4. **Decisions get logged, not remembered.** More than ten minutes of thought → write an EDR.
5. **Measure before modeling.** Published Z34 suspension geometry is unreliable. Nothing gets
   CAD'd off a forum post.
6. **Change one thing per test session.** Change two and you've learned nothing.
7. **Caption media the day you shoot it.** A caption written six months later is a guess.
8. **Confidence codes on every borrowed number:** 🟢 factory/measured · 🟡 credible secondary ·
   🔴 forum/unverified. Nothing 🔴 becomes a design input.

## Quick status

| Item | State |
|---|---|
| Car purchased | ❌ Not yet — **realistic window late 2027 (financed) / mid–late 2028 (cash)**, EDR-008 |
| Search spec | Coupe + 6MT + clean/no-rust are hard; Sport package and 2012+ are priced preferences (EDR-011) |
| Requirements frozen | 🟡 Draft — `00-project/requirements.md` |
| Base location | Troy, MI · home track likely M1 Concourse (~10 mi) or Waterford Hills (~20 mi) |
| Manufacturing | FDM now, SLA planned + hand tools; welding in 1–2 yrs; subtractive outsourced |
| Budget | ~$25k ±10k **post-employment, measured from purchase** — not from today |
| Biggest open risk | **Money and timeline** — Q-14 (finance vs. cash) and Q-04 (workspace) |
| Decided so far | 11 EDRs — see `00-project/decision-log.md`. Latest: timeline re-baselined (008), aero de-prioritised (009), louvers reclassified (010), buying filters re-ranked (011) |

---

## The working loop

**The Notion home page is the dashboard** — status, blockers, the task list, and links to
everything: https://app.notion.com/p/3aa71ddf42688144b5a4de7e17b3f46f

Questions live in Notion. You answer whenever; a **weekly sweep (Sun 7pm)** finds the answers,
propagates them into this repo, records what each answer changed, and reports back. You never
have to tell me you've answered. Full detail: `00-project/workflow.md`.

## Start here

1. `00-project/requirements.md` — what the car has to be
2. `00-project/open-questions.md` — Q-01, Q-13, Q-05, Q-03, Q-02, Q-11 resolved; **Q-04 and Q-14
   are the live blockers**
3. `00-project/phase-plan.md` — the order of operations and what it costs. **Task state now
   lives in the Notion ✅ Tasks database**; the checkboxes here are the record of intent
4. `02-powertrain/powertrain-strategy.md` — swap analysis and recommendation
5. `02-powertrain/transmission-straight-cut.md` — the gearbox question, answered
6. `06-analysis/load-cases.md` — the numbers everything else depends on
