"""Audit logger for SOX-compliant match trail."""
import pandas as pd
from datetime import datetime


class AuditLogger:
    def __init__(self):
        self.records = []

    def log(self, receipt_id, invoice_id, method, match_type, confidence, amount):
        self.records.append({
            "timestamp": datetime.now().isoformat(),
            "receipt_id": receipt_id,
            "invoice_id": invoice_id,
            "matched_by": method,
            "match_type": match_type,
            "confidence_score": round(float(confidence), 4),
            "amount_eur": round(float(amount), 2),
            "status": "MATCHED" if method != "EXCEPTION" else "EXCEPTION"
        })

    def to_dataframe(self) -> pd.DataFrame:
        return pd.DataFrame(self.records)
