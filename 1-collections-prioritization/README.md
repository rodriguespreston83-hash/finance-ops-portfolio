# 1. AI-Powered Collections Prioritization Tool

> **Context:** Built to demonstrate applied AI in Finance Operations — directly mirrors Meta's requirement for AI-driven collections prioritisation across EMEA portfolios.

## What It Does

Takes an AR aging report (CSV) and:
1. **Scores every account** by risk (0–100) using a weighted rule-based model
2. **Ranks accounts** into Critical / High / Medium / Low tiers
3. **Generates outreach scripts** for top-risk accounts via Claude API
4. **Flags disputes** and recommends resolution steps
5. **Produces a JSON report** with portfolio KPIs and AI insights

## Risk Scoring Model

| Factor | Weight | Logic |
|---|---|---|
| Days overdue | 40% | Linear scale, capped at 90 days |
| Outstanding balance | 30% | Relative to portfolio max |
| Last contact recency | 20% | Linear scale, capped at 60 days |
| Dispute flag | 10% | Binary — disputed = 100 |

Accounts scoring ≥75 are flagged **Critical** for human escalation.

## Project Structure

```
1-collections-prioritization/
├── app.py                   # Main entry point
├── risk_scorer.py           # Scoring engine (rule-based)
├── report_generator.py      # JSON report builder
├── generate_sample_data.py  # Creates demo CSV
├── sample_ar_aging.csv      # Sample data (20 accounts)
├── requirements.txt
└── README.md
```

## Setup & Run

```bash
# Install dependencies
pip install -r requirements.txt

# Generate sample data
python generate_sample_data.py

# Run without AI (offline mode)
python app.py --no-ai

# Run with Claude AI (requires API key)
export ANTHROPIC_API_KEY=your_key_here
python app.py --input sample_ar_aging.csv --output output/report.json

# Custom input
python app.py --input your_ar_report.csv
```

## Input CSV Format

```
invoice_id, account_name, amount_eur, currency, days_overdue,
invoice_date, last_contact_days_ago, dispute_flag, contact_email, region
```

## Sample Output

```json
{
  "portfolio_summary": {
    "total_accounts": 20,
    "total_overdue_eur": 412350.00,
    "critical_count": 4,
    "avg_days_overdue": 52.3
  },
  "ai_insights": {
    "executive_summary": "...",
    "outreach_script": "Subject: Urgent — Invoice INV-2024-0001 overdue...",
    "dispute_insights": "..."
  }
}
```

## Skills Demonstrated

- Python (pandas, numpy, argparse)
- Rule-based scoring model design
- Anthropic Claude API integration (prompt engineering)
- Finance Operations domain knowledge (O2C, AR aging, collections)
- JSON report generation
