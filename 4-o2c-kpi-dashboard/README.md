# 4. O2C KPI Dashboard with Predictive Risk Flags

> **Context:** Rebuilt from the premium/claims dashboards used at Marsh McLennan, reframed around the exact KPIs Meta lists in their Finance Operations Lead role. Extended with a predictive breach risk layer.

## KPIs Tracked

| KPI | Why It Matters |
|---|---|
| AR Aging buckets (0–30, 31–60, 61–90, 90+) | Core portfolio health signal |
| Bad debt ratio (%) | Credit risk and provisioning |
| Collections effectiveness index (%) | Measures collections performance vs target |
| Days Sales Outstanding (DSO) | Cash conversion efficiency |
| Breach risk score (per account) | Predictive — who will miss payment in 14 days |

## Dashboard Panels

1. **AR Aging stacked bar** — 12-month trend by bucket
2. **Collections effectiveness** — actual vs 92% target
3. **Bad debt ratio trend** — with fill for visual impact
4. **DSO trend** — actual vs 45-day target
5. **Account breach risk** — red/amber/green per account
6. **Aging distribution pie** — latest month snapshot

## Setup & Run

```bash
pip install -r requirements.txt
python dashboard.py
# Opens output/o2c_dashboard.html — interactive Plotly
```

## Skills Demonstrated

- Python (pandas, plotly, numpy)
- KPI design aligned to O2C best practice
- Predictive risk scoring (rule-based, extensible to ML)
- Interactive dashboard with drill-down
- Finance domain knowledge (DSO, bad debt, AR aging, collections effectiveness)
