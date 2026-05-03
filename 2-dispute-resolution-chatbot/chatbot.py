"""
Dispute Resolution Chatbot (RAG-based)
=======================================
A retrieval-augmented chatbot trained on billing FAQs and dispute types.
Retrieves relevant policy/procedure context, then generates a resolution
recommendation via Claude API.

Author: Preston Rodrigues
Context: Based on real dispute resolution work at Prepay Power and Marsh McLennan.
"""

import os
import json
import anthropic
import numpy as np
from knowledge_base import DISPUTE_KB, BILLING_FAQS
from retriever import SimpleRetriever


SYSTEM_PROMPT = """You are an expert Finance Operations dispute resolution specialist
with experience across insurance, energy, and B2B billing environments.

Your role:
- Help resolve billing disputes, invoice queries, and payment issues
- Provide clear, step-by-step resolution guidance
- Recommend escalation paths when needed
- Always cite the relevant policy or procedure you're referencing

Tone: Professional, empathetic, solution-focused.
Always end with: next action + who owns it + expected resolution timeframe."""


def build_context(query: str, retriever: SimpleRetriever) -> str:
    """Retrieve relevant KB articles and format as context."""
    results = retriever.search(query, top_k=3)
    if not results:
        return "No specific policy found — apply general dispute resolution principles."
    context_parts = []
    for i, r in enumerate(results, 1):
        context_parts.append(f"[Policy {i} — {r['category']}]\n{r['content']}")
    return "\n\n".join(context_parts)


def chat(query: str, history: list, retriever: SimpleRetriever,
         client: anthropic.Anthropic) -> tuple[str, list]:
    """Single turn of the chatbot."""
    context = build_context(query, retriever)

    # Build messages with history
    messages = history.copy()
    user_message = f"""Context from knowledge base:
---
{context}
---

User query: {query}"""
    messages.append({"role": "user", "content": user_message})

    response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=800,
        system=SYSTEM_PROMPT,
        messages=messages
    )

    assistant_reply = response.content[0].text
    history.append({"role": "user", "content": user_message})
    history.append({"role": "assistant", "content": assistant_reply})
    return assistant_reply, history


def run_demo(client: anthropic.Anthropic, retriever: SimpleRetriever):
    """Run a scripted demo conversation."""
    demo_queries = [
        "A client says they were charged twice for the same invoice. How do I resolve this?",
        "The broker is disputing a premium because the policy was cancelled mid-term. What's the process?",
        "A client hasn't paid for 90 days but claims they never received the invoice. What do I do?",
    ]
    history = []
    print("\n" + "="*60)
    print("DISPUTE RESOLUTION CHATBOT — DEMO MODE")
    print("="*60)
    for query in demo_queries:
        print(f"\n🟦 Query: {query}\n")
        reply, history = chat(query, history, retriever, client)
        print(f"🤖 Response:\n{reply}")
        print("-"*60)


def run_interactive(client: anthropic.Anthropic, retriever: SimpleRetriever):
    """Run interactive CLI chatbot."""
    history = []
    print("\n" + "="*60)
    print("DISPUTE RESOLUTION CHATBOT")
    print("Type 'quit' to exit | 'reset' to clear history")
    print("="*60 + "\n")
    while True:
        try:
            query = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break
        if not query:
            continue
        if query.lower() == "quit":
            break
        if query.lower() == "reset":
            history = []
            print("History cleared.\n")
            continue
        reply, history = chat(query, history, retriever, client)
        print(f"\nBot: {reply}\n")


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Dispute Resolution Chatbot")
    parser.add_argument("--demo", action="store_true", help="Run scripted demo")
    parser.add_argument("--no-ai", action="store_true", help="Offline mode (shows KB only)")
    args = parser.parse_args()

    retriever = SimpleRetriever(DISPUTE_KB + BILLING_FAQS)
    print(f"Knowledge base loaded: {len(DISPUTE_KB + BILLING_FAQS)} articles")

    if args.no_ai:
        print("\n[Offline mode] Retrieval demo:")
        q = "double charged invoice"
        results = retriever.search(q, top_k=2)
        print(f"Query: '{q}'")
        for r in results:
            print(f"  → [{r['category']}] {r['content'][:120]}...")
        return

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise EnvironmentError("Set ANTHROPIC_API_KEY environment variable.")

    client = anthropic.Anthropic(api_key=api_key)

    if args.demo:
        run_demo(client, retriever)
    else:
        run_interactive(client, retriever)


if __name__ == "__main__":
    main()
