"""Report generator for collections prioritization output."""
import json
import pandas as pd


def generate_report(df: pd.DataFrame, ai_insights: dict, output_path: str):
    report = {
        "generated_at": ai_insights.get("generated_at", ""),
        "portfolio_summary": {
            "total_accounts": len(df),
            "total_overdue_eur": round(df["amount_eur"].sum(), 2),
            "critical_count": int((df["risk_tier"] == "Critical").sum()),
            "high_count": int((df["risk_tier"] == "High").sum()),
            "medium_count": int((df["risk_tier"] == "Medium").sum()),
            "low_count": int((df["risk_tier"] == "Low").sum()),
            "avg_days_overdue": round(df["days_overdue"].mean(), 1),
            "disputed_accounts": int(df["dispute_flag"].sum()),
        },
        "ai_insights": ai_insights,
        "accounts": df.to_dict(orient="records")
    }
    with open(output_path, "w") as f:
        json.dump(report, f, indent=2, default=str)
