"""
Knowledge Base — Billing Disputes & Finance Operations Procedures
=================================================================
Drawn from real-world patterns at Prepay Power, Marsh McLennan, and
standard O2C best practices. Used as the RAG retrieval corpus.
"""

DISPUTE_KB = [
    {
        "id": "D001",
        "category": "Duplicate Invoice Dispute",
        "keywords": ["duplicate", "double charge", "charged twice", "same invoice"],
        "content": """Duplicate Invoice Resolution Procedure:
1. Verify both invoices in the billing system — confirm invoice IDs, dates, amounts.
2. If confirmed duplicate: raise a credit note immediately against the later invoice.
3. Notify the client in writing within 24 hours with the credit note reference.
4. Ensure the credit is applied within 5 business days.
5. Document root cause (system error, manual entry, integration fault).
6. Escalate to Finance Manager if > €10,000 or if client threatens escalation.
SLA: Resolve within 3 business days. Owner: Billing Specialist."""
    },
    {
        "id": "D002",
        "category": "Mid-Term Cancellation Premium Dispute",
        "keywords": ["cancelled", "cancellation", "mid-term", "pro-rata", "return premium", "refund"],
        "content": """Mid-Term Cancellation Premium Dispute:
1. Confirm cancellation date in the policy management system.
2. Calculate pro-rata return premium: (Remaining days / Policy term days) × Annual premium.
3. Check if short-rate cancellation applies (client-initiated cancellations may incur penalty).
4. Raise return premium credit note with calculation breakdown.
5. Obtain underwriter sign-off before issuing credit if > €5,000.
6. Process return premium payment within 30 days of cancellation confirmation.
7. If broker disputes the calculation — escalate to Senior Specialist for independent review.
SLA: Acknowledge within 2 days, resolve within 15 business days."""
    },
    {
        "id": "D003",
        "category": "Invoice Not Received",
        "keywords": ["never received", "not received", "no invoice", "didn't get", "missing invoice"],
        "content": """Invoice Not Received Dispute:
1. Verify the email address on file — check for bounce-backs or spam filter issues.
2. Resend invoice immediately with read receipt enabled.
3. If the client claims non-receipt for > 60 days, waive any late payment fee for the first instance.
4. Do not restart the payment clock — the original due date stands from the invoice issue date.
5. Document the communication in the client record.
6. If postal address was used, reissue by email and confirm receipt.
Note: If account is > 90 days overdue despite this, escalate to collections regardless."""
    },
    {
        "id": "D004",
        "category": "Amount Disputed — Incorrect Calculation",
        "keywords": ["wrong amount", "incorrect", "calculation error", "overcharged", "undercharged"],
        "content": """Incorrect Amount Dispute:
1. Pull the original policy/contract and recalculate the premium or charge independently.
2. If error confirmed on our side: issue corrected invoice + credit note within 5 business days.
3. If error is on client side: send detailed calculation breakdown with supporting documentation.
4. For disputes > €25,000: Senior Manager approval required before any credit is issued.
5. All calculation disputes must be logged in the dispute tracker with resolution notes.
6. If unresolved after 10 business days: escalate to Finance Controller."""
    },
    {
        "id": "D005",
        "category": "Unallocated Cash / Payment Not Applied",
        "keywords": ["payment sent", "paid already", "not applied", "unallocated", "cash not matched"],
        "content": """Unallocated Cash Resolution:
1. Request proof of payment from client (bank transfer confirmation, SWIFT reference).
2. Search treasury/cash receipts for matching amount ± 2% and date ± 5 business days.
3. If found unallocated: apply to correct invoice immediately, notify client same day.
4. If not found: raise with treasury team to investigate bank statement.
5. Provide client with interim acknowledgement within 24 hours.
6. Do not suspend account or escalate to collections until investigation complete.
SLA: Resolve within 5 business days. If unresolved at day 5 — Finance Controller review."""
    },
    {
        "id": "D006",
        "category": "FX / Currency Dispute",
        "keywords": ["exchange rate", "currency", "FX", "wrong currency", "converted", "EUR", "GBP", "USD"],
        "content": """FX / Currency Dispute:
1. Confirm the agreed invoicing currency in the client contract or broker confirmation.
2. If currency is correct but rate is disputed: reference the rate fixing date (typically invoice date or month-end).
3. Use the ECB reference rate or agreed contractual rate — never a live spot rate.
4. Issue a revised invoice if the wrong currency was used — do not adjust amounts manually.
5. For USD/GBP/EUR mismatches on large balances: flag to Treasury for hedging impact review.
6. Document the agreed rate and source in the invoice notes for audit trail."""
    },
    {
        "id": "D007",
        "category": "Aged Debt Dispute (90+ days)",
        "keywords": ["aged", "old debt", "90 days", "written off", "bad debt", "long overdue"],
        "content": """Aged Debt Dispute Resolution:
1. Pull full payment history and all prior communications.
2. Determine root cause: genuine dispute, financial difficulty, or avoidance.
3. If genuine dispute: escalate to dispute resolution process (see D004).
4. If financial difficulty: offer structured payment plan (max 6 instalments).
5. If avoidance: escalate to Legal after two failed contact attempts.
6. For debt > 180 days and > €10,000: recommend bad debt provision to Finance Controller.
7. All aged debt decisions require Senior Manager sign-off.
SLA: Review all 90+ day accounts weekly."""
    },
    {
        "id": "D008",
        "category": "SOX Compliance — Dispute Documentation",
        "keywords": ["SOX", "audit", "compliance", "documentation", "control", "evidence"],
        "content": """SOX-Compliant Dispute Documentation Requirements:
1. Every dispute must be logged in the dispute tracker on day of receipt.
2. Required fields: account name, invoice ID, dispute type, amount, date received, owner.
3. All communications (email, call notes) must be attached to the case record.
4. Credit notes require dual approval (Specialist + Finance Manager) for amounts > €5,000.
5. Dispute tracker must be updated within 24 hours of each action taken.
6. Monthly reconciliation: all open disputes must be reviewed and status updated.
7. Audit evidence pack includes: original invoice, dispute correspondence, resolution documentation, credit note (if applicable)."""
    },
]

BILLING_FAQS = [
    {
        "id": "F001",
        "category": "Payment Terms",
        "keywords": ["payment terms", "when to pay", "due date", "net 30", "net 60"],
        "content": """Standard payment terms: Net 30 days from invoice date unless contractually agreed otherwise.
Overdue thresholds: 1-30 days — reminder email. 31-60 days — phone follow-up. 61-90 days — formal demand letter. 90+ days — collections/legal escalation."""
    },
    {
        "id": "F002",
        "category": "Credit Note Process",
        "keywords": ["credit note", "credit", "refund", "adjustment"],
        "content": """Credit notes must be raised in the billing system within 24 hours of dispute confirmation.
Approval matrix: <€1,000 — Specialist. €1,000–€10,000 — Finance Manager. >€10,000 — Finance Controller.
Credit notes must reference the original invoice ID."""
    },
    {
        "id": "F003",
        "category": "Escalation Path",
        "keywords": ["escalate", "escalation", "manager", "senior", "legal", "who to contact"],
        "content": """Escalation path: Billing Specialist → Senior Specialist → Finance Manager → Finance Controller → Legal (90+ days, no engagement).
Always document reason for escalation and attach case history."""
    },
]
