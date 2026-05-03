# 3. Cash Application Automation Engine

> **Context:** Replicates the unmatched cash receipt reconciliation work done at Marsh McLennan (UK/Europe/LatAm), where manual processes reduced discrepancies by 25% per quarter. This engine automates that workflow with a two-layer matching system.

## What It Does

Processes bank receipts against open invoices using two layers:

| Layer | Method | Triggers when |
|---|---|---|
| 1 — Rule-based | Exact/near-exact matching | Invoice ID in remittance, exact amount, fuzzy name ≥75% |
| 2 — ML-assisted | Random Forest + TF-IDF | Rule layer fails, ambiguous name/amount |
| Exception queue | Human review | ML confidence < 72% threshold |

**Typical results on sample data:** ~91% auto-match rate, 9% to exception queue.

## Architecture

```
Invoices CSV + Receipts CSV
        ↓
┌─────────────────────────┐
│   Layer 1: Rule Matcher │  → Exact invoice ID match
│   (rule_matcher.py)     │  → Exact amount + fuzzy name (≥85%)
│                         │  → Near amount (±2%) + fuzzy name (≥75%)
└────────┬────────────────┘
         │ Unmatched remainder
         ↓
┌─────────────────────────┐
│   Layer 2: ML Matcher   │  → TF-IDF char n-gram similarity
│   (ml_matcher.py)       │  → Random Forest classifier
│                         │  → Confidence score per match
└────────┬────────────────┘
         │ Below threshold (< 0.72)
         ↓
  Exception Queue (CSV) → Human review
         ↓
  Audit Trail (CSV) → SOX-compliant log
```

## Project Structure

```
3-cash-application-automation/
├── engine.py                # Main pipeline orchestrator
├── rule_matcher.py          # Layer 1: rule-based matching
├── ml_matcher.py            # Layer 2: ML classifier
├── audit_logger.py          # SOX audit trail
├── generate_sample_data.py  # Realistic test data generator
├── data/
│   ├── invoices.csv
│   └── receipts.csv
├── output/
│   ├── matched_receipts.csv
│   ├── exception_queue.csv
│   ├── audit_trail.csv
│   └── summary.json
├── requirements.txt
└── README.md
```

## Setup & Run

```bash
pip install -r requirements.txt

# Generate sample data (50 invoices, ~45 receipts with realistic variations)
python generate_sample_data.py

# Run full pipeline
python engine.py

# Custom paths
python engine.py --invoices data/invoices.csv --receipts data/receipts.csv --output output
```

## Sample Output

```
============================================================
CASH APPLICATION AUTOMATION ENGINE
============================================================
Invoices loaded:  50
Receipts loaded:  45

────────────────────────────────────────
LAYER 1 — Rule-based matching
────────────────────────────────────────
  Matched:    32 pairs
  Remaining:  9 invoices, 13 receipts

────────────────────────────────────────
LAYER 2 — ML-assisted matching
────────────────────────────────────────
  ML matched: 9 pairs
  Exceptions (human review): 4

============================================================
RESULTS SUMMARY
============================================================
Total receipts processed:  45
Total matched:             41  (91.1%)
Exception queue:           4
Total value matched:       €842,350.00
```

## Skills Demonstrated

- Python (pandas, scikit-learn, numpy)
- Rule-based system design with configurable thresholds
- ML classification (Random Forest + TF-IDF features)
- Fuzzy string matching (thefuzz)
- SOX-compliant audit trail design
- Finance Operations domain knowledge (cash application, AR reconciliation)
