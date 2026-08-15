# Engineering Decision Record (EDR) Log

Newest first. One entry per decision that took real thought. Never delete an entry — supersede
it with a new one and mark the old as `SUPERSEDED BY EDR-XXX`.

**Format:**
```
### EDR-nnn — <Title>
Date · Status: Proposed | Accepted | Superseded | Rejected
Context: what forced a decision
Decision: what was chosen
Rationale: why
Rejected: what else was on the table and why it lost
Consequences: what this now commits us to
```

---

### EDR-011 — Buying filters re-ranked: only Coupe and 6MT are hard
2026-07-26 · Status: **Proposed** · Supersedes the filter table in `01-vehicle/buying-guide.md`
· Driven by: Q-02, Q-13

**Context:** Q-02 confirmed Coupe and asked for a trim analysis, adding "willing to be flexible
on this based on price." Q-13 revealed the money is far tighter than the buying guide assumed.
Those two together make a four-row hard-filter list indefensible.

**Decision:** **Coupe** and **6MT** stay hard filters. **Sport package** and **2012-or-later**
drop from hard filters to *priced preferences* with explicit ceilings: pay up to **~$2,000** for
Sport package, up to **~$700** for 2012+. Above those, buy the cheaper, better-condition car.
The new top filter is **clean title + no rust + documented service**, because those are the only
attributes that cannot be bought later.

**Rationale — and this reverses what the buying guide currently says.** The guide claims "the
brakes alone are worth the premium; retrofitting later costs more than the price difference."
That is wrong for *this* car, because Phase 2 already spends $1,600–2,600 on brakes regardless of
which caliper it starts with. Worse, Akebono consumables and two-piece rotor options are more
expensive than the base caliper's, so on a car that eats rotors the Sport brakes are an ongoing
cost, not just a one-time gain. The item that actually justifies the premium is the **viscous
LSD**, because base cars are open-diff (🟡 verify per VIN) and an open diff is genuinely bad on
track — about $1,500–2,200 to fix properly. SynchroRev Match is the only Sport item that is
effectively non-retrofittable, and it is a convenience, not a lap-time item.

The 2012+ factory oil cooler filter is softened for the same reason: Phase 2 budgets a real
front-mounted cooler anyway. The factory unit only matters for the Phase 1 baseline session.

**Rejected:** Keeping Sport package as a hard filter — it narrows an already-thin used-market
search on a constrained budget in exchange for parts that are mostly being replaced. Dropping
the preference entirely — the LSD is real and the premium is often small.

**Consequences:** The saved search widens. Trim analysis lives in
`01-vehicle/buying-guide.md` §Trim. Budget must carry a contingent **$1,500–2,200 LSD line** if a
base car is bought. Revisit if Q-08 or Q-04 changes the storage/rust picture.

---

### EDR-010 — Active louver system is an engineering-development project, not a lap-time item
2026-07-26 · Status: **Proposed** · Driven by: Q-03, Q-05

**Context:** Q-03 confirmed "mostly for trackdays, having fun (legally) on the streets,
engineering development" — no class-based competition. Q-05 put the home track among short
Michigan circuits, most likely M1 Concourse (1.5 mi, 9 turns, ~10 mi from Troy) or Waterford
Hills (1.42 mi).

**Decision:** `Z34-AER-008` is retained and reclassified. Its justification is the mechatronics,
CAN reverse-engineering, CFD and on-car measurement work — not lap time. The CFD kill-gate moves
from **30 lb of downforce delta at 100 mph** to **30 lb at 65 mph**, the actual representative
corner speed of the home track.

**Rationale:** Two things changed in opposite directions and they need to be said separately.
Q-03 *removed* the ban risk — active aero is prohibited in most club Time Attack classes, and
that objection is now gone entirely. But Q-05 *removed most of the performance case*. Downforce
scales with v², so the old gate written at 100 mph is 0.36× as much force at 60 mph — a 30 lb
delta at 100 mph is **12.7 lb** at 65 mph, or 0.4 % of vehicle weight. A gate that a part can
pass while being aerodynamically irrelevant at the speeds actually driven is not a gate. Setting
it at the real speed makes it a hard bar, and the system will probably fail it. That is the
correct outcome and it should be published either way.

