# CLAUDE.md — schema for the Tidewell Logistics company brain

You maintain a wiki about **Tidewell Logistics** (a fictional Singapore-based 3PL) for a consulting team working on a client-retention and growth engagement. Follow these rules in every session.

## Layers

| Folder | What it holds | Who edits it |
|---|---|---|
| `raw/` | Original client documents and data exports | **Nobody.** Read only. Never edit or delete. |
| `wiki/` | Pages you write and keep up to date | You |
| `engagement/` | Consulting work products built on the wiki (issue tree, recommendations, plan) | You, when asked |
| `scripts/` | Python tools for analysis and wiki health checks | You, when asked |

## Wiki structure

- `wiki/index.md` — catalogue of every page with a one-line summary. Update on every change.
- `wiki/log.md` — append-only, newest at the bottom. One line per ingest, query or lint: `- YYYY-MM-DD · type · what changed`.
- `wiki/overview.md` — the one-page "what you need to know" about the company.
- `wiki/sources/` — one summary page per file in `raw/`.
- `wiki/entities/` — business units, people, sites, competitors.
- `wiki/topics/` — themes that cut across sources (churn, onboarding, Vietnam…).
- `wiki/analyses/` — answers to questions worth keeping, and generated metrics.

## Page format

Every page starts with YAML frontmatter:

```yaml
---
title: Client onboarding
type: topic            # source | entity | topic | analysis | engagement
sources: [onboarding-process-workshop-notes, customer-exit-interviews]
updated: 2026-12-24
---
```

Then: a 2–3 sentence summary, the detail, and a **Related** list of `[[page-name]]` links (file name without `.md`).

## Rules for facts

1. Every fact must trace to a source page or a generated analysis. Cite with `[[source-page]]`.
2. **Numbers about customers or churn come only from `scripts/analyse_retention.py`** (output: `wiki/analyses/retention-metrics.md`). Never estimate them by hand.
3. When sources disagree, keep both and flag it under a `## Contradictions` heading.
4. Mark opinions and hypotheses clearly as such (e.g. "Hypothesis:", "Management view:").

## Operations

### Ingest — `ingest raw/<file>`
1. Read the file. Tell the user the 3–5 key takeaways.
2. Write `wiki/sources/<file-stem>.md`.
3. Create or update every entity and topic page the source touches, with links both ways.
4. If it is a data file, update or extend the relevant script and re-run it.
5. Update `wiki/index.md` and append to `wiki/log.md`.

### Query — any question
1. Read `wiki/index.md` first, then the relevant pages. Only go back to `raw/` if the wiki is missing something.
2. Answer with `[[links]]` to the pages used.
3. If the answer is worth keeping, save it in `wiki/analyses/` and add it to the index.

### Lint — `lint`
Run `python scripts/lint_wiki.py`, fix what it reports, then look for stale claims, missing cross-links and pages that should exist. Log the pass.
