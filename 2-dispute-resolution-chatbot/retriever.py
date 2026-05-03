"""
Simple TF-IDF Retriever
=======================
Lightweight retrieval engine using TF-IDF cosine similarity.
No external vector DB required — runs entirely in-memory.
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


class SimpleRetriever:
    def __init__(self, knowledge_base: list):
        self.kb = knowledge_base
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))

        # Build corpus: combine keywords + content for better retrieval
        corpus = []
        for item in knowledge_base:
            keywords_str = " ".join(item.get("keywords", []))
            corpus.append(f"{keywords_str} {item['content']}")

        self.tfidf_matrix = self.vectorizer.fit_transform(corpus)

    def search(self, query: str, top_k: int = 3) -> list:
        """Return top_k most relevant KB articles for a query."""
        query_vec = self.vectorizer.transform([query])
        scores = cosine_similarity(query_vec, self.tfidf_matrix).flatten()
        top_indices = np.argsort(scores)[::-1][:top_k]

        results = []
        for idx in top_indices:
            if scores[idx] > 0.01:  # Minimum relevance threshold
                results.append({
                    **self.kb[idx],
                    "relevance_score": round(float(scores[idx]), 4)
                })
        return results
