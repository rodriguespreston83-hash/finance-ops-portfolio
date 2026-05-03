"""
AI-Powered Collections Prioritization Tool
==========================================
Takes an AR aging CSV, scores each account by risk using rule-based logic,
then calls Claude API to generate outreach scripts and dispute flags.

Author: Preston Rodrigues
Context: Mirrors Meta Finance Ops requirement for AI-driven collections prioritisation.
"""

import os
import csv
import json
import argparse
import anthropic
import pandas as pd
from datetime import datetime
from risk_scorer import score_accounts
from report_generator import generate_report


def load_ar_data(filepath: str) -> pd.DataFrame:
    """Load AR aging data from CSV."""
    df = pd.read_csv(filepath)
    required = {"account_name", "invoice_id", "amount_eur", "days_overdue", "currency",
                 "last_contact_days_ago", "dispute_flag", "invoice_date"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"CSV missing columns: {missing}")
    return df


def get_ai_insights(df: pd.DataFrame, client: anthropic.Anthropic) -> dict:
    """
    Call Claude API to generate:
    - Portfolio risk summary
    - Outreach script for top-risk account
    - Dispute resolution recommendations
    """
    top = df.sort_values("risk_score", ascending=False).head(5)
    portfolio_summary = top[["account_name", "amount_eur", "days_overdue",
                              "risk_score", "risk_tier"]].to_string(index=False)

    # --- Portfolio summary ---
    summary_prompt = f"""You are a senior Finance Operations analyst at a multinational company.
Analyse this AR aging portfolio and provide:
1. A 3-sentence executive summary of portfolio risk
2. The single most urgent action required today
3. Estimated % of portfolio recoverable within 30 days

Portfolio data (top 5 by risk):
{portfolio_summary}

Respond in JSON with keys: executive_summary, urgent_action, recovery_estimate_pct"""

    summary_response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=600,
        messages=[{"role": "user", "content": summary_prompt}]
    )
    try:
        summary_text = summary_response.content[0].text
        # strip markdown fences if present
        clean = summary_text.strip().removeprefix("```json").removesuffix("```").strip()
        ai_summary = json.loads(clean)
    except Exception:
        ai_summary = {"executive_summary": summary_response.content[0].text,
                      "urgent_action": "Review top accounts manually.",
                      "recovery_estimate_pct": "N/A"}

    # --- Outreach script for #1 risk account ---
    top_account = df.sort_values("risk_score", ascending=False).iloc[0]
    outreach_prompt = f"""You are a collections specialist. Write a professional but firm email to collect an overdue payment.

Account: {top_account['account_name']}
Amount overdue: €{top_account['amount_eur']:,.2f}
Days overdue: {top_account['days_overdue']} days
Last contact: {top_account['last_contact_days_ago']} days ago
Dispute raised: {'Yes' if top_account['dispute_flag'] else 'No'}

Write: Subject line + email body (max 150 words). Tone: professional, firm, solution-oriented.
Goal: Prompt payment or a call within 48 hours."""

    outreach_response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=400,
        messages=[{"role": "user", "content": outreach_prompt}]
    )

    # --- Dispute flags ---
    disputed = df[df["dispute_flag"] == True]
    dispute_insights = []
    if not disputed.empty:
        dispute_prompt = f"""You are a Finance Operations dispute resolution specialist.
Review these disputed invoices and recommend resolution steps for each:

{disputed[['account_name','invoice_id','amount_eur','days_overdue']].to_string(index=False)}

For each account give: likely dispute cause, recommended next step, priority (High/Medium/Low).
Respond as a numbered list."""
        dispute_response = client.messages.create(
            model="claude-opus-4-5",
            max_tokens=500,
            messages=[{"role": "user", "content": dispute_prompt}]
        )
        dispute_insights = dispute_response.content[0].text

    return {
        "ai_summary": ai_summary,
        "outreach_script": outreach_response.content[0].text,
        "dispute_insights": dispute_insights,
        "generated_at": datetime.now().isoformat()
    }


def main():
    parser = argparse.ArgumentParser(description="AI Collections Prioritization Tool")
    parser.add_argument("--input", default="sample_ar_aging.csv", help="Path to AR aging CSV")
    parser.add_argument("--output", default="output/collections_report.json", help="Output path")
    parser.add_argument("--no-ai", action="store_true", help="Skip AI calls (offline mode)")
    args = parser.parse_args()

    print("\n🔵 Loading AR aging data...")
    df = load_ar_data(args.input)
    print(f"   Loaded {len(df)} accounts")

    print("🔵 Scoring accounts by risk...")
    df = score_accounts(df)
    print(f"   Scored. Critical: {(df['risk_tier']=='Critical').sum()} | "
          f"High: {(df['risk_tier']=='High').sum()} | "
          f"Medium: {(df['risk_tier']=='Medium').sum()} | "
          f"Low: {(df['risk_tier']=='Low').sum()}")

    ai_insights = {}
    if not args.no_ai:
        api_key = os.environ.get("ANTHROPIC_API_KEY")
        if not api_key:
            print("⚠️  ANTHROPIC_API_KEY not set. Running in offline mode.")
        else:
            print("🔵 Generating AI insights via Claude...")
            client = anthropic.Anthropic(api_key=api_key)
            ai_insights = get_ai_insights(df, client)
            print("   AI insights generated.")

    print("🔵 Generating report...")
    os.makedirs("output", exist_ok=True)
    generate_report(df, ai_insights, args.output)
    print(f"\n✅ Report saved to {args.output}")
    print("\nTop 5 accounts by risk score:")
    print(df.sort_values("risk_score", ascending=False)
          [["account_name", "amount_eur", "days_overdue", "risk_score", "risk_tier"]]
          .head(5).to_string(index=False))


if __name__ == "__main__":
    main()
