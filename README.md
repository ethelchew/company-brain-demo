# Tidewell Logistics — Company Brain

An AI-maintained knowledge base for a consulting engagement, built with **Claude Code** using Andrej Karpathy's [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) pattern.

Instead of re-reading a pile of client documents every time someone asks a question, Claude reads each source once and keeps a structured, linked wiki up to date: company facts, people, issues, analyses and the engagement's recommendations. Every number traces back to a source or to code.

> **Tidewell Logistics is a fictional company.** All people, documents and data are invented for this demo. Competitor names are fictional too.

*Built by Ethel Chew.*

---

## The case

Tidewell is a Singapore-based 3PL (S$228M revenue, five warehouses across Singapore, Malaysia and Indonesia). Signings are up, but clients are leaving early, and the Board is weighing a move into Vietnam.

**Engagement question:** How can Tidewell cut early-life client churn by a third within 12 months, and is it ready to enter Vietnam in 2027?

### What the company brain found

| Finding | Number |
|---|---|
| Logo churn, last 12 months | **18%** (gross revenue churn 8%) |
| Losses that happen within 6 months of go-live | **43%** |
| 12-month churn: self-serve Marketplace Connect channel vs other channels | **42% vs 14%** |
| Mid-market 12-month churn: onboarding over 45 days vs faster | **26% vs 9%** |
| Indonesia median onboarding vs Singapore | **49 vs 31 days** |

One finding only appears when you compare like with like: across all clients, slow onboarding *looks* harmless, because Enterprise clients onboard slowest but rarely leave. Within the Mid-market segment, a slow start almost triples churn.

→ Start with [`wiki/overview.md`](wiki/overview.md), then [`engagement/recommendations.md`](engagement/recommendations.md).

---

## How it's organised

```
├── CLAUDE.md                 Schema: rules Claude follows to maintain the wiki
├── raw/                      Client sources (read-only, never edited)
│   ├── fy2025-annual-management-report.md
│   ├── ceo-townhall-transcript-2026-10.md
│   ├── customer-exit-interviews-2026.md
│   ├── onboarding-process-workshop-notes.md
│   ├── board-memo-vietnam-expansion.md
│   ├── competitor-scan-notes.md
│   └── customer-accounts-export-2026-11.csv   (420 client accounts)
├── wiki/                     Written and maintained by Claude
│   ├── index.md              Catalogue of every page (read first)
│   ├── log.md                Append-only history of every ingest, query and lint
│   ├── overview.md
│   ├── sources/              One summary per raw file
│   ├── entities/             Business units, leadership, sites, competitors
│   ├── topics/               Churn, onboarding, Marketplace Connect, Indonesia, Vietnam
│   └── analyses/             Retention metrics (generated), root-cause analysis, Vietnam assessment
├── engagement/               Consulting deliverables built on the wiki
│   ├── engagement-brief.md   Key question, scope, targets, data requests
│   ├── issue-tree.md         Problem breakdown with evidence status
│   ├── recommendations.md    Executive summary: 5 findings, 8 recommendations
│   └── ninety-day-plan.md
└── scripts/
    ├── analyse_retention.py  Churn, cohort survival and onboarding analysis from the CSV
    └── lint_wiki.py          Health check: broken links, orphan pages, index gaps, missing summaries
```

## How it works

Three operations, defined in [`CLAUDE.md`](CLAUDE.md):

| Operation | You type | Claude does |
|---|---|---|
| **Ingest** | `ingest raw/<file>` | Reads the source, shares key takeaways, writes a summary page, updates every related page, logs it |
| **Query** | any question | Reads the index, then the relevant pages, answers with links, and saves useful answers as new analyses |
| **Lint** | `lint` | Runs `lint_wiki.py`, fixes broken links and gaps, flags stale claims |

**Rule that keeps it honest:** churn and onboarding numbers come only from `scripts/analyse_retention.py`, never from hand estimates. When sources disagree, the wiki keeps both and flags the contradiction.

## Try it

```bash
git clone <this repo>
cd tidewell-company-brain
python scripts/analyse_retention.py   # regenerates wiki/analyses/retention-metrics.md
python scripts/lint_wiki.py           # checks the wiki's health
```

Then open the folder in Claude Code and ask things like:

- *"Which clients are most at risk of leaving in their first 90 days, and why?"*
- *"What would it take for Indonesia to meet the Vietnam readiness gates?"*
- *"Draft a one-page weekly update for the Head of Customer Success."*
- *"ingest raw/<a new file>"* to add a new source and watch the wiki update.

No external libraries needed. Python 3.9+ only.
