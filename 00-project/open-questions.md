# Open Questions

**The live queue now lives in Notion:** [❓ Questions](https://app.notion.com/p/92f02d10bcd54c1d9f0d1a63cd148a57)

Answer them there at your own pace — each row records the answer, what it changed, and which
decisions it moved. The **Decision provenance** view is the audit trail of how answers shifted
the design. This file keeps only the resolved answers that became project facts.

---

## RESOLVED

### Q-13 — Savings rate? → **~$200/month, college student** (answered 2026-07-26)

Tied with Q-01 for highest-impact answer so far, and the one that most changes what the plan
means. At $200/month, $22,000 is **110 months — 9.2 years**. The car is bought with
post-graduation income (Q-11: MSU, spring 2027), not with savings from now. Purchase window
re-baselined to **late 2027 financed / mid–late 2028 cash**. → **EDR-008**.

Knock-ons: EDR-003 (swap deferral) **re-strengthened** — an $11–32k swap is 55–160 months of
savings. Q-07 (tooling budget line) rises in priority. Phase 0 re-baselined to 18–30 months and
deliberately deepened, since it is the cheapest and highest-skill-per-dollar phase. New **Q-14**:
finance or cash — a $400–500/month payment is $4.8–6k/yr the parts budget never sees.

### Q-11 — Automotive resources? → **Troy MI, ME intern at Atomic Industries, MSU spring 2027** (answered 2026-07-26)

Mechanical engineering intern with a likely return offer, staying in Troy ~3 years. FDM at home,
SLA planned, comfortable outsourcing manufacturing, prior OEM/supplier internships, industry
connections.

- **EDR-007 (corrosion) FIRMED** — three years in salt country is a known environment, not an
  assumption. Q-08 (winter storage) is now the only remaining relaxation, so it rises in priority.
- **M-01 / M-03 updated**; new **M-06: employer shop access is not a design assumption.** New
  **Q-16** on IP-assignment and personal use of employer equipment — this matters specifically
  because the work is intended to be published as a portfolio.
- Metro Detroit vendor density is real; get quotes early rather than assuming outsourcing is
  expensive.
- Troy → M1 Concourse ~10 mi, Waterford Hills ~20 mi. That geography is what drives Q-05.

### Q-05 — Home track? → **any of them; M1 Concourse is the draw** (answered 2026-07-26)

M1 Concourse: 1.5 mi, 9 turns, ~10 mi from Troy, reachable via the M1 Car Club ($225–$725/yr) —
*not* the $30k-garage Motorsports Club. Waterford Hills: 1.42 mi, ~20 mi away. Both short and
slow; Gingerman (2.14 mi) and Grattan (2.0 mi) are faster but 2.5–3 h away.

**This is the answer that de-prioritised aero.** Downforce scales with v². At 70 mph a club
package worth C_L·A = 1.0 makes 135 lb — 4.5 % of vehicle weight — against 275 lb at 100 mph.
→ **EDR-009** (performance design point 65–75 mph; structural LC-9 stays at 130 mph) and
**EDR-010** (louver CFD gate moves to 30 lb at 65 mph, which is ~2.4× harder than the old gate).

Exhaust rules found, and they matter more than the statute: **Waterford Hills — <75 dB at the
property line, visible muffler mandatory, open exhaust banned. M1 Concourse — no city dB limit,
street-legal exhaust required.** 🟡 New requirement **L-04a**. Sound limits still worth confirming
by phone. New **Q-15** to pick an actual home track.

### Q-03 — Class competition? → **no; trackdays, street, engineering development** (answered 2026-07-26)

Closes requirements §6. **Active aero is unbanned** and the swap is not class-penalised. But Q-05
replaced the rules constraint with a physics one, so the louver system is retained and
reclassified as an engineering-development project rather than a lap-time item (**EDR-010**).

"Engineering development" is now an explicit goal in the mission statement: where designing and
buying are close on cost and lap time, design it.

### Q-02 — Coupe or Roadster? → **Coupe; flexible on trim by price** (answered 2026-07-26)

Coupe and 6MT stay hard filters. **Sport package and 2012+ drop to priced preferences**
(~$2,000 and ~$700 ceilings), and *clean title / no rust / documented service* is promoted to a
hard filter — it is the only attribute that cannot be bought later. → **EDR-011**.

**Reverses earlier advice.** The buying guide said the Akebono brakes alone justified the Sport
premium. Wrong for this car: Phase 2 spends $1,600–2,600 on brakes regardless of caliper, and
Akebono consumables are *more* expensive on a car that eats rotors. The item that actually
justifies the premium is the **viscous LSD** (base cars are open-diff 🟡), at ~$1,500–2,200 to
fix. Full trim analysis in `../01-vehicle/buying-guide.md` §Trim.

### Q-10 — Is the MCL 257.707 bypass reading right? → **deferred by owner** (2026-07-26)

*"Not too worried about this... don't keep it involved for any design directions."* Correct call —
the exhaust is Phase 3, which per EDR-008 is years out, and the architecture was resting on a
statute reading that could not be verified.

**The design conclusion survives on non-legal grounds:** Waterford Hills requires a visible
muffler and bans open exhaust, so a bypass valve fails there regardless of what the legislature
meant. EDR-006 stands, **re-grounded on venue rules.** Q-10 stays open at **Low** priority —
resolve before cutting metal, not before drawing. It blocks nothing.

### Q-01 — What state? → **MICHIGAN** (answered 2026-07-26)

The single highest-impact answer in the project so far. Michigan requires **no periodic safety
inspection and no emissions testing** for privately owned vehicles — one of a small number of
states with no I/M program at all. A VIN inspection is required when registering an out-of-state
or rebuilt-salvage vehicle, but there is no recurring test.

**Three things changed:**

1. **The engine swap's legality objection evaporated.** EDR-003 status → *Weakened*. Cost and
   downtime still justify deferring, but one of the three original legs is gone. Note: **federal
   EPA anti-tampering rules still apply** — catalytic converters stay, regardless of the absence
   of a state test. No state test is not the same as no law.
2. **The exhaust architecture reversed.** MCL 257.707 is reported to prohibit operating a vehicle
   "equipped with a cutout, bypass, amplifier, or a similar device." The planned muffler-bypass
   valve is squarely in that language. EDR-005 rejected, EDR-006 (dual muffled path) proposed.
   Cited noise limits for passenger vehicles: ~80 dB at 50 ft, and **95 dBA stationary at 20 in**
   — that last one is the concrete design target. *Contingent on Q-10.*
3. **Corrosion became a first-class constraint.** Road salt + keep-forever car → EDR-007.

**New Michigan facts that shape the project:**

- **Track season is roughly April–October.** ~6 months of driving, ~6 months of build time. This
  is actually a good rhythm: test in summer, build in winter. It also means the garage heating
  question (Q-04) is a schedule question, not a comfort one.
- **Home tracks:** Waterford Hills (Clarkston — short, tight, residential-adjacent),
  Gingerman (South Haven), Grattan (Belding), M1 Concourse (Pontiac). Circuit character changes
  the aero-vs-mechanical-grip balance materially. See Q-05.
- **You are in the densest automotive-industry state in the country.** Machine shops, fabricators,
  salvage LS engines, and engineering talent are unusually accessible. This could move parts from
  "outsource" back to "in-house" and change what's worth designing. See Q-11.

### Sources

- [DMV.ORG — Michigan smog check / inspection exemptions](https://www.dmv.org/mi-michigan/smog-check.php)
- [Michigan Mobility — does Michigan require vehicle inspections](https://michiganmobility.org/does-michigan-require-vehicle-inspections/)
- [MCL 257.707 — muffler requirements](https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-257-707)
- [MCL 257.707c — noise limits](https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-257-707c)
- [Kershaw, Vititoe & Jedinak — excessive noise limits for motor vehicles in Michigan](https://www.monroecountylawyers.com/blog/2023/03/what-are-the-excessive-noise-limits-for-motor-vehicles-in-michigan/)
- [Michigan exhaust noise law overview](https://www.motorcyclelawyermichigan.com/michigan-exhaust-noise-law/)
