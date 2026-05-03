# 2. Dispute Resolution Chatbot (RAG-based)

> **Context:** Built from real dispute resolution experience at Prepay Power (energy billing) and Marsh McLennan (insurance premium disputes). Uses Retrieval-Augmented Generation (RAG) to ground AI responses in actual O2C procedures.

## What It Does

1. **Retrieves** relevant billing policies and dispute procedures from a curated knowledge base (TF-IDF similarity)
2. **Generates** step-by-step resolution guidance using Claude API, grounded in retrieved policy context
3. **Maintains** conversation history for multi-turn dispute walkthroughs
4. **Covers** 8 dispute types + 3 billing FAQ categories drawn from real finance operations

## Dispute Types Covered

| ID | Type |
|---|---|
| D001 | Duplicate invoice / double charge |
| D002 | Mid-term cancellation premium dispute |
| D003 | Invoice not received |
| D004 | Incorrect amount / calculation error |
| D005 | Unallocated cash / payment not applied |
| D006 | FX / currency dispute |
| D007 | Aged debt dispute (90+ days) |
| D008 | SOX compliance documentation |

## Architecture

```
User query
    ↓
TF-IDF Retriever → Top 3 relevant KB articles
    ↓
Claude API (with KB context + conversation history)
    ↓
Grounded resolution recommendation
```

## Project Structure

```
2-dispute-resolution-chatbot/
├── chatbot.py          # Main app (interactive + demo modes)
├── knowledge_base.py   # RAG corpus — dispute procedures & FAQs
├── retriever.py        # TF-IDF retrieval engine
├── requirements.txt
└── README.md
```

## Setup & Run

```bash
pip install -r requirements.txt

# Demo mode (scripted examples, requires API key)
export ANTHROPIC_API_KEY=your_key_here
python chatbot.py --demo

# Interactive mode
python chatbot.py

# Offline mode (retrieval only, no API key needed)
python chatbot.py --no-ai
```

## Example Interaction

```
You: A client says they were double charged for the same invoice.

Bot: Based on our Duplicate Invoice Resolution Procedure (D001):

1. Verify both invoices in the billing system — confirm IDs, dates, amounts match.
2. If confirmed: raise a credit note immediately against the later invoice.
3. Notify the client in writing within 24 hours with the credit note reference.
4. Apply the credit within 5 business days.
5. Document root cause (system error, manual entry, integration fault).

Next action: You (Billing Specialist) — verify invoices in system today.
Expected resolution: 3 business days.
Escalate to Finance Manager if > €10,000 or if client threatens escalation.
```

## Skills Demonstrated

- Retrieval-Augmented Generation (RAG) architecture
- TF-IDF vectorisation and cosine similarity retrieval
- Anthropic Claude API with system prompts and conversation history
- Finance Operations domain knowledge (disputes, SOX, O2C)
- Prompt engineering for grounded, policy-aware responses
