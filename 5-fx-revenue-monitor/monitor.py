"""
FX / Revenue Risk Monitor
==========================
Pulls live FX rates (or uses cached fallback), calculates EUR exposure
for a fictional EMEA portfolio, and flags high-risk currency positions.

Author: Preston Rodrigues
Context: Meta Finance Operations role explicitly mentions FX/tax exposure
         awareness for EMEA revenue portfolios.
"""

import requests
import json
import os
import pandas as pd
import numpy as np
from datetime import datetime
import plotly.graph_objects as go
from plotly.subplots import make_subplots


# ── FX Rate Fetching ──────────────────────────────────────────────────────────

FALLBACK_RATES = {  # EUR base — as of mid-2024 approximately
    "EUR": 1.00, "GBP": 0.856, "USD": 1.085, "CHF": 0.962,
    "SEK": 11.52, "NOK": 11.74, "DKK": 7.459, "PLN": 4.298,
    "CZK": 25.12, "HUF": 390.5,
}

def fetch_fx_rates(base: str = "EUR") -> dict:
    """Fetch live rates from open.er-api.com (free tier). Falls back to cached rates."""
    try:
        url = f"https://open.er-api.com/v6/latest/{base}"
        r = requests.get(url, timeout=5)
        if r.status_code == 200:
            data = r.json()
            rates = data.get("rates", {})
            print(f"  Live FX rates fetched (base: {base}, {len(rates)} currencies)")
            return rates
    except Exception as e:
        print(f"  FX API unavailable ({e}) — using fallback rates")
    return FALLBACK_RATES


# ── Portfolio Generation ──────────────────────────────────────────────────────

EMEA_PORTFOLIO = [
    {"client": "Vantage Logistics",   "country": "UK",   "currency": "GBP", "revenue": 485000,  "receivable": 72000},
    {"client": "Orion Retail",        "country": "UK",   "currency": "GBP", "revenue": 312000,  "receivable": 48000},
    {"client": "Helix Manufacturing", "country": "DE",   "currency": "EUR", "revenue": 620000,  "receivable": 95000},
    {"client": "Pinnacle Consulting", "country": "FR",   "currency": "EUR", "revenue": 210000,  "receivable": 31000},
    {"client": "Crest Media",         "country": "NL",   "currency": "EUR", "revenue": 155000,  "receivable": 22000},
    {"client": "Apex Distributors",   "country": "ES",   "currency": "EUR", "revenue": 190000,  "receivable": 28000},
    {"client": "Solaris Tech",        "country": "US",   "currency": "USD", "revenue": 540000,  "receivable": 83000},
    {"client": "BluePeak Solutions",  "country": "US",   "currency": "USD", "revenue": 285000,  "receivable": 44000},
    {"client": "Kinetic Group",       "country": "CH",   "currency": "CHF", "revenue": 175000,  "receivable": 26000},
    {"client": "Meridian Insurance",  "country": "SE",   "currency": "SEK", "revenue": 920000,  "receivable": 140000},
    {"client": "Stratos Partners",    "country": "NO",   "currency": "NOK", "revenue": 680000,  "receivable": 105000},
    {"client": "Nexus Brokers",       "country": "PL",   "currency": "PLN", "revenue": 410000,  "receivable": 63000},
]

VOLATILITY = {  # Approximate annualised vol vs EUR
    "GBP": 0.085, "USD": 0.072, "CHF": 0.060, "SEK": 0.112,
    "NOK": 0.128, "PLN": 0.115, "EUR": 0.0,
}


def build_portfolio(rates: dict) -> pd.DataFrame:
    df = pd.DataFrame(EMEA_PORTFOLIO)
    df["rate_to_eur"] = df["currency"].map(lambda c: 1 / rates.get(c, 1.0))
    df["revenue_eur"] = (df["revenue"] * df["rate_to_eur"]).round(0)
    df["receivable_eur"] = (df["receivable"] * df["rate_to_eur"]).round(0)
    df["fx_volatility"] = df["currency"].map(lambda c: VOLATILITY.get(c, 0.05))

    # FX risk: 1-year VaR at 95% confidence (simple parametric)
    df["var_95_eur"] = (df["receivable_eur"] * df["fx_volatility"] * 1.645).round(0)

    # Risk flag
    def risk_flag(row):
        if row["currency"] == "EUR": return "No FX Risk"
        if row["fx_volatility"] > 0.10: return "High"
        if row["fx_volatility"] > 0.07: return "Medium"
        return "Low"
    df["fx_risk_tier"] = df.apply(risk_flag, axis=1)

    return df


