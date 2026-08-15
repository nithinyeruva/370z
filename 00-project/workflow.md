# The Working Loop

How questions, answers and decisions actually move between us. One page, no ambiguity.

---

## The loop

```
   ┌──────────────────────────────────────────────────────────────┐
   │                                                              │
   │   I add questions ──► Notion ❓ Questions DB                  │
   │                          │                                   │
   │                          ▼                                   │
   │              You answer, whenever, on any device             │
   │                          │                                   │
   │                          ▼                                   │
   │       Weekly sweep (Sun 7pm) reads answers automatically     │
   │                          │                                   │
   │            ┌─────────────┴──────────────┐                    │
   │            ▼                            ▼                    │
   │    Propagate into repo:        Clarifying question?          │
   │    EDRs, docs, load cases      ──► Notion comment on the row │
   │            │                            │                    │
   │            ▼                            ▼                    │
   │    Write "What it changed"      You reply in the comment     │
   │    Link Decisions affected      ──► picked up next sweep     │
   │            │                                                 │
   │            ▼                                                 │
   │    Report to you: what moved, what I got wrong               │
   │                                                              │
   └──────────────────────────────────────────────────────────────┘
```

**You never have to tell me you've answered.** The sweep finds it.

## Who does what

| Step | Who | Where |
|---|---|---|
| Raise a question | Me | Notion Questions DB, or chat if it's blocking me right now |
| Answer it | You | Notion, `Your answer` field. Any device, any time. |
| Notice the answer | **Automatic** | Weekly sweep, Sunday 7pm |
| Work out what it changed | Me | Repo + Notion |
| Record provenance | Me | `What it changed` + `Decisions affected` relation |
| Clarify | Me → you → me | Comment thread on the question row |
| Escalate | Either | Chat, when it needs real back-and-forth |

## Where each kind of question goes

**Chat** — I'm blocked *right now* and the answer takes you under a minute. 2–4 questions max,
multiple choice. Anything more and it evaporates in a scrollback.

**Notion Questions DB** — everything else. Needs research, needs you to go measure something,
needs a week of thinking, or is worth recording permanently. This is the default.

**Notion comment on a row** — clarifying a specific answer without opening a new question.
Threaded, stays attached to its context.

**Chat escalation** — when a comment thread turns into a real design conversation. Comments are
for clarification; chat is for thinking together. I'll say when I think we've crossed that line.

## Nudging me off-schedule

You don't have to wait for Sunday:

- **"Check the questions"** in chat — I sweep immediately
- **Run now** on the `z34-question-sweep` task in the Scheduled sidebar
- Answer something genuinely blocking and just say so — I'll pick it up in that turn

The schedule is one line in the task; change the cadence any time. Note that scheduled tasks run
while the app is open — if it's closed Sunday evening, the sweep runs at next launch.

## Answering well

You don't need to write much. What helps:

- **"I don't know yet, but here's my instinct"** is a real answer — set `Answer confidence` to
  *Guess for now* and I'll flag anything that depends heavily on it
- **Say when you disagree with my recommendation.** The `What it changed` field on several rows
  already contains my opinion. Overruling it is useful signal, not friction.
- **Partial answers are fine.** Answer the half you're sure about, leave the row `Open`.

## ⚠️ Plan constraint, discovered 2026-07-26

`notion-query-data-sources` (SQL over databases) is **entitlement-capped** on this Notion plan —
it fails with `entitlement_required` after a small number of calls. The sweep does **not** use
it. It reads via `notion-search` scoped to the data source, then `notion-fetch` per row, which
returns full properties and is not capped. Slower, works fine at this scale (~15 rows).

If the Questions DB ever grows past ~100 rows this gets slow and a Business plan starts to be
worth it. Not before.

## The provenance record

The point of all this: **[Decision provenance](https://app.notion.com/p/92f02d10bcd54c1d9f0d1a63cd148a57)**
view — every answered question, what it changed, and the decisions it moved.

Working example already in it: **Q-01 (Michigan)** weakened EDR-003, rejected EDR-005 outright,
and created EDR-006 and EDR-007 — the exhaust architecture was reversed within hours of being
written. That reversal being *visible* is the system working. A knowledge base that only records
decisions, and not the decisions that turned out wrong, is a marketing document.

---

## Writing in Notion, and where my analysis goes

Added 2026-07-26. This is the second half of the loop: not just questions moving, but **your
own writing** moving.

### The two zones, restated

| Zone | Surfaces | Who authors | What I may do |
|---|---|---|---|
| **Notion-owned** | Build Journal, Media Library, Parts Pipeline, BOM, Budget, Test Logs, Questions, Reports & Drafts | **You** | Read. Append a marked analysis block. Never edit your words. |
| **Repo-owned** | Everything under 📖 Engineering Docs | Me, from disk | Publish from file. Never hand-edit in Notion. |

Write freely in the Notion-owned zone — paste photos, drop in dyno plots and thermal traces,
write as much or as little prose as you want. Page bodies are yours; the database properties are
just prompts, not a form you have to fill.

### How my analysis appears

I append it **underneath what you wrote**, on the same page, inside a block that opens with a
🤖 callout saying it's AI-written and dated. Every heading in it is prefixed 🤖. Three rules:

1. **Append-only.** A sweep never rewrites a previous block, including its own. The stack of
   dated blocks on a page is the thinking history of that page — same principle as never
   overwriting a manufactured revision.
2. **Your text is never touched.** Not reworded, not typo-fixed. If I think a sentence is wrong
   I say so in my block; I don't edit yours.
3. **Silence is allowed.** A page I read and had nothing useful to say about gets no block.

The one exception: workflow bookkeeping fields on Questions rows (`Status`, `Answered`,
`Impact`, `What it changed`, `Decisions affected`) are system-owned and I set them.

### Two sweeps, two buttons

| Task | Scope | Cadence |
|---|---|---|
| `z34-question-sweep` | Questions DB only | Automatic, Sunday 7pm — plus **Run now** |
| `z34-project-sweep` | The whole Notion-owned zone | **Manual only** — press **Run now** when you've been writing |

Both live in the **Scheduled** sidebar. The project sweep has no schedule on purpose: it runs
when you've actually put work in, not on a calendar.

### Why the project sweep is cheap to press

It reads `00-project/.sweep-state.json` — a record of every Notion page and when it last
changed — and **only opens pages that moved since last time.** A naive full re-read of the
workspace is 250–400k tokens; a typical incremental run is 40–80k. That's the difference between
a button you think twice about and one you press whenever.

Say **deep** or **full** when you launch it to force a complete re-read. Worth doing occasionally
— after a long gap, or when you want the whole project re-examined rather than just the delta —
but it is the expensive path, so don't make it the default.

### What it does with images

Notion file URLs are time-limited signed links, so **Notion is not backup.** Anything you paste
that matters as a record gets downloaded into `08-media/`, named to convention, and given a
`manifest.csv` row. The sweep tells you where the original landed.