**Rejected:** Killing the project outright — Q-03 names engineering development as a goal, and a
measured, honestly-reported negative result is a better portfolio artifact than a part that was
never attempted. Leaving the gate at 100 mph — it would let a useless mechanism through.

**Consequences:** The louver system's spend is capped as a learning budget, not justified against
lap time. The "banned in competition" row leaves the risk register in `04-aero/active-louvers.md`.
Steps 1 and 4 of the development sequence (CFD gate, passive fixed vent first) become
non-negotiable, since they are now the entire technical claim. Note the **fixed** vent may still
be worth building purely for cooling — that case is thermal, not aerodynamic, and survives Q-05
untouched.

---

### EDR-009 — Design speed envelope is set by the home track; aero drops below mechanical grip
2026-07-26 · Status: **Proposed** · Driven by: Q-05, Q-03

**Context:** Q-05: "okay with any of these, I have heard a lot about M1 so def plan to track here
one day." All four candidate venues are short circuits, and the two nearest Troy — M1 Concourse
(1.5 mi, 9 turns) and Waterford Hills (1.42 mi) — are the two slowest.

**Decision:** Adopt a **performance design point of 65–75 mph** for aerodynamic and grip
evaluation, while keeping the **130 mph structural bound in LC-9** unchanged. Phase 4's budget
priority drops below Phase 2's; if money is short, aero money goes to tires, dampers and brake
cooling.

**Rationale:** Structure and performance need different speeds and conflating them is a real
error. Structurally you size for the fastest thing you might ever do — Gingerman and Grattan
exist, and a splitter mount that fails at 130 mph is a failure regardless of how rarely you see
130. But you *evaluate whether aero is worth buying* at the speed you actually corner. With a
plausible club package of C_L·A ≈ 1.0–1.5:

| Speed | Downforce (C_L·A = 1.0) | as % of 3,000 lb |
|---|---|---|
| 60 mph | 99 lb | 3.3 % |
| 70 mph | 135 lb | 4.5 % |
| 100 mph | 275 lb | 9.2 % |
| 130 mph | 465 lb | 15.5 % |

At M1 and Waterford corner speeds a full $3–6k aero package buys roughly **3–5 % more cornering
grip in the corners that matter**. A tire, damper and brake-cooling package acts at every speed
including the slow corners, which on a 1.4-mile circuit is most of the lap.

**Rejected:** Dropping Phase 4 entirely — lift reduction, floor flattening and hood venting are
cheap, help cooling, and pay off at any speed. It is the *wing and diffuser* end that is
speed-sensitive. Designing for Gingerman/Grattan speeds — that is not where the car will
actually live.

**Consequences:** New §1.1 operating-speed envelope in `06-analysis/load-cases.md`. Aero parts
are re-ordered: hood/fender venting and undertray first (dual-purpose with cooling), wing and
diffuser last. Reopens the question of whether the Phase 4 line should shrink and Phase 2 grow.
Revisit immediately if Q-15 comes back "home track is Gingerman."

---

### EDR-008 — Program timeline re-baselined on post-graduation income
2026-07-26 · Status: **Proposed** · Driven by: Q-13, Q-11

**Context:** Q-13: currently a college student, saving roughly **$200/month**, held in
investments. Q-11: mechanical engineering intern at Atomic Industries, graduating Michigan State
**spring 2027**, likely return offer, living in Troy MI and planning to stay ~3 years.

**Decision:** The car is acquired with **post-graduation income**, not with pre-graduation
savings. Phase 0 is re-baselined from "a few months" to **roughly 18–30 months**, with a
realistic purchase window of **late 2027 (financed) to mid/late 2028 (cash)**. The stated
"$25k ±10k over the first 1–2 years" is re-labelled as a **post-employment** budget measured from
the purchase date, not from today.

**Rationale:** The arithmetic is not close. At $200/month, $22,000 takes **110 months — 9.2
years**. Ten months of saving between now and graduation produces about **$2,000**. No sequencing
of Phase 1–4 spending fixes that; only employment income does. Saying this plainly now is worth
more than a plan that quietly assumes money that does not exist.

