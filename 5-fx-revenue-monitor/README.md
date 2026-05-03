# 5. FX / Revenue Risk Monitor

> **Context:** Meta's Finance Operations Lead role explicitly requires understanding of "FX exposure" and "economic factors" across an EMEA portfolio. This tool monitors currency risk for a fictional EMEA client book.

## What It Does

- Fetches live FX rates (EUR base) or uses cached fallback
- Converts a multi-currency EMEA portfolio to EUR equivalent
- Calculates **VaR (Value at Risk)** at 95% confidence for each FX position
- Flags High / Medium / Low risk currency exposures
- Produces an interactive chart and CSV export

## Currencies Covered

GBP, USD, CHF, SEK, NOK, PLN (+ EUR base with no FX risk)

## Risk Methodology

| Tier | Annualised Volatility | Example |
|---|---|---|
| High | > 10% | NOK, SEK, PLN |
| Medium | 7–10% | GBP, USD |
| Low | < 7% | CHF |

VaR calculation: `Receivable (EUR) × Annualised Vol × 1.645` (parametric, 95% confidence, 1-year horizon)

## Setup & Run

```bash
pip install -r requirements.txt

# With live FX rates (free API)
python monitor.py

# Offline mode (cached fallback rates)
python monitor.py --offline
```

## Sample Output

```
FX / REVENUE RISK MONITOR — EMEA PORTFOLIO
  Total revenue (EUR equiv):     €  4,782,000
  Total receivables (EUR equiv): €    757,000
  Non-EUR receivable exposure:   €    518,000
  Portfolio VaR 95% (1-year):    €     72,400

  High-risk positions:
    Meridian Insurance         SEK | Receivable: €  12,150 | VaR: €  2,241
    Stratos Partners           NOK | Receivable: €   8,945 | VaR: €  1,886
    Nexus Brokers              PLN | Receivable: €  14,662 | VaR: €  2,776
```

## Skills Demonstrated

- Live API integration (FX rates)
- Parametric VaR calculation
- Multi-currency portfolio analytics
- FX risk tiering and exposure reporting
- Plotly interactive visualisation
