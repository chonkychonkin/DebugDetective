"""Lightweight RAG: document loader + TF-IDF vector index (cosine similarity)."""
import re
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class KnowledgeBase:
    def __init__(self, folder="knowledge"):
        self.chunks = []
        for path in sorted(Path(folder).glob("*.md")):
            for part in re.split(r"\n(?=## )", path.read_text(encoding="utf-8")):
                part = part.strip()
                if len(part) < 40:
                    continue
                title = part.splitlines()[0].lstrip("# ").strip()
                self.chunks.append({"source": path.name, "title": title, "text": part})
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), sublinear_tf=True)
        self.matrix = self.vectorizer.fit_transform([c["text"] for c in self.chunks])

    def search(self, query, k=3, min_score=0.05):
        if not self.chunks or not query.strip():
            return []
        scores = cosine_similarity(self.vectorizer.transform([query]), self.matrix)[0]
        ranked = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:k]
        return [{**self.chunks[i], "score": round(float(scores[i]), 3)}
                for i in ranked if scores[i] >= min_score]