The corresponding good news is that a long Phase 0 is not lost time — it is the cheapest phase
in the project and the one with the highest skill-per-dollar. Eighteen to thirty months of CAD,
FEA, CFD and controller work costs nothing but effort, and Q-03 names engineering development as
an explicit goal. Phase 0 should therefore get *deeper*, not just longer.

**Rejected:** Buying a cheaper car sooner — a $10k Z34 on a $200/month savings rate is still
four years away and would be a worse car needing more money. Ignoring the gap and leaving the
budget table as written — the table would have been fiction.

**Consequences:**

1. **A financed purchase and the parts budget compete directly.** A $400–500/month car payment
   is $4.8–6k/year that Phases 2–4 do not get. This conflict is not in the current phase-plan
   budget table and must be. Tracked as **Q-14**.
2. Phase 0 deliverables expand — see the rewritten Phase 0 in `00-project/phase-plan.md`.
3. **EDR-003 is strengthened, not weakened.** Q-01 removed its legality leg; Q-13 restores the
   cost leg with force. An $11–32k LS swap against a $200/month savings rate is not a deferral
   question, it is an arithmetic one.
4. Q-07 (tooling as a separate budget line) is upgraded in priority. At the current savings rate
   a $600 laser-cut order is three months of income; it cannot be buried inside a parts line.
5. Michigan constraints (EDR-006, EDR-007) are stable for the whole design horizon — Troy for
   ~3 years means the car's environment is known, not assumed.

---

### EDR-007 — Corrosion strategy is a first-class design constraint
2026-07-26 · Status: **Proposed, FIRMED 2026-07-26** · Driven by: Q-01 (Michigan), Q-08 ·
Amended by: Q-11

> ⚠️ **Amendment.** Q-11 confirms Troy, Michigan for approximately three years after a spring
> 2027 graduation. The car's environment is therefore *known* for the entire design horizon, not
> assumed. This decision moves from provisional to standing. It still relaxes if Q-08 comes back
> "stored October to April" — but that relaxation is now the only remaining escape, so Q-08 rises
> in priority.

**Context:** Car will live in Michigan and is intended to be kept indefinitely. Road salt.

**Decision:** Every custom part gets a corrosion plan *at design time*, not after. Coating
specified on the drawing; galvanic pairs isolated; drain paths designed in; no bare 4130
anywhere on the car.

**Rationale:** Corrosion protection is nearly free when it's a line on a drawing and very
expensive once a part is made and installed. On a keep-forever car in a salt state it's the
difference between parts that last a decade and parts that need remaking. Specifically:
4130 must be coated (it rusts fast); aluminium against stainless fasteners will corrode
galvanically and needs isolation; any enclosed section — tube, undertray, splitter box — needs
a drain or it becomes a salt reservoir.

**Consequences:** Adds a required field to every PDR. Slightly favours 4130-with-good-coating
and stainless over bare steel. May favour powder coat over paint for outsourced parts. Relaxes
considerably if Q-08 comes back "summer only, stored in winter."

---

### EDR-006 — Valved exhaust: dual-muffled path, never a true bypass
2026-07-26 · Status: **Proposed, RE-GROUNDED 2026-07-26** · Supersedes EDR-005 · Driven by:
Q-01, Q-10 · Amended by: Q-10, Q-05

> ⚠️ **Amendment.** Q-10 answer: *"not too worried about this, ignore it since it is not a safety
> concern... don't keep it involved for any design directions."* Fair — and it exposes that this
> decision was resting entirely on a statute reading I could not verify, for a Phase 3 part that
> (per EDR-008) is now years away. Forcing an architecture decision under legal uncertainty was
> premature.
>
> **The conclusion survives anyway, on non-legal grounds.** Both plausible home tracks (Q-05)
> independently require what MCL 257.707 was being read to require:
>
> - **Waterford Hills** — under 75 dB at the property line, *a visible muffler is mandatory and
>   open exhaust is not allowed.* 🟡
> - **M1 Concourse** — no city-imposed decibel limit, but *street-legal exhaust required*, and the
>   venue self-manages on that basis. 🟡
>
> A muffler-bypass valve fails the Waterford rule on its face regardless of what the statute
> says. So the dual-muffled architecture stands as the design baseline, the statute question is
> genuinely deferrable as instructed, and **Q-10 no longer blocks anything.** Q-10 stays open at
> Low priority, to be resolved before metal is cut in Phase 3 — not before.

