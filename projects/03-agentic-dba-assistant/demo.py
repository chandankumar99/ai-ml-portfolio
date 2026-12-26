"""A read-only mock agent: no live database connection or arbitrary SQL."""
import json

DATA = {
    "mysql": {"health": {"status": "up"}, "performance": {"active_sessions": 16}},
    "postgresql": {"health": {"status": "up"}, "performance": {"active_sessions": 21}},
    "mongodb": {"health": {"status": "up"}, "performance": {"connections": 38}},
    "redis": {"health": {"status": "up"}, "performance": {"connected_clients": 11}},
    "cassandra": {"health": {"status": "up"}, "performance": {"pending_tasks": 3}},
}

def ask(question: str, engine: str):
    if engine.lower() not in DATA:
        return {"status": "unsupported_engine"}
    q = question.strip().lower().rstrip("?")
    intents = {"check health": "health", "is the database healthy": "health",
               "show performance": "performance", "show active sessions": "performance"}
    intent = intents.get(q)
    if intent is None:
        return {"status": "refused", "reason": "Request is outside the read-only intent allowlist."}
    return {"status": "ok", "tool": f"{engine.lower()}.{intent}",
            "evidence": DATA[engine.lower()][intent], "source": "synthetic mock adapter"}

if __name__ == "__main__":
    for question, engine in [("check health", "postgresql"), ("show performance", "mongodb"), ("drop database", "mysql")]:
        print(json.dumps(ask(question, engine), indent=2))
