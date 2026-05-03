"""
Risk Scoring Engine
===================
Rule-based scoring model that assigns a 0-100 risk score to each AR account.

Scoring weights (designed to mirror real collections triage logic):
  - Days overdue:          40%
  - Outstanding balance:   30%
  - Last contact recency:  20%
  - Dispute flag:          10%
"""

import pandas as pd
import numpy as np


def _score_days_overdue(days: pd.Series) -> pd.Series:
    """Score 0-100 based on days overdue. >90 days = max score."""
    return np.clip(days / 90 * 100, 0, 100)


def _score_amount(amount: pd.Series) -> pd.Series:
    """Score 0-100 based on amount relative to portfolio max."""
    max_amt = amount.max()
    if max_amt == 0:
        return pd.Series(0, index=amount.index)
    return (amount / max_amt * 100).clip(0, 100)


def _score_last_contact(days_ago: pd.Series) -> pd.Series:
    """Score 0-100 based on days since last contact. >60 days = max score."""
    return np.clip(days_ago / 60 * 100, 0, 100)


def _score_dispute(dispute_flag: pd.Series) -> pd.Series:
    """Binary: 100 if disputed, 0 if not."""
    return dispute_flag.astype(int) * 100


def score_accounts(df: pd.DataFrame) -> pd.DataFrame:
    """
    Apply weighted risk scoring and assign risk tiers.
    Returns df with added columns: risk_score, risk_tier, recommended_action.
    """
    df = df.copy()

    df["_score_days"]    = _score_days_overdue(df["days_overdue"])
    df["_score_amount"]  = _score_amount(df["amount_eur"])
    df["_score_contact"] = _score_last_contact(df["last_contact_days_ago"])
    df["_score_dispute"] = _score_dispute(df["dispute_flag"])

    df["risk_score"] = (
        df["_score_days"]    * 0.40 +
        df["_score_amount"]  * 0.30 +
        df["_score_contact"] * 0.20 +
        df["_score_dispute"] * 0.10
    ).round(1)

    # Drop intermediates
    df.drop(columns=["_score_days", "_score_amount", "_score_contact", "_score_dispute"],
            inplace=True)

    # Tier assignment
    def assign_tier(score):
        if score >= 75:  return "Critical"
        if score >= 55:  return "High"
        if score >= 35:  return "Medium"
        return "Low"

    df["risk_tier"] = df["risk_score"].apply(assign_tier)

    # Recommended action
    def recommend_action(row):
        if row["risk_tier"] == "Critical":
            if row["dispute_flag"]:
                return "Escalate to Legal — resolve dispute before collections action"
            return "Immediate escalation — call senior contact today, issue final demand"
        if row["risk_tier"] == "High":
            if row["dispute_flag"]:
                return "Dispute resolution call required — do not chase payment until resolved"
            return "Structured follow-up — offer payment plan if needed"
        if row["risk_tier"] == "Medium":
            return "Send payment reminder email with updated invoice"
        return "Automated reminder — monitor only"

    df["recommended_action"] = df.apply(recommend_action, axis=1)

    return df.sort_values("risk_score", ascending=False).reset_index(drop=True)
