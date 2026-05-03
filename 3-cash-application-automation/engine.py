"""
Cash Application Automation Engine
====================================
Simulates the unmatched cash receipt reconciliation workflow from Marsh McLennan.
Two-layer matching:
  Layer 1 — Rule-based: exact + near-exact matching (invoice ID, amount, client name)
  Layer 2 — ML-assisted: TF-IDF cosine similarity + Random Forest classifier
            for ambiguous/unmatched items.

Author: Preston Rodrigues
Context: Replicates the 25% discrepancy reduction at Marsh McLennan, now automated.
"""

import pandas as pd
import numpy as np
import json
import os
from datetime import datetime

from rule_matcher import RuleMatcher
from ml_matcher import MLMatcher
from audit_logger import AuditLogger


CONFIDENCE_THRESHOLD = 0.72  # Below this → human review queue


def load_data(invoices_path: str, receipts_path: str):
    invoices = pd.read_csv(invoices_path)
    receipts = pd.read_csv(receipts_path)
    return invoices, receipts


def run_pipeline(invoices: pd.DataFrame, receipts: pd.DataFrame,
                 output_dir: str = "output") -> dict:
    """
    Full matching pipeline:
    1. Rule-based matching
    2. ML matching on remainders
    3. Exception queue for unresolved
    """
    os.makedirs(output_dir, exist_ok=True)
    logger = AuditLogger()

    print(f"\n{'='*60}")
    print("CASH APPLICATION AUTOMATION ENGINE")
    print(f"{'='*60}")
    print(f"Invoices loaded:  {len(invoices)}")
    print(f"Receipts loaded:  {len(receipts)}")

    # ── LAYER 1: Rule-based matching ──────────────────────────────
    print(f"\n{'─'*40}")
    print("LAYER 1 — Rule-based matching")
    print(f"{'─'*40}")
    rule_matcher = RuleMatcher(tolerance_pct=0.02)  # 2% amount tolerance
    matched_rule, unmatched_invoices, unmatched_receipts = rule_matcher.match(
        invoices.copy(), receipts.copy()
    )

    for _, row in matched_rule.iterrows():
        logger.log(row["receipt_id"], row["invoice_id"], "RULE",
                   row["match_type"], row["confidence"], row["amount_receipt"])

    print(f"  Matched:    {len(matched_rule)} pairs")
    print(f"  Remaining unmatched invoices:  {len(unmatched_invoices)}")
    print(f"  Remaining unmatched receipts:  {len(unmatched_receipts)}")

    # ── LAYER 2: ML matching ─────────────────────────────────────
    print(f"\n{'─'*40}")
    print("LAYER 2 — ML-assisted matching")
    print(f"{'─'*40}")
    matched_ml = pd.DataFrame()
    exception_queue = pd.DataFrame()

    if not unmatched_invoices.empty and not unmatched_receipts.empty:
        ml_matcher = MLMatcher(confidence_threshold=CONFIDENCE_THRESHOLD)
        ml_matcher.fit(matched_rule, invoices, receipts)
        matched_ml, exception_queue = ml_matcher.match(
            unmatched_invoices, unmatched_receipts
        )

        for _, row in matched_ml.iterrows():
            logger.log(row["receipt_id"], row["invoice_id"], "ML",
                       row["match_type"], row["confidence"], row["amount_receipt"])

        for _, row in exception_queue.iterrows():
            logger.log(row.get("receipt_id","?"), row.get("invoice_id","?"),
                       "EXCEPTION", "unmatched", 0.0,
                       row.get("amount_receipt", row.get("amount", 0)))

        print(f"  ML matched: {len(matched_ml)} pairs")
        print(f"  Exceptions (human review): {len(exception_queue)}")
    else:
        print("  No unmatched items for ML layer.")

    # ── RESULTS ──────────────────────────────────────────────────
    all_matched = pd.concat([matched_rule, matched_ml], ignore_index=True)
    total_receipts = len(receipts)
    match_rate = len(all_matched) / total_receipts * 100 if total_receipts else 0

    print(f"\n{'='*60}")
    print("RESULTS SUMMARY")
    print(f"{'='*60}")
    print(f"Total receipts processed:  {total_receipts}")
    print(f"Total matched:             {len(all_matched)}  ({match_rate:.1f}%)")
    print(f"  Rule-based matches:      {len(matched_rule)}")
    print(f"  ML-assisted matches:     {len(matched_ml)}")
    print(f"Exception queue (manual):  {len(exception_queue)}")
    matched_value = all_matched["amount_receipt"].sum() if len(all_matched) else 0
    print(f"Total value matched:       €{matched_value:,.2f}")

    # ── SAVE OUTPUTS ─────────────────────────────────────────────
    all_matched.to_csv(f"{output_dir}/matched_receipts.csv", index=False)
    if not exception_queue.empty:
        exception_queue.to_csv(f"{output_dir}/exception_queue.csv", index=False)
    audit_df = logger.to_dataframe()
    audit_df.to_csv(f"{output_dir}/audit_trail.csv", index=False)

    summary = {
        "run_timestamp": datetime.now().isoformat(),
        "total_receipts": total_receipts,
        "total_invoices": len(invoices),
        "matched_total": len(all_matched),
        "matched_rule_based": len(matched_rule),
        "matched_ml": len(matched_ml),
        "exception_count": len(exception_queue),
        "match_rate_pct": round(match_rate, 2),
        "total_value_matched_eur": round(matched_value, 2),
        "confidence_threshold": CONFIDENCE_THRESHOLD,
    }
    with open(f"{output_dir}/summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    print(f"\nOutputs saved to ./{output_dir}/")
    print("  ✅ matched_receipts.csv")
    print("  ⚠️  exception_queue.csv")
    print("  📋 audit_trail.csv")
    print("  📊 summary.json")
    return summary


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--invoices", default="data/invoices.csv")
    parser.add_argument("--receipts", default="data/receipts.csv")
    parser.add_argument("--output", default="output")
    args = parser.parse_args()

    # Auto-generate sample data if not present
    if not os.path.exists(args.invoices):
        print("Generating sample data...")
        from generate_sample_data import generate_data
        generate_data()

    invoices, receipts = load_data(args.invoices, args.receipts)
    run_pipeline(invoices, receipts, args.output)
