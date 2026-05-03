"""
Rule-Based Matcher
==================
Layer 1: Exact and near-exact matching rules.
Matching priority:
  1. Exact invoice ID match
  2. Exact amount + client name (fuzzy ≥ 85%)
  3. Amount within tolerance + client name (fuzzy ≥ 75%)
"""

import pandas as pd
import numpy as np
from thefuzz import fuzz


class RuleMatcher:
    def __init__(self, tolerance_pct: float = 0.02):
        self.tolerance_pct = tolerance_pct

    def _fuzzy_name_score(self, a: str, b: str) -> int:
        return fuzz.token_sort_ratio(str(a).lower().strip(), str(b).lower().strip())

    def match(self, invoices: pd.DataFrame, receipts: pd.DataFrame):
        matched_rows = []
        used_invoice_ids = set()
        used_receipt_ids = set()

        for _, receipt in receipts.iterrows():
            rid = receipt["receipt_id"]
            if rid in used_receipt_ids:
                continue
            best_match = None
            best_priority = 999

            for _, invoice in invoices.iterrows():
                iid = invoice["invoice_id"]
                if iid in used_invoice_ids:
                    continue

                # Rule 1: Exact invoice ID in remittance
                ref = str(receipt.get("remittance_ref", "")).upper()
                if str(iid).upper() in ref:
                    best_match = (invoice, receipt, "exact_invoice_id", 0.99, 1)
                    best_priority = 1
                    break  # Best possible match, stop searching

                # Rule 2: Exact amount + high name similarity
                amount_match = abs(receipt["amount"] - invoice["amount_eur"]) < 0.01
                name_score = self._fuzzy_name_score(receipt.get("payer_name",""),
                                                     invoice.get("client_name",""))
                if amount_match and name_score >= 85 and best_priority > 2:
                    best_match = (invoice, receipt, "exact_amount_name", 0.95, 2)
                    best_priority = 2

                # Rule 3: Near-exact amount + moderate name similarity
                tol = invoice["amount_eur"] * self.tolerance_pct
                near_amount = abs(receipt["amount"] - invoice["amount_eur"]) <= tol
                if near_amount and name_score >= 75 and best_priority > 3:
                    conf = 0.80 + (name_score - 75) / 100
                    best_match = (invoice, receipt, "near_amount_name", round(conf, 3), 3)
                    best_priority = 3

            if best_match:
                invoice, receipt, match_type, confidence, _ = best_match
                matched_rows.append({
                    "receipt_id": receipt["receipt_id"],
                    "invoice_id": invoice["invoice_id"],
                    "client_name": invoice["client_name"],
                    "amount_receipt": receipt["amount"],
                    "amount_invoice": invoice["amount_eur"],
                    "currency": receipt.get("currency", invoice.get("currency", "EUR")),
                    "match_type": match_type,
                    "confidence": confidence,
                    "matched_by": "RULE",
                    "match_timestamp": pd.Timestamp.now().isoformat()
                })
                used_invoice_ids.add(invoice["invoice_id"])
                used_receipt_ids.add(receipt["receipt_id"])

        matched_df = pd.DataFrame(matched_rows)
        unmatched_invoices = invoices[~invoices["invoice_id"].isin(used_invoice_ids)]
        unmatched_receipts = receipts[~receipts["receipt_id"].isin(used_receipt_ids)]

        return matched_df, unmatched_invoices.reset_index(drop=True), \
               unmatched_receipts.reset_index(drop=True)
