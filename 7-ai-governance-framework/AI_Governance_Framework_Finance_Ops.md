# AI Governance Framework for Finance Operations

**Author:** Preston Rodrigues  
**Version:** 1.0  
**Scope:** AI and automation tools deployed within Finance Operations (O2C, AR, Collections, Dispute Resolution)  
**Classification:** Internal Policy Reference

---

## 1. Purpose & Scope

This framework establishes governance standards for the responsible design, deployment, and ongoing monitoring of AI and automation tools within Finance Operations. It addresses the unique risks of applying AI to financial processes — where errors can affect revenue, client relationships, regulatory compliance, and audit integrity.

**In scope:**
- AI-assisted collections prioritisation tools
- Automated cash application and receipt matching engines
- Dispute resolution chatbots and recommendation systems
- Predictive risk scoring models (credit, bad debt, breach likelihood)
- LLM-based workflow assistants and prompt-driven tools
- No-code/low-code automation platforms (e.g. Power Automate, Zapier)

**Out of scope:**
- Enterprise ERP systems (SAP, Oracle) — governed separately
- HR/people analytics tools
- Customer-facing AI (governed by Product/Legal)

---

## 2. Guiding Principles

| Principle | Description |
|---|---|
| **Human in the loop** | High-stakes decisions (write-offs, legal escalation, credit limits > €50k) always require human approval regardless of AI recommendation |
| **Explainability** | Every AI output must be interpretable — black-box models are not acceptable for financial decisions without an explainability layer |
| **Auditability** | All AI-driven actions must generate an audit trail sufficient for SOX and internal audit purposes |
| **Accuracy over speed** | In Finance Operations, a wrong automated decision is worse than a slow manual one — quality thresholds are non-negotiable |
| **Bias awareness** | Models must be tested for systematic bias across client segments, regions, and currencies before deployment |
| **Minimum data use** | AI tools should use only the data necessary for the task — no unnecessary access to sensitive client financial records |

---

## 3. AI Risk Classification

Before deploying any AI tool, it must be classified under this framework:

| Risk Tier | Criteria | Examples | Governance Level |
|---|---|---|---|
| **Tier 1 — High Risk** | Directly influences financial decisions > €10k, client-facing outputs, SOX-controlled processes | Credit limit recommendations, write-off automation, legal escalation triggers | Full governance review, CFO sign-off, quarterly audit |
| **Tier 2 — Medium Risk** | Supports decisions, outputs reviewed by human before action, internal use only | Collections prioritisation scoring, dispute classification, outreach script generation | Finance Manager sign-off, monthly review |
| **Tier 3 — Low Risk** | Fully automated, low-value, easily reversible, no client impact | Payment reminders, data formatting, report generation | Standard change management, quarterly review |

---

## 4. Pre-Deployment Checklist

Before any AI tool goes live in Finance Operations, the following must be completed and signed off:

### 4.1 Data Quality Assessment
- [ ] Input data sources identified and documented
- [ ] Data completeness assessed (missing values, nulls, gaps)
- [ ] Data freshness confirmed (stale training data flagged)
- [ ] PII and sensitive financial data handled per GDPR requirements
- [ ] Data lineage documented from source to model input

### 4.2 Model Performance Review
- [ ] Accuracy, precision, and recall benchmarked on holdout test set
- [ ] Performance thresholds defined (e.g. minimum 90% accuracy for cash matching)
- [ ] False positive and false negative rates assessed for business impact
- [ ] Model performance compared to existing manual process baseline
- [ ] Confidence thresholds set — items below threshold routed to human review

### 4.3 Bias & Fairness Assessment
- [ ] Model outputs tested across client segments (size, region, sector, currency)
- [ ] No systematic under/over-scoring of specific client groups
- [ ] Training data reviewed for historical bias (e.g. if trained on biased collections data)
- [ ] Fairness metrics documented (demographic parity, equal opportunity where relevant)

### 4.4 Explainability Review
- [ ] Model can produce human-readable explanation for each output (e.g. feature importance)
- [ ] Finance team can understand and challenge model recommendations
- [ ] Documentation of model logic available for internal auditors

### 4.5 Control & Audit Trail
- [ ] Every AI decision logged with: timestamp, input data, output, confidence score, model version
- [ ] Audit log is immutable and accessible to Finance Controller and Internal Audit
- [ ] Exception handling documented — what happens when model fails or returns null
- [ ] Rollback plan defined — manual fallback process documented

### 4.6 Sign-Off Requirements

