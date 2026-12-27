"""Offline Excel example. The workbook and all records are synthetic."""
from datetime import date
from io import BytesIO
import json
import re

from openpyxl import Workbook, load_workbook
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SAMPLE = [
    ("I100", "incident", date(2024, 12, 31), "redis", "Memory pressure"),
    ("I101", "incident", date(2025, 1, 1), "mongodb", "Service stopped after memory pressure"),
    ("I101", "incident", date(2025, 1, 1), "mongodb", "Follow-up on service recovery"),
    ("I102", "incident", date(2025, 6, 15), "postgresql", "Replica lag"),
    ("I103", "incident", date(2025, 12, 31), "redis", "Client connection failures"),
    ("I104", "incident", date(2026, 1, 1), "mongodb", "Storage issue"),
    ("A001", "alert", date(2025, 1, 1), "mongodb", "Service stopped"),
    ("A002", "alert", date(2025, 6, 15), "postgresql", "Replica lag after write burst"),
    ("A003", "alert", date(2025, 8, 16), "mongodb", "High connections"),
    ("A004", "alert", date(2025, 10, 1), "mysql", "High CPU"),
    ("A005", "alert", date(2025, 11, 1), "redis", "Memory pressure"),
    ("A006", "alert", date(2026, 1, 1), "mongodb", "Storage warning"),
]
FIELDS = ("id", "kind", "opened", "engine", "message")


def workbook_rows():
    book = Workbook()
    book.active.append(FIELDS)
    for row in SAMPLE:
        book.active.append(row)
    data = BytesIO()
    book.save(data)
    data.seek(0)
    source = load_workbook(data, read_only=True, data_only=True)
    rows = source.active.values
    header = next(rows)
    records = [dict(zip(header, row)) for row in rows]
    source.close()
    return records


def answer(question, as_of=None):
    rows = workbook_rows()
    q = question.lower().strip().rstrip("?")
    if re.search(r"\b(count|how many|number of)\b", q):
        match = re.fullmatch(
            r"(?:how many|count|number of) (?:(mongodb|postgresql|redis|mysql) )?"
            r"(incidents?|alerts?)(?: (?:happened|occurred|were opened))?( last year)?", q)
        if not match:
            return {"route": "clarify", "reason": "Unsupported filter or time period"}
        engine, kind, last = match.groups()
        year = (as_of or date.today()).year - 1 if last else None
        ids = sorted({r["id"] for r in rows if r["kind"] == kind.rstrip("s")
                      and (not engine or r["engine"] == engine)
                      and (not last or r["opened"].year == year)})
        return {"route": "structured", "calendar_year": year, "count": len(ids), "evidence": ids}
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform([r["engine"] + " " + r["message"] for r in rows])
    scores = cosine_similarity(vectorizer.transform([q]), matrix)[0]
    ranked = sorted(zip(scores, rows), key=lambda pair: pair[0], reverse=True)
    return {"route": "retrieval", "evidence": [
        {"id": r["id"], "message": r["message"]} for score, r in ranked[:3] if score > 0]}


if __name__ == "__main__":
    for query in ("How many incidents happened last year?", "How many MongoDB alerts?",
                  "MongoDB service memory pressure"):
        print(query, json.dumps(answer(query, date(2026, 12, 27)), indent=2))
