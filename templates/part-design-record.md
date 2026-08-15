# PDR — `Z34-XXX-000-A` <Part Name>

| | |
|---|---|
| **Part number** | Z34-XXX-000-A |
| **Subsystem** | |
| **Phase** | |
| **Status** | Concept / Analysis / Design / Quoted / Manufactured / Installed / Validated / Retired |
| **Safety class** | Critical / Structural / Non-structural |
| **Qty per car** | |
| **Supersedes** | |
| **Author / date** | |

---

## 1. Problem statement

What's wrong, **quantified**. Include the measurement that proves it, not the impression.

## 2. Requirements

| # | Requirement | Target | Threshold | Verification |
|---|---|---|---|---|
| 1 | | | | |

Traceability: which vehicle requirement (R-xx / L-xx / M-xx) does this serve?

## 3. Constraints

Package envelope, mass, cost, manufacturing method, interfaces, legality.

## 4. Load cases

Which LC numbers from `06-analysis/load-cases.md` apply, and the resolved loads *in this part*.
Show the FBD. Reference the calc file in `06-analysis/hand-calcs/`.

| Case | F_x (N) | F_y (N) | F_z (N) | M (N·m) | Governs |
|---|---|---|---|---|---|
| | | | | | |

## 5. Concepts considered

| # | Concept | Pros | Cons | Verdict |
|---|---|---|---|---|
| A | | | | |
| B | | | | |

Selected: ___ because ___

*(Write this section honestly — rejected concepts show judgment better than the chosen one.)*

## 6. Material & fastener selection

Material, condition, allowables, source, mill cert? Fastener grade, preload, thread engagement,
locking method, corrosion pairing.

## 7. Analysis

**Hand calculation** — first, always. Governing failure mode, margin.

**FEA** — state ALL of:
- Element type & mesh (size, refinement zones, element count)
- Constraints (and why they represent reality)
- Applied loads
- Material model
- Results: peak von Mises, location, deflection, margin vs. §5 safety factors
- Fatigue assessment for safety-critical parts

Files → `06-analysis/fea/`. Screenshots → `08-media/cad-screens/`, indexed in the manifest.

## 8. Design for manufacture

Process, tolerances that matter and why, features that exist purely for manufacture, fixture
required, finishing, inspection method. What changed after talking to the vendor.

## 9. Manufacturing record

| | |
|---|---|
| Vendor | |
| Quote / PO | `05-parts/quotes/` |
| Material cert | |
| Cost | |
| Lead time | |
| Date received | |
| Inspection result | |
| **What went wrong** | |

## 10. Installation

Date, torque values, notes, what didn't fit, photos (`20YYMMDD-XXX-...`).

## 11. Validation

Did it do what §2 said it would? Measured, not assumed.

| Requirement | Target | Measured | Pass? |
|---|---|---|---|
| | | | |

**Prediction vs. reality.** Where was the model wrong, and why? *(This is the most valuable
section in the document and the one that makes the portfolio writeup worth reading.)*

## 12. Service history

| Date | Hours/miles | Inspection | Finding |
|---|---|---|---|

## 13. Revision history

| Rev | Date | Change | Reason |
|---|---|---|---|
| A | | Initial | |
