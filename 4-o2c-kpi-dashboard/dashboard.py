"""
O2C KPI Dashboard
==================
Tracks the exact KPIs referenced in Meta's Finance Operations role:
- AR Aging buckets
- Bad debt ratio
- Collections effectiveness index
- Days Sales Outstanding (DSO)
- Predictive risk flags (accounts likely to breach in 14 days)

Author: Preston Rodrigues
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import json, os
from datetime import datetime, timedelta


# ── Sample Data Generation ────────────────────────────────────────────────────

def generate_sample_data():
    np.random.seed(42)
    months = pd.date_range("2024-01-01", periods=12, freq="ME")
    clients = [
        "Vantage Logistics","Orion Retail","Helix Manufacturing","Pinnacle Consulting",
        "Crest Media","Apex Distributors","Solaris Tech","BluePeak Solutions",
        "Kinetic Group","Meridian Insurance","Stratos Partners","Nexus Brokers",
    ]
    regions = ["UK","IE","DE","FR","ES","NL"]

    # Monthly KPI series
    kpi_rows = []
    for m in months:
        total_ar = np.random.uniform(800000, 1200000)
        kpi_rows.append({
            "month": m.strftime("%Y-%m"),
            "total_ar": round(total_ar, 0),
            "current_0_30": round(total_ar * np.random.uniform(0.45, 0.60), 0),
            "overdue_31_60": round(total_ar * np.random.uniform(0.15, 0.22), 0),
            "overdue_61_90": round(total_ar * np.random.uniform(0.08, 0.14), 0),
            "overdue_90_plus": round(total_ar * np.random.uniform(0.05, 0.12), 0),
            "bad_debt_provision": round(total_ar * np.random.uniform(0.015, 0.045), 0),
            "collections_target": round(total_ar * 0.92, 0),
            "collections_actual": round(total_ar * np.random.uniform(0.80, 0.97), 0),
            "dso": round(np.random.uniform(38, 62), 1),
        })
    kpi_df = pd.DataFrame(kpi_rows)
    kpi_df["bad_debt_ratio"] = (kpi_df["bad_debt_provision"] / kpi_df["total_ar"] * 100).round(2)
    kpi_df["collections_effectiveness"] = (
        kpi_df["collections_actual"] / kpi_df["collections_target"] * 100
    ).round(2)

    # Account-level data for risk flags
    accounts = []
    for i, client in enumerate(clients):
        days_overdue = np.random.choice([5,12,18,30,45,58,74,90,15,25,40,65])
        amount = round(np.random.uniform(5000, 80000), 0)
        pay_history_score = np.random.uniform(0.4, 1.0)  # 1 = always on time
        accounts.append({
            "client_name": client,
            "region": np.random.choice(regions),
            "amount_eur": amount,
            "days_overdue": days_overdue,
            "payment_history_score": round(pay_history_score, 2),
            "dispute_flag": np.random.random() < 0.2,
            "breach_risk_14d": _predict_breach(days_overdue, pay_history_score, amount),
        })
    acc_df = pd.DataFrame(accounts)

    return kpi_df, acc_df


def _predict_breach(days_overdue, pay_history_score, amount):
    """Simple rule-based breach predictor (replaces ML for standalone demo)."""
    score = 0
    if days_overdue > 20: score += 0.4
    if pay_history_score < 0.65: score += 0.35
    if amount > 40000: score += 0.15
    if days_overdue > 40: score += 0.10
    return round(min(score, 0.99), 2)


# ── KPI Calculations ──────────────────────────────────────────────────────────

def compute_summary(kpi_df, acc_df):
    latest = kpi_df.iloc[-1]
    return {
        "total_ar": f"€{latest['total_ar']:,.0f}",
        "bad_debt_ratio": f"{latest['bad_debt_ratio']:.1f}%",
        "collections_effectiveness": f"{latest['collections_effectiveness']:.1f}%",
        "dso": f"{latest['dso']:.0f} days",
        "at_risk_accounts": int((acc_df["breach_risk_14d"] > 0.6).sum()),
        "at_risk_value": f"€{acc_df[acc_df['breach_risk_14d'] > 0.6]['amount_eur'].sum():,.0f}",
    }


# ── Charts ────────────────────────────────────────────────────────────────────

COLORS = {
    "current": "#1D9E75",
    "31_60": "#EF9F27",
    "61_90": "#D85A30",
    "90_plus": "#E24B4A",
    "line": "#185FA5",
    "target": "#888780",
}

def build_dashboard(kpi_df, acc_df):
    fig = make_subplots(
        rows=3, cols=2,
        subplot_titles=[
            "AR Aging Buckets (€)",
            "Collections Effectiveness vs Target (%)",
            "Bad Debt Ratio Trend (%)",
            "Days Sales Outstanding (DSO)",
            "Account Breach Risk — Next 14 Days",
            "AR Aging Distribution — Latest Month",
        ],
        specs=[
            [{"type": "xy"}, {"type": "xy"}],
            [{"type": "xy"}, {"type": "xy"}],
            [{"type": "xy"}, {"type": "domain"}],
        ],
        vertical_spacing=0.13,
        horizontal_spacing=0.10,
    )

    months = kpi_df["month"]

    # 1. AR Aging stacked bar
    for bucket, color, label in [
        ("current_0_30", COLORS["current"], "Current (0–30d)"),
        ("overdue_31_60", COLORS["31_60"], "31–60 days"),
        ("overdue_61_90", COLORS["61_90"], "61–90 days"),
        ("overdue_90_plus", COLORS["90_plus"], "90+ days"),
    ]:
        fig.add_trace(go.Bar(
            x=months, y=kpi_df[bucket], name=label,
            marker_color=color, legendgroup="aging"
        ), row=1, col=1)

    # 2. Collections effectiveness
    fig.add_trace(go.Scatter(
        x=months, y=kpi_df["collections_effectiveness"],
        name="Actual (%)", line=dict(color=COLORS["line"], width=2),
        mode="lines+markers", legendgroup="coll"
    ), row=1, col=2)
    fig.add_trace(go.Scatter(
        x=months, y=[92]*len(months), name="Target (92%)",
        line=dict(color=COLORS["target"], dash="dash", width=1),
        legendgroup="coll"
    ), row=1, col=2)

    # 3. Bad debt ratio
    fig.add_trace(go.Scatter(
        x=months, y=kpi_df["bad_debt_ratio"],
        name="Bad debt ratio", fill="tozeroy",
        line=dict(color=COLORS["90_plus"], width=2),
        fillcolor="rgba(226,75,74,0.12)", legendgroup="bd"
    ), row=2, col=1)

    # 4. DSO trend
    fig.add_trace(go.Scatter(
        x=months, y=kpi_df["dso"],
        name="DSO (days)", line=dict(color=COLORS["31_60"], width=2),
        mode="lines+markers", legendgroup="dso"
    ), row=2, col=2)
    fig.add_trace(go.Scatter(
        x=months, y=[45]*len(months), name="DSO target (45d)",
        line=dict(color=COLORS["target"], dash="dash", width=1),
        legendgroup="dso"
    ), row=2, col=2)

    # 5. Breach risk scatter
    risk_colors = ["#E24B4A" if r > 0.6 else "#EF9F27" if r > 0.35 else "#1D9E75"
                   for r in acc_df["breach_risk_14d"]]
    fig.add_trace(go.Bar(
        x=acc_df["client_name"],
        y=acc_df["breach_risk_14d"],
        name="Breach risk score",
        marker_color=risk_colors,
        legendgroup="risk"
    ), row=3, col=1)

    # 6. Pie — latest month aging
    latest = kpi_df.iloc[-1]
    fig.add_trace(go.Pie(
        labels=["0–30d", "31–60d", "61–90d", "90+d"],
        values=[latest["current_0_30"], latest["overdue_31_60"],
                latest["overdue_61_90"], latest["overdue_90_plus"]],
        marker_colors=[COLORS["current"], COLORS["31_60"],
                       COLORS["61_90"], COLORS["90_plus"]],
        hole=0.4, name="Aging mix", legendgroup="pie",
        textinfo="label+percent"
    ), row=3, col=2)

    fig.update_layout(
        title=dict(
            text="O2C Finance Operations KPI Dashboard",
            font=dict(size=20, color="#1F4E79"),
            x=0.5
        ),
        height=1000,
        barmode="stack",
        template="plotly_white",
        showlegend=True,
        legend=dict(orientation="h", y=-0.05),
        margin=dict(t=80, b=80, l=60, r=40),
    )

    return fig


def main():
    print("Generating O2C KPI Dashboard...")
    kpi_df, acc_df = generate_sample_data()
    summary = compute_summary(kpi_df, acc_df)

    print("\n── Latest Month KPIs ──────────────────")
    for k, v in summary.items():
        print(f"  {k.replace('_',' ').title()}: {v}")

    os.makedirs("output", exist_ok=True)
    fig = build_dashboard(kpi_df, acc_df)
    fig.write_html("output/o2c_dashboard.html")
    kpi_df.to_csv("output/kpi_data.csv", index=False)
    acc_df.to_csv("output/account_risk.csv", index=False)
    with open("output/summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    print("\n✅ Dashboard saved to output/o2c_dashboard.html")
    print("   Open in any browser — fully interactive.")


if __name__ == "__main__":
    main()