| Tier | Required Approvers |
|---|---|
| Tier 1 | Finance Controller + Head of Compliance + CFO |
| Tier 2 | Finance Manager + Finance Controller |
| Tier 3 | Finance Manager |

---

## 5. Ongoing Monitoring Standards

AI models degrade over time as business conditions change. The following monitoring is mandatory post-deployment:

| Activity | Frequency | Owner | Action if Threshold Breached |
|---|---|---|---|
| Model accuracy review | Monthly | Finance Manager | Retrain or revert to manual |
| False positive / negative rate check | Monthly | Senior Specialist | Adjust confidence threshold |
| Audit trail completeness check | Monthly | Finance Controller | Escalate to Head of Compliance |
| Bias re-assessment | Quarterly | Finance Manager | Retrain on updated data |
| Full model review | Annually | Finance Controller + Compliance | Re-run pre-deployment checklist |
| Incident review (unexpected output) | Per incident | Finance Manager | Root cause + corrective action within 5 days |

### Model Performance Thresholds (Finance Operations)

| Use Case | Minimum Accuracy | Max False Positive Rate | Action if Breached |
|---|---|---|---|
| Cash application matching | 90% | 5% | Suspend automation, revert to manual |
| Collections risk scoring | 80% | 15% | Flag for review, reduce automation scope |
| Dispute classification | 85% | 10% | Human review of all outputs until fixed |
| Credit risk scoring | 85% | 8% | Suspend credit recommendations |

---

## 6. LLM-Specific Governance (Prompt Engineering)

Large Language Models (LLMs) used in Finance Operations (e.g. Claude for outreach scripts, dispute summaries, report generation) require additional controls:

### 6.1 Prompt Design Standards
- All prompts must be version-controlled and stored in a central prompt library
- Prompts must include explicit instructions on tone, scope, and prohibited outputs
- Prompts must be tested against adversarial inputs before deployment
- No prompt should allow the LLM to autonomously take financial actions (send payments, approve invoices) — outputs are recommendations only

### 6.2 Output Quality Controls
- LLM outputs reviewed by a human before any client-facing use
- Hallucination risk mitigated by grounding prompts in retrieved documents (RAG)
- Numeric outputs (amounts, dates, invoice IDs) always validated against source system
- Confidence indicators included where possible ("This is a recommendation — verify before acting")

### 6.3 Data Handling
- No client PII or confidential financial data sent to third-party LLM APIs without data processing agreement in place
- Anonymise or pseudonymise data where possible before API calls
- Confirm API provider's data retention policy — ensure no training on submitted data

### 6.4 Prompt Injection Controls
- User-supplied inputs never injected directly into system prompts without sanitisation
- Outputs reviewed for signs of prompt injection or unexpected instruction-following
- Incident response plan in place for LLM misbehaviour

---

## 7. Incident Response

If an AI tool produces an incorrect, harmful, or unexpected output:

1. **Immediate:** Suspend automated processing for affected workflow — revert to manual
2. **Within 24 hours:** Finance Manager notified, incident logged with full details
3. **Within 3 days:** Root cause analysis completed
4. **Within 5 days:** Corrective action implemented or tool suspended pending fix
5. **Within 10 days:** Post-incident review shared with Finance Controller and Compliance
6. **Audit:** Incident and resolution documented in AI audit log for SOX purposes

---

## 8. Roles & Responsibilities

| Role | Responsibility |
|---|---|
| Finance Manager | Day-to-day oversight of AI tools in O2C; monthly performance reviews; Tier 2/3 approvals |
| Finance Controller | Tier 1 approvals; quarterly governance reviews; audit liaison |
| Senior Specialist | Monitors AI outputs daily; flags anomalies; maintains prompt library |
| Compliance / Legal | Reviews Tier 1 deployments; data handling agreements; regulatory alignment |
| CFO | Tier 1 final sign-off; escalation point for material AI incidents |
| Internal Audit | Annual review of AI audit trails; SOX control testing |

---

## 9. Regulatory Alignment

This framework is designed to align with:

- **SOX Section 404** — AI audit trails support management's assessment of internal controls over financial reporting
- **GDPR** — Minimum data use, right to explanation for automated decisions affecting clients
- **EU AI Act (2024)** — Finance Operations AI tools are assessed against high-risk classification criteria; this framework supports compliance documentation
- **DORA (Digital Operational Resilience Act)** — Incident response and model monitoring standards support operational resilience requirements

---

## 10. Document Control

| Version | Date | Author | Changes |
|---|---|---|---|
| 1.0 | 2024-Q4 | Preston Rodrigues | Initial version |

*Review annually or following material change in AI tooling, regulation, or business model.*
