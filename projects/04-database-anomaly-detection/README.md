[All projects](../../README.md) · [Python source](demo.py) · [Sample output](../../results.txt)

# Database & Infrastructure Anomaly Detection

**Professional experience**  
 Jio | Unsupervised ML initiative

**Which combinations of metrics merit an investigation?**

An Isolation Forest learns from 750 baseline samples and scores 250 new samples.

## Business challenge

Static thresholds do not capture unusual combinations of operational metrics. Early anomaly detection can help DBAs prioritize investigation.

## Professional contribution

Developed anomaly detection solutions for MongoDB and Neo4j using operational signals and unsupervised ML. I deployed unsupervised ML models in production. The demo below uses a separate synthetic dataset and an illustrative model.

## Reference architecture

[![Database anomaly detection reference architecture](architecture.svg)](architecture.svg)

## End-to-end workflow

A flagged window triggers investigation. Reviewers compare the alert with operational evidence before assigning a cause.

[![Database anomaly detection workflow and decision paths](workflow.svg)](workflow.svg)

<details>
<summary>Read the workflow as text</summary>

| From | Condition | Next step |
| --- | --- | --- |
| Start | — | Collect comparable time windows |
| Collect comparable time windows | — | Fit baseline on normal history |
| Fit baseline on normal history | — | Score new observations |
| Score new observations | — | Anomalous? |
| Anomalous? | Yes | Flag for investigation |
| Anomalous? | No | Track normal activity |
| Flag for investigation | — | Evaluate false alarms and drift |
| Track normal activity | — | Evaluate false alarms and drift |
| Evaluate false alarms and drift | — | End |

</details>

## How the local demo works

Isolation Forest trained on synthetic baseline data and evaluated on simulated telemetry. Prints held-out precision and recall. Model and data are illustrative.

**Tools used at work**  
 MongoDB, Neo4j and unsupervised ML.

**Local example**  
NumPy, scikit-learn IsolationForest.

From the repository root:

```bash
python projects/04-database-anomaly-detection/demo.py
```

Install the repository's requirements first for the projects that use scikit-learn.

## Evaluation and operational considerations

Check precision, recall, false-alert rate by database, drift, and time-to-detect. Treat anomalies as candidates for investigation, not proven faults.

*This educational example uses synthetic data. Its metrics apply only to this demo.*
