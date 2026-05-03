# SOX-Ready O2C Workflow Documentation

**Author:** Preston Rodrigues  
**Version:** 1.0  
**Last Updated:** 2024-Q4  
**Classification:** Internal Finance Operations Reference

---

## Purpose

This document defines the end-to-end Order-to-Cash (O2C) workflow with embedded SOX controls, audit checkpoints, and segregation of duties requirements. It is designed to support internal audit readiness, onboarding of new Finance Operations staff, and compliance with SOX Section 404 requirements for revenue and receivables processes.

---

## Scope

Covers the full O2C cycle across EMEA operations:
- Credit assessment and customer onboarding
- Invoice generation and delivery
- Cash collection and receipt application
- Dispute resolution
- Bad debt provisioning and write-off
- Period-end close and reporting

---

## Process Map — O2C Lifecycle

```
[Customer Order] → [Credit Review] → [Invoice Generation] → [Invoice Delivery]
       ↓                                                              ↓
[Dispute Resolution] ←──────────────────────────── [Payment Receipt]
       ↓                                                              ↓
[Credit Note / Adjustment]                          [Cash Application]
       ↓                                                              ↓
[Aged Debt Review] ←──────────────── [Collections Follow-Up]
       ↓
[Bad Debt Provision] → [Write-Off Approval] → [GL Posting]
```

---

## Step 1: Credit Assessment & Customer Onboarding

### Objective
Assess creditworthiness before extending payment terms to new customers.

### Process Steps
1. New customer submits onboarding form with business registration and financial references.
2. Finance Operations requests credit report from approved bureau (e.g. Dun & Bradstreet).
3. Credit limit assigned per matrix below.
4. Terms confirmed in writing to client and Sales team.
5. Customer record created in ERP with credit limit, payment terms, and currency.

### Credit Limit Matrix

| Annual Revenue (Client) | Max Credit Limit | Payment Terms | Approval Required |
|---|---|---|---|
| < €500k | €10,000 | Net 30 | Billing Specialist |
| €500k – €2M | €50,000 | Net 30/45 | Finance Manager |
| €2M – €10M | €150,000 | Net 45/60 | Finance Controller |
| > €10M | > €150,000 | Negotiated | CFO Sign-off |

### SOX Controls

| Control ID | Control Description | Control Type | Frequency | Owner |
|---|---|---|---|---|
| SOX-CR-01 | Credit limits reviewed and approved per matrix | Preventive | Per new customer | Finance Manager |
| SOX-CR-02 | Credit bureau report retained on file | Detective | Per new customer | Billing Specialist |
| SOX-CR-03 | ERP credit limit matches approved amount | Detective | Monthly reconciliation | Finance Controller |

---

## Step 2: Invoice Generation

### Objective
Ensure invoices are accurate, complete, and issued within SLA.

### Process Steps
1. Trigger event received (policy bound, service delivered, milestone met).
2. Billing Specialist generates invoice in ERP from approved rate card or contract.
3. Invoice reviewed for accuracy: amount, currency, VAT treatment, client details.
4. Invoice approved per approval matrix before sending.
5. Invoice sent to client by email (PDF) with read receipt enabled.
6. Invoice logged in AR ledger with expected payment date.

### Invoice Approval Matrix

| Invoice Amount | Approval Level |
|---|---|
| < €5,000 | Billing Specialist (self-approve) |
| €5,000 – €25,000 | Senior Specialist |
| €25,000 – €100,000 | Finance Manager |
| > €100,000 | Finance Controller |

### SOX Controls

| Control ID | Control Description | Control Type | Frequency | Owner |
|---|---|---|---|---|
| SOX-INV-01 | Invoice approved per matrix before issuance | Preventive | Per invoice | Senior Specialist |
| SOX-INV-02 | VAT treatment reviewed for cross-border invoices | Preventive | Per invoice | Finance Manager |
| SOX-INV-03 | Monthly AR ledger reconciled to ERP | Detective | Monthly | Finance Controller |
| SOX-INV-04 | Sequence gap analysis on invoice numbering | Detective | Monthly | Internal Audit |

---

## Step 3: Collections & Cash Application

### Objective
Collect payments on time and apply cash receipts accurately to invoices.

### Collections Escalation Ladder

| Days Overdue | Action | Owner | Communication |
|---|---|---|---|
| 1–15 days | Automated payment reminder | System | Email |
| 16–30 days | Personal reminder email | Billing Specialist | Email |
| 31–45 days | Phone call + email | Senior Specialist | Call + Email |
| 46–60 days | Formal demand letter | Finance Manager | Recorded email |
| 61–90 days | Second demand + payment plan offer | Finance Manager | Email + Call |
| 91–120 days | Legal notice issued | Legal / Finance Controller | Formal letter |
| 120+ days | Litigation or write-off review | CFO + Legal | Per case |

### Cash Application Process
1. Treasury team downloads daily bank statement.
2. Automated matching run: exact invoice ID → amount + name match → fuzzy match.
3. Matched receipts posted to AR ledger same day.
4. Unmatched receipts placed in suspense account (max 5 business days).
5. Finance Specialist investigates unmatched items with client/treasury.
6. All cash applied within T+1 where remittance provided.

### SOX Controls

| Control ID | Control Description | Control Type | Frequency | Owner |
|---|---|---|---|---|
| SOX-CA-01 | Daily bank reconciliation — suspense account cleared within 5 days | Detective | Daily | Treasury |
| SOX-CA-02 | Cash application reviewed and signed off by Senior Specialist | Preventive | Daily | Senior Specialist |
| SOX-CA-03 | No single person can both receive and apply cash (segregation of duties) | Preventive | Ongoing | Finance Manager |
| SOX-CA-04 | Suspense account balance reviewed weekly — escalated if > €10,000 | Detective | Weekly | Finance Controller |

