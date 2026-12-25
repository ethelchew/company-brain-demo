"""Retention and churn analysis for Tidewell Logistics.

Reads raw/customer-accounts-export-2026-11.csv (never edited) and writes
wiki/analyses/retention-metrics.md, so every churn number in the wiki traces
back to code rather than to an estimate.

Usage:  python scripts/analyse_retention.py
"""
import csv
import datetime as dt
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "raw" / "customer-accounts-export-2026-11.csv"
OUT = ROOT / "wiki" / "analyses" / "retention-metrics.md"
AS_OF = dt.date(2026, 11, 30)


def load():
    rows = []
    with open(SRC, newline="") as f:
        for r in csv.DictReader(f):
            r["go_live"] = dt.date.fromisoformat(r["go_live_date"])
            r["churn"] = dt.date.fromisoformat(r["churn_date"]) if r["churn_date"] else None
            r["onboarding_days"] = int(r["onboarding_days"])
            r["mrr"] = int(r["monthly_revenue_sgd"])
            rows.append(r)
    return rows


def onboarding_band(days):
    if days <= 30:
        return "1. 30 days or less"
    if days <= 45:
        return "2. 31-45 days"
    return "3. Over 45 days"


def churned_within(r, months):
    return r["churn"] is not None and (r["churn"] - r["go_live"]).days < months * 30


def early_churn_table(rows, key, months=12):
    """Share of customers lost within `months` of go-live, among customers live long enough to know."""
    eligible = [r for r in rows if (AS_OF - r["go_live"]).days >= months * 30]
    groups = defaultdict(list)
    for r in eligible:
        groups[key(r)].append(r)
    out = []
    for g in sorted(groups):
        rs = groups[g]
        lost = sum(churned_within(r, months) for r in rs)
        out.append((g, len(rs), lost, lost / len(rs)))
    total = sum(churned_within(r, months) for r in eligible)
    return out, len(eligible), total


def fmt_table(title, rows, n, lost):
    lines = [f"| {title} | Customers | Lost within 12 months | 12-month churn |", "|---|---:|---:|---:|"]
    for g, c, l, p in rows:
        lines.append(f"| {g.split('. ')[-1]} | {c} | {l} | {p:.0%} |")
    lines.append(f"| **All** | **{n}** | **{lost}** | **{lost / n:.0%}** |")
    return "\n".join(lines)


def last_12_months(rows):
    start = AS_OF - dt.timedelta(days=365)
    base = [r for r in rows if r["go_live"] <= start and (r["churn"] is None or r["churn"] > start)]
    lost = [r for r in base if r["churn"] is not None and r["churn"] <= AS_OF]
    logo = len(lost) / len(base)
    rev = sum(r["mrr"] for r in lost) / sum(r["mrr"] for r in base)
    lost_new = [r for r in rows if r["churn"] and start < r["churn"] <= AS_OF]
    early = [r for r in lost_new if (r["churn"] - r["go_live"]).days < 180]
    return len(base), len(lost), logo, rev, len(lost_new), len(early)


def survival_curve(rows, cohort_key):
    """Share of each go-live cohort still active at 3, 6, 9 and 12 months."""
    marks = [3, 6, 9, 12]
    groups = defaultdict(list)
    for r in rows:
        groups[cohort_key(r)].append(r)
    lines = ["| Go-live cohort | Customers | " + " | ".join(f"Month {m}" for m in marks) + " |",
             "|---|---:|" + "---:|" * len(marks)]
    for g in sorted(groups):
        rs = groups[g]
        cells = []
        for m in marks:
            seen = [r for r in rs if (AS_OF - r["go_live"]).days >= m * 30]
            if len(seen) < 10:
                cells.append("–")
                continue
            alive = sum(not churned_within(r, m) for r in seen)
            cells.append(f"{alive / len(seen):.0%}")
        lines.append(f"| {g} | {len(rs)} | " + " | ".join(cells) + " |")
    return "\n".join(lines)


def half_year(d):
    return f"{d.year} H{1 if d.month <= 6 else 2}"


