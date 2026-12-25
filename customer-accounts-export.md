---
title: Customer accounts export (Nov 2026)
type: source
raw: raw/customer-accounts-export-2026-11.csv
updated: 2026-12-24
---

# Customer accounts export (30 Nov 2026)

CRM export of every Contract Logistics client signed between January 2024 and June 2026. **420 accounts**, one row each. This is the only source for churn and onboarding numbers in this wiki.

## Fields

`customer_id` · `segment` (Enterprise / Mid-market / SME) · `industry` · `country` · `acquisition_channel` (Direct sales / Partner referral / Marketplace integration) · `signed_date` · `go_live_date` · `onboarding_days` · `monthly_revenue_sgd` · `churn_date` (blank if still active)

## How it's used

`scripts/analyse_retention.py` reads this file and writes [[retention-metrics]]. Re-run the script whenever a newer export is added.

## Data notes

- Clients signed before January 2024 are not included (older CRM). 302 of the 420 accounts were still active on 30 Nov 2026.
- Onboarding time is measured from signing to go-live.
- `churn_date` is the date the service agreement ended, whatever the reason. Exit interviews ([[customer-exit-interviews]]) show some churn is outside Tidewell's control.
- Synthetic data, generated for this demo.

## Related

[[customer-churn]] · [[client-onboarding]] · [[churn-root-cause-analysis]]