**Context:** EDR-005's bypass architecture appears to conflict with Michigan law.

**Decision:** The valve selects between **two muffled paths** — a quiet, more restrictive route
and a louder, freer-flowing one — so exhaust always passes through a noise-dissipative device in
both states. No path bypasses a muffler.

**Rationale:** Michigan's vehicle code (MCL 257.707) is reported to prohibit operating a vehicle
"equipped with a cutout, bypass, amplifier, or a similar device." A muffler-bypass valve sits
squarely inside that language regardless of how quiet the car actually is, because the
prohibition appears to be on the *device*, not the measured output. A dual-muffled design gets
most of the benefit while keeping a defensible position. Design target: comfortably under the
**95 dBA stationary at 20 in** figure cited for Michigan passenger vehicles, with margin, in the
quiet state.

**Rejected:** Bypass with a "quiet mode" argument — the statute language appears to be about the
device, not the output. In-line restrictor only — simpler but the delta between states is small
and a partially-closed butterfly in the main path is a turbulence source.

**Consequences:** Smaller open/closed delta than a bypass would give; more complex plumbing and
a second muffler; higher cost and weight. **Contingent on Q-10** — I'm working from secondary
summaries, could not load the statute text directly, and am not a lawyer. Read MCL 257.707 and
257.707c yourself before committing metal.

---

### EDR-005 — Valved exhaust: bypass architecture
2026-07-26 · Status: **REJECTED — superseded by EDR-006** · Driven by: Q-01

**Context:** Original valved exhaust design called for a muffler-bypass valve.

**Decision as originally written:** Bypass architecture — valve opens a path around the muffler.
Chosen for the large delta between states and the benign failure mode (fails closed = quiet car).

**Why rejected:** Michigan law appears to prohibit a "cutout, bypass, amplifier, or similar
device." Reversed within hours of learning the registration state. Recorded rather than deleted
because the reversal is the useful artifact.

---

### EDR-004 — Notion as capture and presentation layer, repo as engineering source of truth
2026-07-26 · Status: **Proposed**

**Context:** The markdown repo is durable and good for engineering content, but bad at mobile
capture, image-heavy content, and being pleasant to read. Project goals include presenting the
work publicly and writing reports.

**Decision:** Hybrid split with one-way data flow. Notion owns the journal, media library, BOM,
budget, test logs, parts pipeline and draft reports. The repo owns analysis, decisions, part
design records, scripts, CAD and raw data. Engineering docs publish one-way into Notion as
read-only; Notion databases export periodically back to CSV. Full architecture in
`notion-integration.md`.

**Rationale:** Mobile capture is the decisive factor — documentation that requires a laptop and a
text editor will stop happening once real garage work starts. Notion also solves report writing,
readable presentation, and free portfolio hosting in one move. Meanwhile equations, diffable
decision history, and script-readable CSVs are things Notion handles poorly, so those stay in
files.

**Rejected:** (a) Notion as primary for everything — loses equation fidelity, clean version
history, and breaks `tools/project_status.py`'s CSV inputs. (b) Notion as read-only mirror only —
safe, but forecloses the mobile capture and report writing that motivated the change. (c) Two-way
automatic sync — the actual trap; both sides drift and the sync becomes the project.

**Consequences:** Two systems to keep straight, mitigated by a strict one-owner-per-content-type
rule. Notion must never be treated as backup, since its file URLs are time-limited — media
originals stay on disk. Supersedes part of EDR-001, which assumed a single-system approach;
EDR-001's choice of markdown for engineering content stands.

---

### EDR-003 — Defer engine swap decision to Phase 5 (Year 3+)
2026-07-26 · Status: **Proposed, WEAKENED then RE-STRENGTHENED 2026-07-26** · Amended by: Q-01,
Q-13

