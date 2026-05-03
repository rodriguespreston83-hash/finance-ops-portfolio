"""
ML-Assisted Matcher
====================
Layer 2: Uses TF-IDF cosine similarity on text features + Random Forest
classifier trained on rule-matched pairs to score ambiguous receipts.
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class MLMatcher:
    def __init__(self, confidence_threshold: float = 0.72):
        self.threshold = confidence_threshold
        self.vectorizer = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4))
        self.clf = RandomForestClassifier(n_estimators=100, random_state=42)
        self._fitted = False

    def _build_features(self, receipt_name: str, invoice_name: str,
                        receipt_amount: float, invoice_amount: float) -> np.ndarray:
        """Feature vector: text similarity + amount features."""
        vecs = self.vectorizer.transform([str(receipt_name), str(invoice_name)])
        text_sim = cosine_similarity(vecs[0], vecs[1])[0][0]
        amount_diff_pct = abs(receipt_amount - invoice_amount) / max(invoice_amount, 1)
        amount_ratio = min(receipt_amount, invoice_amount) / max(receipt_amount, invoice_amount, 1)
        return np.array([text_sim, amount_diff_pct, amount_ratio])

    def fit(self, matched_pairs: pd.DataFrame, all_invoices: pd.DataFrame,
            all_receipts: pd.DataFrame):
        """Train on rule-matched pairs as positive examples."""
        if matched_pairs.empty or len(matched_pairs) < 3:
            self._fitted = False
            return

        # Fit vectorizer on all names
        all_names = (list(all_invoices["client_name"].astype(str)) +
                     list(all_receipts["payer_name"].astype(str)))
        self.vectorizer.fit(all_names)

        # Positive examples from rule matches
        X, y = [], []
        for _, row in matched_pairs.iterrows():
            feat = self._build_features(
                row["client_name"], row["client_name"],
                row["amount_receipt"], row["amount_invoice"]
            )
            X.append(feat)
            y.append(1)

        # Negative examples: random non-matching pairs
        inv_list = all_invoices.to_dict("records")
        rec_list = all_receipts.to_dict("records")
        np.random.seed(42)
        for _ in range(len(matched_pairs)):
            r = np.random.choice(rec_list)
            i = np.random.choice(inv_list)
            feat = self._build_features(
                r.get("payer_name", ""), i.get("client_name", ""),
                r.get("amount", 0), i.get("amount_eur", 0)
            )
            X.append(feat)
            y.append(0)

        self.clf.fit(np.array(X), y)
        self._fitted = True

    def match(self, unmatched_invoices: pd.DataFrame,
              unmatched_receipts: pd.DataFrame):
        """Match remaining unmatched items; below threshold → exception queue."""
        matched_rows = []
        exception_rows = []
        used_invoice_ids = set()
        used_receipt_ids = set()

        for _, receipt in unmatched_receipts.iterrows():
            if receipt["receipt_id"] in used_receipt_ids:
                continue

            best_score = -1
            best_invoice = None

            for _, invoice in unmatched_invoices.iterrows():
                if invoice["invoice_id"] in used_invoice_ids:
                    continue

                if self._fitted:
                    feat = self._build_features(
                        receipt.get("payer_name",""),
                        invoice.get("client_name",""),
                        receipt.get("amount", 0),
                        invoice.get("amount_eur", 0)
                    )
                    prob = self.clf.predict_proba([feat])[0][1]
                else:
                    # Fallback: simple amount + text similarity
                    from sklearn.metrics.pairwise import cosine_similarity as cs
                    vecs = TfidfVectorizer(analyzer="char_wb", ngram_range=(2,4)).fit_transform(
                        [str(receipt.get("payer_name","")), str(invoice.get("client_name",""))]
                    )
                    text_sim = cs(vecs[0], vecs[1])[0][0]
                    amount_ratio = min(receipt.get("amount",0), invoice.get("amount_eur",0)) / \
                                   max(receipt.get("amount",1), invoice.get("amount_eur",1))
                    prob = (text_sim * 0.5 + amount_ratio * 0.5)

                if prob > best_score:
                    best_score = prob
                    best_invoice = invoice

            if best_invoice is not None and best_score >= self.threshold:
                matched_rows.append({
                    "receipt_id": receipt["receipt_id"],
                    "invoice_id": best_invoice["invoice_id"],
                    "client_name": best_invoice["client_name"],
                    "amount_receipt": receipt["amount"],
                    "amount_invoice": best_invoice["amount_eur"],
                    "currency": receipt.get("currency", "EUR"),
                    "match_type": "ml_classifier",
                    "confidence": round(best_score, 4),
                    "matched_by": "ML",
                    "match_timestamp": pd.Timestamp.now().isoformat()
                })
                used_invoice_ids.add(best_invoice["invoice_id"])
                used_receipt_ids.add(receipt["receipt_id"])
            else:
                exception_rows.append({
                    **receipt.to_dict(),
                    "best_match_score": round(best_score, 4),
                    "reason": "Below confidence threshold — manual review required"
                })

        # Any remaining unmatched invoices also go to exception
        remaining_inv = unmatched_invoices[
            ~unmatched_invoices["invoice_id"].isin(used_invoice_ids)
        ]
        for _, inv in remaining_inv.iterrows():
            exception_rows.append({
                **inv.to_dict(),
                "best_match_score": 0.0,
                "reason": "No receipt found — outstanding invoice"
            })

        return pd.DataFrame(matched_rows), pd.DataFrame(exception_rows)
