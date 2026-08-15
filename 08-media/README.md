# Media & Asset Management

The hardest part of a multi-year build isn't taking photos — it's finding the right one three
years later when you're writing it up. This folder is built around that problem.

**The core idea: binaries live in folders, but *meaning* lives in `manifest.csv`.** Git tracks
text well and binaries badly, so the searchable, diffable record of what every asset *is* stays
in a CSV. Lose the manifest and you have 4,000 unsorted JPEGs. Keep it and you have a database.

---

## 1. Naming convention — mandatory

```
YYYYMMDD-<SUBSYS>-<partno-or-topic>-<seq>-<slug>.<ext>
```

| Field | Rule | Example |
|---|---|---|
| `YYYYMMDD` | Date the asset was *captured*, not filed | `20270314` |
| `SUBSYS` | Code from the part-number table in root README | `SUS`, `AER`, `BRK`, `GEN` |
| `partno` | Part number if it depicts one, else a short topic slug | `Z34-SUS-001-A` or `teardown` |
| `seq` | 2-digit sequence within that shoot | `03` |
| `slug` | 2–4 lowercase words, hyphenated | `weld-prep-closeup` |

```
20270314-SUS-Z34-SUS-001-A-03-weld-prep-closeup.jpg
20270601-GEN-baseline-01-corner-scales.jpg
20270712-AER-splitter-07-tuft-test-130mph.mp4
```

Sorts chronologically by default, greps by subsystem, and tells you what it is without opening
it. Files that don't follow this go in `inbox/` until renamed — `tools/media_index.py` will flag
them.

## 2. Folder meanings

| Folder | Contents |
|---|---|
| `photos/build` | Work in progress: fabrication, assembly, install |
| `photos/detail` | Close-ups of a specific part, ideally on a clean background — portfolio-grade |
| `photos/car` | Whole-car, presentable. The hero shots. |
| `photos/track` | Action, paddock, on-track |
| `photos/teardown` | **Reference photos taken before disassembly.** Non-negotiable. Photograph every connector, bracket and routing before you remove it. This folder will save you more hours than any other. |
| `video/raw` | Untouched camera files. Never edit in place. |
| `video/onboard` | In-car laps, ideally with data overlay |
| `video/thermal` | FLIR/thermal camera — brake and tire temps, cooling validation |
| `video/edited` | Cut/exported versions |
| `renders` | CAD renders, presentation-quality |
| `cad-screens` | Working screenshots: FEA plots, CFD contours, sketch geometry |
| `charts` | **Generated only.** Never hand-edit — these come from `tools/make_charts.py` |
| `diagrams` | FBDs, system schematics, block diagrams. Prefer text-source formats (Mermaid, SVG) so they diff. |
| `scans` | Scanned documents, receipts, alignment printouts, dyno sheets |
| `inbox` | Dumping ground for un-renamed, un-indexed files. Should be empty after every work session. |

## 3. `manifest.csv` — the index

Every asset gets one row. Columns:

| Column | Meaning |
|---|---|
| `id` | Filename without extension |
| `path` | Path relative to repo root |
| `date` | YYYY-MM-DD captured |
| `type` | photo / video / render / chart / diagram / scan |
| `subsys` | SUS / AER / BRK / PWR / … / GEN |
| `part_no` | Part number if applicable, else blank |
| `phase` | 0–5 |
| `caption` | One sentence, written for a reader who wasn't there |
| `tags` | Semicolon-separated: `portfolio;before-after;failure;fea;teardown` |
| `portfolio` | `Y` if this is a keeper for the public writeup |
| `related_doc` | Path to the PDR/EDR/RB it supports |

**Write the caption at capture time.** A caption written six months later is a guess.

## 4. The `portfolio` flag

Since presenting this as a personal project is a goal, tag as you go. `portfolio=Y` should mean
"this image could go in the final writeup with no further work." Aim for roughly one per
milestone — a good before/after pair, a clean detail shot, an FEA plot next to the real part
that validated it. The single most compelling image type for an engineering portfolio is
**prediction vs. reality side by side**: the FEA contour next to the strain-gauged part, the CFD
pressure map next to the tuft test. Shoot with that pairing in mind.

## 5. Shooting rules that make later-you happy

1. **Before you take anything apart, photograph it from four sides.** Every time. No exceptions.
2. **Include a scale reference** in detail shots — a ruler, a caliper, a known fastener.
3. **Shoot the failures.** Cracked parts, worn pads, blued rotors, melted zip ties. Failure
   photos are the most interesting content in any engineering writeup and the easiest to lose.
4. **One clean surface.** Keep a single neutral mat or board for detail shots so parts
   photographed years apart look like a set.
5. **Same angle for before/after.** Mark a spot on the floor. A repeatable camera position turns
   two photos into a comparison.
6. **Video: state the date and what you're testing out loud at the start.** Metadata you can't
   lose.
7. **Dump the camera at the end of every session** into `inbox/`, then rename and index before
   you close the laptop. The backlog never gets smaller on its own.

## 6. Large files & git

Media will outgrow plain git quickly. Options, in order of preference:

- **Git LFS** for anything over ~10 MB (`.gitattributes` in repo root is preconfigured)
- Or: keep `08-media/video/raw/` out of git entirely (see `.gitignore`) and back it up separately
  to external/cloud storage. The manifest still indexes it — the row exists even if the binary
  isn't in the repo.

The manifest is the thing that must never be lost. Everything else is replaceable in principle;
the index is not.
