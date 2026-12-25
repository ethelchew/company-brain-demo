---
title: Churn root-cause analysis
type: analysis
question: "Why are we losing clients, and which causes can we fix?"
sources: [retention-metrics, customer-exit-interviews, onboarding-process-workshop-notes, competitor-scan-notes]
updated: 2026-12-24
---

# Churn root-cause analysis

**Question:** Why is Tidewell losing Contract Logistics clients, and which causes are within its control?

**Answer in one line:** Most avoidable churn comes from a slow, ownerless first few months, concentrated in two places: the self-serve Marketplace Connect channel and Indonesia.

## 1. It's an early-life problem

**43%** of clients lost in the last 12 months left within 6 months of go-live. In the cohort survival table, the steepest drop is between months 3 and 6 (e.g. 2024 H2 cohort: 93% → 80%). [[retention-metrics]]

## 2. Three drivers, in order of size

| Driver | Evidence (data) | Evidence (voice of customer) | Controllable? |
|---|---|---|---|
| **Channel: Marketplace Connect** | 42% 12-month churn vs 14% for other channels | Wrong SKU set-up, surprise fees, no named contact | Mostly |
| **Slow onboarding** | Mid-market: 26% churn if over 45 days vs 9% if faster | "Go-live took almost three months", promised date unknown to site | Yes |
| **Country: Indonesia** | 30% churn; 60% of clients take over 45 days to go live | All 3 Indonesian exits cite getting live | Yes (licensing timing, IT priority) |

Sources: [[retention-metrics]] · [[customer-exit-interviews]] · [[onboarding-process-workshop-notes]]

## 3. Root causes behind the drivers

1. **No end-to-end owner** of a new client, so stuck accounts go unnoticed. [[client-onboarding]]
2. **First-come, first-served IT queue**, so high-value and at-risk clients wait like everyone else.
3. **Sequential, not parallel, Indonesia licensing.** [[indonesia-operations]]
4. **No post-go-live health check**, so problems surface as complaints or exits.
5. **Manual rate-card re-keying**, which causes billing errors.
6. **Self-serve clients get self-serve service**, with no price preview and no human contact in month one. [[marketplace-connect]]

## 4. What's not controllable

Roughly 2 in 9 exits in the interviews were price/automation losses or a client's own volumes falling. We shouldn't target zero churn.

## 5. Caveats

- SME sample with slow onboarding is small (18 clients), so treat that comparison as directional.
- No cost-to-serve data yet, so we can't say which Marketplace clients are profitable.
- Exit interviews are 9 conversations, not a survey.

## Related

[[customer-churn]] · [[recommendations]] · [[issue-tree]]
