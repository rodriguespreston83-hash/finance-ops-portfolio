# Finance Operations Portfolio — Preston Rodrigues

> A portfolio of 7 applied projects demonstrating Finance Operations expertise combined with AI, automation, and data analytics skills — built to directly address the requirements of senior Finance Operations roles (e.g. Meta Finance Operations Lead, EMEA).

---

## Projects

| # | Project | Type | Key Skills |
|---|---|---|---|
| 1 | [AI Collections Prioritization Tool](./1-collections-prioritization/) | Python + Claude API | Risk scoring, LLM integration, prompt engineering |
| 2 | [Dispute Resolution Chatbot](./2-dispute-resolution-chatbot/) | Python + RAG + Claude API | RAG, TF-IDF retrieval, O2C domain knowledge |
| 3 | [Cash Application Automation Engine](./3-cash-application-automation/) | Python + ML | Rule-based + ML matching, SOX audit trail, reconciliation |
| 4 | [O2C KPI Dashboard](./4-o2c-kpi-dashboard/) | Python + Plotly | AR aging, DSO, bad debt ratio, predictive risk flags |
| 5 | [FX / Revenue Risk Monitor](./5-fx-revenue-monitor/) | Python + Live API | FX exposure, VaR calculation, EMEA portfolio analytics |
| 6 | [SOX-Ready O2C Workflow Docs](./6-sox-workflow-docs/) | Documentation | SOX controls, segregation of duties, audit readiness |
| 7 | [AI Governance Framework](./7-ai-governance-framework/) | Documentation | Responsible AI, bias mitigation, LLM governance, EU AI Act |

---

## How This Maps to Finance Operations Requirements

| Requirement | Covered By |
|---|---|
| AR aging, bad debt ratio, collections effectiveness KPIs | Projects 4, 1 |
| AI-driven collections prioritisation | Project 1 |
| Cash application and receipt matching automation | Project 3 |
| Dispute resolution | Project 2 |
| FX/currency exposure awareness | Project 5 |
| SOX compliance and audit-ready documentation | Projects 6, 3 |
| AI/ML deployment in finance context | Projects 1, 2, 3 |
| Prompt engineering and LLM tooling | Projects 1, 2 |
| Responsible AI / governance practices | Project 7 |
| Predictive analytics and risk monitoring | Projects 4, 5 |

---

## Background

**Preston Rodrigues** — Finance Operations professional with 5+ years across:
- **Marsh McLennan** (Senior Specialist) — O2C, premium billing, collections, reconciliation across UK/Europe/LatAm
- **Prepay Power** (Customer Experience Advisor) — Billing, tariff analysis, energy operations, Dublin

**Education:** MBA in Finance, 2:1 — Dublin Business School (2026)  
**Qualifications:** APA Insurance (CIP 01: 97%, CIP 02: 95%)

📧 rodriguespreston83@gmail.com  
🔗 [linkedin.com/in/preston-rodrigues](https://www.linkedin.com/in/preston-rodrigues)

---

## Quick Start

Each project folder contains its own `README.md` with setup instructions. Most require only:

```bash
pip install -r requirements.txt
python <main_script>.py
```

Projects 1 and 2 optionally use the Claude API for AI features:
```bash
export ANTHROPIC_API_KEY=your_key_here
```

Projects 6 and 7 are documentation-only — read directly on GitHub.

---

## Repository Structure

```
finance-ops-portfolio/
├── README.md                              ← You are here
├── 1-collections-prioritization/
│   ├── app.py
│   ├── risk_scorer.py
│   ├── report_generator.py
│   ├── generate_sample_data.py
│   └── README.md
├── 2-dispute-resolution-chatbot/
│   ├── chatbot.py
│   ├── knowledge_base.py
│   ├── retriever.py
│   └── README.md
├── 3-cash-application-automation/
│   ├── engine.py
│   ├── rule_matcher.py
│   ├── ml_matcher.py
│   ├── audit_logger.py
│   ├── generate_sample_data.py
│   └── README.md
├── 4-o2c-kpi-dashboard/
│   ├── dashboard.py
│   └── README.md
├── 5-fx-revenue-monitor/
│   ├── monitor.py
│   └── README.md
├── 6-sox-workflow-docs/
│   ├── O2C_SOX_Workflow_Documentation.md
│   └── README.md
└── 7-ai-governance-framework/
    ├── AI_Governance_Framework_Finance_Ops.md
    └── README.md
```
