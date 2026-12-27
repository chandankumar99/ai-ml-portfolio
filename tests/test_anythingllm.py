import unittest
from datetime import date
from test_guardrails import load


class AnythingLLMExamples(unittest.TestCase):
    def test_incident_boundaries_and_duplicates(self):
        answer = load("02-rag-alert-intelligence").answer
        result = answer("How many incidents happened last year?", date(2026, 4, 10))
        self.assertEqual(result["evidence"], ["I101", "I102", "I103"])
        self.assertEqual(result["count"], 3)
        self.assertEqual(answer("Count incidents last year", date(2025, 1, 3))["count"], 1)
        self.assertEqual(answer("Count alerts last year", date(2026, 1, 1))["count"], 5)
        self.assertEqual(answer("Count incidents last week")["route"], "clarify")

    def test_engine_specific_questions(self):
        ask = load("03-agentic-dba-assistant").ask
        for name, q, expected in [
            ("postgresql", "How many sessions are active?", {"active_sessions": 21}),
            ("mongodb", "How many connections are open?", {"connections": 38}),
            ("redis", "How many clients are connected?", {"connected_clients": 11}),
        ]:
            self.assertEqual(ask(q, name)["evidence"], expected)
        self.assertEqual(ask("How many sessions are active?", "redis")["status"], "refused")
