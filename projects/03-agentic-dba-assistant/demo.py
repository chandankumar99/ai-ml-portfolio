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
               "show performance": "performance"}
    diagnostic = {
        "postgresql": "how many sessions are active",
        "mysql": "show active sessions",
        "mongodb": "how many connections are open",
        "redis": "how many clients are connected",
    }
    engine = engine.lower()
    if engine in diagnostic:
        intents[diagnostic[engine]] = "performance"
    if engine == "postgresql":
        intents["show active sessions"] = "performance"
    if q not in intents:
        return {"status": "refused", "reason": "No approved diagnostic for this engine and request."}
    intent = intents[q]
    return {"status": "ok", "tool": f"{engine}.{intent}",
            "evidence": DATA[engine][intent], "source": "synthetic mock adapter"}


if __name__ == "__main__":
    for engine, question in [
        ("postgresql", "How many sessions are active?"),
        ("mongodb", "How many connections are open?"),
        ("redis", "How many clients are connected?"),
        ("redis", "Drop database"),
    ]:
        print(question, json.dumps(ask(question, engine), indent=2))