# ── Reporting ─────────────────────────────────────────────────────────────────

def print_summary(df: pd.DataFrame, rates: dict):
    total_rev = df["revenue_eur"].sum()
    total_rec = df["receivable_eur"].sum()
    total_var = df["var_95_eur"].sum()
    non_eur_rec = df[df["currency"] != "EUR"]["receivable_eur"].sum()

    print(f"\n{'='*55}")
    print("FX / REVENUE RISK MONITOR — EMEA PORTFOLIO")
    print(f"{'='*55}")
    print(f"  Total revenue (EUR equiv):     €{total_rev:>12,.0f}")
    print(f"  Total receivables (EUR equiv): €{total_rec:>12,.0f}")
    print(f"  Non-EUR receivable exposure:   €{non_eur_rec:>12,.0f}")
    print(f"  Portfolio VaR 95% (1-year):    €{total_var:>12,.0f}")
    print(f"\n  FX Rates used (vs EUR):")
    for ccy in ["GBP","USD","CHF","SEK","NOK","PLN"]:
        rate = rates.get(ccy, FALLBACK_RATES.get(ccy, 1.0))
        print(f"    {ccy}: {rate:.4f}")
    print(f"\n  High-risk positions:")
    high = df[df["fx_risk_tier"] == "High"]
    for _, r in high.iterrows():
        print(f"    {r['client']:25s} {r['currency']} | "
              f"Receivable: €{r['receivable_eur']:>8,.0f} | VaR: €{r['var_95_eur']:>7,.0f}")


def build_chart(df: pd.DataFrame) -> go.Figure:
    RISK_COLORS = {"No FX Risk": "#1D9E75", "Low": "#378ADD",
                   "Medium": "#EF9F27", "High": "#E24B4A"}

    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=["Receivables by Currency (EUR equiv)", "FX VaR 95% by Client (EUR)"],
        horizontal_spacing=0.12
    )

    # Left: grouped bar by currency
    by_ccy = df.groupby("currency")[["receivable_eur","var_95_eur"]].sum().reset_index()
    colors = [RISK_COLORS.get(
        df[df["currency"]==c]["fx_risk_tier"].iloc[0], "#888") for c in by_ccy["currency"]]
    fig.add_trace(go.Bar(
        x=by_ccy["currency"], y=by_ccy["receivable_eur"],
        name="Receivables", marker_color=colors
    ), row=1, col=1)

    # Right: VaR per client
    df_sorted = df.sort_values("var_95_eur", ascending=False)
    bar_colors = [RISK_COLORS[t] for t in df_sorted["fx_risk_tier"]]
    fig.add_trace(go.Bar(
        x=df_sorted["client"], y=df_sorted["var_95_eur"],
        name="VaR 95%", marker_color=bar_colors
    ), row=1, col=2)

    fig.update_layout(
        title=dict(text="FX / Revenue Risk Monitor — EMEA Portfolio",
                   font=dict(size=18, color="#1F4E79"), x=0.5),
        height=450, template="plotly_white",
        showlegend=False,
        margin=dict(t=70, b=80, l=60, r=40),
    )
    fig.update_xaxes(tickangle=35, row=1, col=2)
    return fig


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--offline", action="store_true", help="Use fallback rates only")
    args = parser.parse_args()

    print("Fetching FX rates...")
    rates = FALLBACK_RATES if args.offline else fetch_fx_rates()
    df = build_portfolio(rates)
    print_summary(df, rates)

    os.makedirs("output", exist_ok=True)
    fig = build_chart(df)
    fig.write_html("output/fx_risk_monitor.html")
    df.to_csv("output/fx_portfolio.csv", index=False)
    print(f"\n✅ Chart saved to output/fx_risk_monitor.html")


if __name__ == "__main__":
    main()
