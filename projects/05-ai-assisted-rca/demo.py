"""Correlate synthetic UTC events; correlation is not proof of causation."""
from datetime import datetime, timedelta, timezone
import json

EVENTS = [
    ("E1", "2025-01-01T04:59:40+00:00", "host", "memory pressure"),
    ("E2", "2025-01-01T04:59:50+00:00", "host", "swap activity elevated"),
    ("E3", "2025-01-01T05:00:01+00:00", "mongodb", "service unavailable"),
    ("E4", "2025-01-01T05:00:20+00:00", "mongodb", "connection errors"),
    ("E5", "2025-01-01T07:00:00+00:00", "host", "unrelated disk warning"),
]

def analyze(incident_time):
    start, end = incident_time - timedelta(minutes=2), incident_time + timedelta(minutes=2)
    window = [e for e in EVENTS if start <= datetime.fromisoformat(e[1]) <= end]
    window.sort(key=lambda e: datetime.fromisoformat(e[1]))
    memory = [e[0] for e in window if "memory pressure" in e[3] or "swap" in e[3]]
    return {"timeline": window,
            "candidate": "Memory pressure may have contributed" if memory else "Insufficient evidence",
            "supporting_evidence": memory,
            "confidence": "unconfirmed",
            "next_checks": ["Verify kernel OOM or service exit evidence", "Rule out independent service failure", "Validate exact affected process"]}

if __name__ == "__main__":
    print(json.dumps(analyze(datetime(2025, 1, 1, 5, 0, tzinfo=timezone.utc)), indent=2))