---

## Step 4: Dispute Resolution

### Objective
Resolve billing disputes promptly, accurately, and within SLA, with full audit documentation.

### Dispute Types & SLAs

| Dispute Type | Resolution SLA | Escalation Point |
|---|---|---|
| Duplicate invoice | 3 business days | Finance Manager if > €10k |
| Incorrect amount | 5 business days | Finance Controller if > €25k |
| Invoice not received | 2 business days | N/A (resend + document) |
| FX / currency error | 5 business days | Treasury involvement if > €50k |
| Policy cancellation / return premium | 15 business days | Underwriter sign-off required |
| Aged dispute (90+ days) | 10 business days | Legal if no engagement |

### Required Documentation for Every Dispute
- [ ] Dispute logged in tracker on day of receipt
- [ ] Original invoice attached
- [ ] Client correspondence attached
- [ ] Root cause identified
- [ ] Resolution action documented
- [ ] Credit note raised (if applicable) with dual approval
- [ ] Case closed with resolution date recorded

### SOX Controls

| Control ID | Control Description | Control Type | Frequency | Owner |
|---|---|---|---|---|
| SOX-DR-01 | All disputes logged in tracker within 24 hours of receipt | Preventive | Per dispute | Billing Specialist |
| SOX-DR-02 | Credit notes require dual approval per approval matrix | Preventive | Per credit note | Finance Manager |
| SOX-DR-03 | Open dispute tracker reviewed weekly — items > SLA escalated | Detective | Weekly | Finance Manager |
| SOX-DR-04 | Monthly dispute summary reported to Finance Controller | Detective | Monthly | Senior Specialist |

---

## Step 5: Aged Debt Review & Bad Debt Provisioning

### Objective
Identify uncollectable receivables, provision appropriately, and write off with proper approval.

### Provisioning Policy

| Age of Debt | Provision Rate | Rationale |
|---|---|---|
| 61–90 days overdue | 10% | Elevated collection risk |
| 91–120 days overdue | 25% | Significant default risk |
| 121–180 days overdue | 50% | High probability of loss |
| > 180 days overdue | 100% | Full provision required |

### Write-Off Approval Matrix

| Write-Off Amount | Approval Required |
|---|---|
| < €1,000 | Finance Manager |
| €1,000 – €10,000 | Finance Controller |
| > €10,000 | CFO + Board notification |

### SOX Controls

| Control ID | Control Description | Control Type | Frequency | Owner |
|---|---|---|---|---|
| SOX-BD-01 | AR aging report reviewed and signed off monthly | Detective | Monthly | Finance Controller |
| SOX-BD-02 | Bad debt provision calculated per policy — no override without CFO approval | Preventive | Monthly | Finance Controller |
| SOX-BD-03 | Write-offs approved per matrix and documented in GL with reference | Preventive | Per write-off | Finance Controller / CFO |
| SOX-BD-04 | Recovered debts previously written off posted to income — reviewed by auditors | Detective | Per recovery | Internal Audit |

---

## Step 6: Period-End Close & Reporting

### Month-End O2C Close Checklist

| Task | Owner | Deadline | Sign-Off |
|---|---|---|---|
| AR ledger reconciled to GL | Billing Specialist | Day 2 | Finance Manager |
| All cash applied — suspense cleared | Treasury | Day 1 | Finance Controller |
| Dispute tracker updated — all open items reviewed | Senior Specialist | Day 2 | Finance Manager |
| Bad debt provision calculated and posted | Finance Controller | Day 3 | CFO |
| AR aging report produced and distributed | Finance Manager | Day 3 | Finance Controller |
| Collections effectiveness KPI reported | Senior Specialist | Day 4 | Finance Manager |
| DSO calculated and reported | Finance Controller | Day 4 | CFO |
| O2C dashboard updated | Finance Manager | Day 5 | Finance Controller |

---

## Segregation of Duties Matrix

| Activity | Initiator | Approver | Reviewer | Prohibited Combination |
|---|---|---|---|---|
| Invoice creation | Billing Specialist | Senior Specialist | Finance Manager | Initiator ≠ Approver |
| Cash receipt | Treasury | — | Finance Controller | Receiver ≠ Applier |
| Cash application | Billing Specialist | Senior Specialist | Finance Controller | Same as receipt |
| Credit note | Billing Specialist | Finance Manager | Finance Controller | Initiator ≠ Approver |
| Write-off | Finance Manager | Finance Controller | CFO | None in chain ≠ initiator |
| Dispute closure | Billing Specialist | Finance Manager | — | Initiator ≠ Approver |

---

## Key Performance Indicators

| KPI | Target | Measurement | Frequency |
|---|---|---|---|
| DSO (Days Sales Outstanding) | ≤ 45 days | AR / (Revenue / Days) | Monthly |
| Collections Effectiveness | ≥ 92% | Collected / Collectable | Monthly |
| Bad Debt Ratio | ≤ 2% | Bad Debt Provision / Total AR | Monthly |
| Cash Application Rate (T+1) | ≥ 95% | Same-day matched / Total receipts | Daily |
| Dispute Resolution SLA | ≥ 90% on time | Disputes resolved on time / Total | Weekly |
| AR > 90 days | ≤ 5% of total AR | 90+ AR / Total AR | Monthly |

---

## Document Control

| Version | Date | Author | Changes |
|---|---|---|---|
| 1.0 | 2024-Q4 | Preston Rodrigues | Initial version |

*This document should be reviewed annually or following any material change to O2C processes, systems, or regulatory requirements.*