def main():
    rows = load()
    base, lost, logo, rev, lost_new, early = last_12_months(rows)
    median_ob = sorted(r["onboarding_days"] for r in rows)[len(rows) // 2]
    slow = [r for r in rows if r["onboarding_days"] > 45]

    by_ob = early_churn_table(rows, lambda r: onboarding_band(r["onboarding_days"]))
    by_seg = early_churn_table(rows, lambda r: r["segment"])
    by_ch = early_churn_table(rows, lambda r: r["acquisition_channel"])
    by_co = early_churn_table(rows, lambda r: r["country"])

    seg_ob = ["| Segment | Onboarding 45 days or less | Onboarding over 45 days |", "|---|---:|---:|"]
    for seg in ["Enterprise", "Mid-market", "SME"]:
        cells = []
        for fast in (True, False):
            rs = [r for r in rows if r["segment"] == seg and (r["onboarding_days"] <= 45) == fast
                  and (AS_OF - r["go_live"]).days >= 360]
            lost_n = sum(churned_within(r, 12) for r in rs)
            cells.append(f"{lost_n / len(rs):.0%} ({lost_n}/{len(rs)})" if rs else "–")
        seg_ob.append(f"| {seg} | " + " | ".join(cells) + " |")

    active = [r for r in rows if r["churn"] is None]
    active_mrr = sum(r["mrr"] for r in active)

    def mix_table(title, key):
        lines = [f"| {title} | Signed | Still active | Share of active monthly revenue | Median onboarding days |",
                 "|---|---:|---:|---:|---:|"]
        groups = defaultdict(list)
        for r in rows:
            groups[key(r)].append(r)
        for g in sorted(groups):
            rs = groups[g]
            act = [r for r in rs if r["churn"] is None]
            ob = sorted(r["onboarding_days"] for r in rs)
            lines.append(f"| {g} | {len(rs)} | {len(act)} | {sum(r['mrr'] for r in act) / active_mrr:.0%} | {ob[len(ob) // 2]} |")
        return "\n".join(lines)

    mix_seg = mix_table("Segment", lambda r: r["segment"])
    mix_ch = mix_table("Channel", lambda r: r["acquisition_channel"])
    mix_co = mix_table("Country", lambda r: r["country"])

    ob_by_country = defaultdict(list)
    for r in rows:
        ob_by_country[r["country"]].append(r["onboarding_days"])
    ob_lines = ["| Country | Customers | Median onboarding days | Share over 45 days |", "|---|---:|---:|---:|"]
    for c in sorted(ob_by_country):
        v = sorted(ob_by_country[c])
        ob_lines.append(f"| {c} | {len(v)} | {v[len(v) // 2]} | {sum(x > 45 for x in v) / len(v):.0%} |")

    md = f"""---
title: Retention metrics
type: analysis
generated_by: scripts/analyse_retention.py
source: raw/customer-accounts-export-2026-11.csv
as_of: {AS_OF.isoformat()}
---

# Retention metrics

> Generated by `scripts/analyse_retention.py` from [[customer-accounts-export]]. Do not edit by hand; re-run the script.

## Headline (12 months to {AS_OF:%d %b %Y})

- Customers live at the start of the period: **{base}**
- Customers lost during the period: **{lost}** → logo churn **{logo:.0%}**
- Monthly revenue lost from those customers: **{rev:.0%}** of the starting base (gross revenue churn)
- Of all {lost_new} customers lost in the period, **{early} ({early / lost_new:.0%})** left within 6 months of going live
- Median onboarding time (signed to live): **{median_ob} days**; **{len(slow)}** of {len(rows)} customers ({len(slow) / len(rows):.0%}) took over 45 days

## Mix of the customer base

Active monthly revenue on {AS_OF:%d %b %Y}: **S${active_mrr / 1e6:.1f}M** from **{len(active)}** active customers.

{mix_seg}

{mix_ch}

{mix_co}

## 12-month churn by onboarding time

Only customers live for at least 12 months are counted, so every customer had a full year in which to leave.

{fmt_table("Onboarding time", *by_ob)}

## 12-month churn by onboarding time, within each segment

The table above is misleading on its own: Enterprise clients take longest to onboard but rarely leave, which hides the effect. Comparing like with like inside each segment:

{chr(10).join(seg_ob)}

## 12-month churn by segment

{fmt_table("Segment", *by_seg)}

## 12-month churn by acquisition channel

{fmt_table("Channel", *by_ch)}

## 12-month churn by country

{fmt_table("Country", *by_co)}

## Onboarding time by country

{chr(10).join(ob_lines)}

## Survival by go-live cohort

Share of each cohort still a customer at each month (– means too few customers have reached that month yet).

{survival_curve(rows, lambda r: half_year(r["go_live"]))}
"""
    OUT.write_text(md)
    print(f"Wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
