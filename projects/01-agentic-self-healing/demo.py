"""Safe, deterministic simulation of an alert-triggered agent workflow."""
from dataclasses import dataclass, asdict
import json

@dataclass(frozen=True)
class Evidence:
    target_verified: bool
    service_running: bool | None
    storage_healthy: bool
    recovery_authorized: bool
    recovery_succeeds: bool

def investigate(alert: str, evidence: Evidence) -> dict:
    result = {"alert": alert, "evidence": asdict(evidence), "action": "none"}
    if not evidence.target_verified or evidence.service_running is None:
        return result | {"outcome": "escalate", "reason": "Target or service state unresolved"}
    if alert != "service_crash":
        return result | {"outcome": "diagnose_only", "reason": "No restart policy for this alert"}
    if evidence.service_running:
        return result | {"outcome": "diagnose_only", "reason": "Service already healthy; do not restart"}
    if not evidence.storage_healthy or not evidence.recovery_authorized:
        return result | {"outcome": "escalate", "reason": "Recovery preconditions or authorization failed"}
    # Mock execution only. No real shell commands, credentials or endpoints.
    return result | {
        "action": "simulate_start",
        "outcome": "validated_recovery" if evidence.recovery_succeeds else "escalate",
        "post_check": "healthy" if evidence.recovery_succeeds else "unhealthy",
    }

if __name__ == "__main__":
    cases = [
        ("service_crash", Evidence(True, False, True, True, True)),
        ("service_crash", Evidence(True, True, True, True, True)),
        ("service_crash", Evidence(False, None, True, True, True)),
        ("fatal_error", Evidence(True, True, True, True, True)),
        ("service_crash", Evidence(True, False, True, False, True)),
        ("service_crash", Evidence(True, False, True, True, False)),
    ]
    for alert, evidence in cases:
        print(json.dumps(investigate(alert, evidence), indent=2))
