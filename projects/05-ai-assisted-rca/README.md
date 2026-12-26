[All projects](../../README.md) · [Python source](demo.py) · [Sample output](../../results.txt)

# AI-Assisted Root Cause Analysis from Logs

**Professional experience**  
 Jio | Offline log analysis workflows

**What happened before a database went offline?**

The incident report flags memory pressure as a hypothesis and asks for process exit evidence before attributing cause.

## Business challenge

Database and host logs can be fragmented and use different clocks. Correlating evidence is difficult during incident investigation.

## Professional contribution

Developed offline log analysis workflows for MongoDB and Neo4j, combining database logs, OSWatcher logs and host events to support evidence-driven incident RCA.

## Reference architecture

1. Collect sanitized log exports
2. Normalize timestamps and resource identity
3. Correlate events in an incident window
4. Rank evidence-supported candidate explanations
5. Report uncertainty and missing checks

## How the local demo works

Correlates synthetic database and host events across a UTC time window. Shows a likely memory-pressure candidate and alternative hypotheses with evidence IDs, while clearly distinguishing correlation from causation.

**Tools used at work**  
 MongoDB, Neo4j, database logs, OSWatcher.

**Local example**  
Python datetime, structured log fixtures and rule-based correlation.

From the repository root:

```bash
python projects/05-ai-assisted-rca/demo.py
```

Install the repository's requirements first for the projects that use scikit-learn.

## Evaluation and operational considerations

Check timeline accuracy, evidence coverage, hypothesis ranking, timezone handling and the rate of unsupported RCA claims.

*This educational example uses synthetic data. Its metrics apply only to this demo.*
