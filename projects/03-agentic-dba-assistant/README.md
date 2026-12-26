[All projects](../../README.md) · [Python source](demo.py) · [Sample output](../../results.txt)

# Multi-Database Agentic DBA Assistant

**Professional experience**  
 Jio | Design and development

**How can one assistant respect different database capabilities?**

“Check health” reads a mock adapter. A request to drop a database is refused.

## Business challenge

DBAs need consistent answers across database engines without exposing unrestricted SQL or shell access to an LLM.

## Professional contribution

Designed database-aware AI assistants for MySQL, PostgreSQL, MongoDB, Redis and Cassandra to answer natural-language questions about health, performance and troubleshooting.

## Reference architecture

1. DBA natural-language request
2. Select database engine and approved diagnostic intent
3. Execute read-only tool through adapter
4. Normalize facts and report evidence
5. Escalate unsupported or mutating requests

## How the local demo works

A mock multi-database diagnostic agent uses allowlisted read-only tools and returns synthetic status and performance metrics. Unknown or destructive requests fail closed. The demonstration uses deterministic routing as a stand-in for an LLM planner.

**Tools used at work**  
 multi-database AI assistants and tool integration.

**Local example**  
Python standard library, mock adapters and an intent allowlist.

From the repository root:

```bash
python projects/03-agentic-dba-assistant/demo.py
```

Install the repository's requirements first for the projects that use scikit-learn.

## Evaluation and operational considerations

Measure intent routing, tool selection accuracy, answer grounding, permission boundaries and refusal of mutating commands.

*This educational example uses synthetic data. Its metrics apply only to this demo.*
