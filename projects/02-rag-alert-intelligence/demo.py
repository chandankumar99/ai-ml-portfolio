"""Synthetic RAG retrieval + exact structured aggregation (no LLM required)."""
import json
import re
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

ALERTS = [
    {"id": "A001", "engine": "mongodb", "message": "MongoDB service stopped after memory pressure"},
    {"id": "A002", "engine": "postgresql", "message": "PostgreSQL replica lag after write burst"},
    {"id": "A003", "engine": "mongodb", "message": "MongoDB high connections near limit"},
    {"id": "A004", "engine": "mysql", "message": "MySQL CPU saturation and slow statements"},
    {"id": "A005", "engine": "redis", "message": "Redis memory usage high"},
    {"id": "A006", "engine": "mongodb", "message": "MongoDB fatal error storage diagnostic required"},
]

def answer(question: str):
    q = question.lower()
    engine = next((a for a in sorted({r["engine"] for r in ALERTS})
                   if re.search(r"\b"+re.escape(a)+r"\b", q)), None)
    if re.search(r"\b(count|how many|number of)\b", q):
        rows = [r for r in ALERTS if engine is None or r["engine"] == engine]
        return {"route": "structured", "count": len(rows),
                "by_engine": dict(Counter(r["engine"] for r in rows)), "evidence": [r["id"] for r in rows]}
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform([r["message"] for r in ALERTS])
    sims = cosine_similarity(vectorizer.transform([q]), matrix)[0]
    matches = sorted(zip(sims, ALERTS), key=lambda x: x[0], reverse=True)
    evidence = [{"id": r["id"], "message": r["message"]} for score, r in matches[:3] if score > 0]
    return {"route": "retrieval", "evidence": evidence,
            "note": "Review retrieved evidence; no LLM generation or unsupported inference." if evidence else "No matching evidence."}

if __name__ == "__main__":
    for query in ("How many MongoDB alerts?", "MongoDB service memory pressure", "satellite navigation"):
        print(query, json.dumps(answer(query), indent=2))