> ⚠️ **Amendment 2 (Q-13, Q-09).** Q-13 restores the cost leg with far more force than it
> originally had. Current savings rate is ~$200/month; an LS swap is $11–32k. That is **55 to 160
> months of total savings** for one modification. The swap is no longer a sequencing preference,
> it is an arithmetic impossibility inside the current Phase 0–4 horizon. Net of both amendments
> the decision is *stronger* than as originally written, but for entirely different reasons than
> the ones I gave: not legality, not lap-time-per-dollar, just money. Q-09 can be answered
> "no, and now emphatically no."

> ⚠️ **Amendment.** This decision originally rested on three legs: cost, legality risk, and
> downtime. Michigan has no periodic safety inspection and no emissions testing for privately
> owned vehicles, so **the legality leg is gone.** Cost and downtime still hold and are
> sufficient on their own — an LS swap is $11–32k and consumes the entire first-phase budget,
> and Phases 2–4 buy more lap time per dollar. But the argument is weaker than written below,
> and that should be said plainly rather than quietly left standing. Federal EPA rules still
> require catalytic converters regardless of state testing.

**Context:** LS swap was raised as an early possibility. Stated budget is ~$25k ±10k for
upgrades over the first 1–2 years.

**Decision:** No swap decision before Phase 5. Build the chassis first. Revisit once the car has
a season of logged data and the budget has grown past Phase 1–4.

**Rationale:** A properly executed LS swap (engine, kit, cooling, fuel, wiring, exhaust,
driveshaft, tune) consumes essentially the entire stated budget on its own, and delivers less
lap time than the same money spent on tires, brakes, cooling, dampers and aero. It also
introduces the largest single legal risk in the project (Q-01) and requires the car to be
immobile for a long period. The VQ37VHR's real weakness on track is heat, not power — and heat
is fixable for a tenth of the cost.

**Rejected:** (a) Swap first, chassis later — wrong order, you'd be tuning a chassis you can't
drive. (b) Buy an already-swapped car — appealing on cost, but you inherit someone else's
wiring and legality problems, which are exactly the hard parts.

**Consequences:** Phases 2–4 must be designed around the VQ37VHR's package, weight and heat
rejection. If the swap later happens, cooling and aero work carries over; engine-specific parts
(headers, intake) do not. Don't spend money on VQ-specific power parts that a swap would throw
away.

---

### EDR-002 — No straight-cut / dog-engagement gearbox
2026-07-26 · Status: **Proposed**

**Context:** Straight-cut gearbox was raised as a candidate upgrade.

**Decision:** Retain the factory CD00A 6-speed. Do not pursue a straight-cut or dog box.

**Rationale:** Straight-cut gears solve a problem this car does not have, and directly attack a
requirement it does have (street comfort). Full analysis in
`02-powertrain/transmission-straight-cut.md`. The factory box is one of the strongest
production units in its class — strong enough that the wider hot-rod world swaps it into other
cars specifically for its torque capacity.

**Rejected:** Straight-cut synchro gearset (~$4–8k, all the noise, little benefit); full dog box
or sequential (~$8–18k, incompatible with the comfort requirement and with a road-driven car).

**Consequences:** Driveline budget redirects to clutch/flywheel, differential cooling, and a
final-drive ratio change if data shows gearing is limiting. Revisit only if the car goes
competition-only or power exceeds the box's practical limit.

---

### EDR-001 — Markdown-repo knowledge base over app-based PM tooling
2026-07-26 · Status: **Accepted**

**Context:** Project needs to hold engineering writeups, decisions, a BOM, budget, and research
over a multi-year horizon with long gaps between work sessions.

**Decision:** Plain markdown + CSV in a git-tracked folder, structured by subsystem, with four
record types (EDR, PDR, RB, TL).

**Rationale:** Multi-year horizon means format longevity matters more than features. Markdown
diffs, survives tool death, is readable by both owner and AI assistant, and imposes no
maintenance burden. Engineering content is narrative + math, which spreadsheets and kanban
boards handle badly. CSV for BOM/budget keeps the tabular data spreadsheet-openable.

**Rejected:** Notion/Airtable (lock-in, poor math/diagram support, dies if the project sleeps for
6 months); pure spreadsheet (can't hold derivations); GitHub Issues (built for closing things,
not for holding a durable body of knowledge).

**Consequences:** Discipline is required — the structure only works if BOM rows and EDRs get
written at the time. A dashboard view can be layered on later without changing the source of
truth.
