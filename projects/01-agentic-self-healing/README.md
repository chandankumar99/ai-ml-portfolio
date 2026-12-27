[All projects](../../README.md) · [Python source](demo.py) · [Sample output](../../results.txt)

# Agentic AI Self-Healing for Database Operations

**Professional experience**  
 Jio | Architecture, development and UAT

**When should an agent leave a service alone?**

A crash alert arrives after MongoDB has recovered. The agent records the evidence and leaves the running service alone.

## Business challenge

Database incidents require time-consuming manual triage. A self-healing agent should collect evidence and choose the least risky response, not restart healthy services blindly.

## Professional contribution

Designed alert-triggered AI-agent workflows for MySQL, PostgreSQL, MongoDB and Redis. MongoDB scenarios include service crashes, fatal errors and high connections. The enterprise work integrates MCP-based tooling, database commands, Linux diagnostics, conditional recovery checks and DBA escalation. Service-crash and diagnostic workflows have been tested in UAT.

## Reference architecture

[![Database self-healing reference architecture](architecture.svg)](architecture.svg)

## End-to-end workflow

Start only a verified, stopped service when the recovery policy permits it. Failed checks go to a DBA.

[![Database self-healing workflow and decision paths](workflow.svg)](workflow.svg)

<details>
<summary>Read the workflow as text</summary>

| From | Condition | Next step |
| --- | --- | --- |
| Alert | — | Verify target and service state |
| Verify target and service state | — | State known? |
| State known? | No | Escalate to DBA |
| State known? | Yes | Stopped after a crash? |
| Stopped after a crash? | No | Record evidence only |
| Stopped after a crash? | Yes | Authorized and safe? |
| Authorized and safe? | No | Escalate to DBA |
| Authorized and safe? | Yes | Simulate startup |
| Simulate startup | — | Healthy now? |
| Healthy now? | No | Escalate to DBA |
| Healthy now? | Yes | Log recovery |
| Escalate to DBA | — | End |
| Record evidence only | — | End |
| Log recovery | — | End |

</details>

## How the local demo works

A deterministic local orchestrator simulates a MongoDB service crash, a healthy instance and unresolved evidence. An explicit policy denies recovery unless the service is stopped, the exact target is verified, storage is healthy and recovery is authorized. No real operational commands run.

**Tools used at work**  
 AI agents, MCP, MongoDB/Linux diagnostics, alert-driven playbooks.

**Local example**  
Python standard library and mock tool responses.

From the repository root:

```bash
python projects/01-agentic-self-healing/demo.py
```

Install the repository's requirements first for the projects that use scikit-learn.

## Evaluation and operational considerations

Test safe recovery, refusal to act on healthy services, evidence gaps, unauthorized recovery, failed post-checks and escalation. In real systems measure diagnostic coverage, safe-action rate, false remediation and MTTR against a baseline.

*This educational example uses synthetic data. Its metrics apply only to this demo.*
