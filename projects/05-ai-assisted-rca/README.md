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

[![Offline root cause analysis reference architecture](architecture.svg)](architecture.svg)

## End-to-end workflow

Keep the incident timeline separate from causal conclusions. The report records uncertainty and the checks needed to resolve it.

[![Offline root cause analysis workflow and decision paths](workflow.svg)](workflow.svg)

<details>
<summary>Read the workflow as text</summary>

| From | Condition | Next step |
| --- | --- | --- |
| Start | — | Match the host and normalize time |
| Match the host and normalize time | — | Select incident window |
| Select incident window | — | Correlate database and OS events |
| Correlate database and OS events | — | Supporting evidence? |
| Supporting evidence? | Yes | Rank plausible causes |
| Supporting evidence? | No | Mark cause unresolved |
| Rank plausible causes | — | List missing checks for the DBA |
| Mark cause unresolved | — | List missing checks for the DBA |
| List missing checks for the DBA | — | End |

</details>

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
