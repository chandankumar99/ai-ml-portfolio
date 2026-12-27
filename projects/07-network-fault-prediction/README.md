[All projects](../../README.md) · [Python source](demo.py) · [Sample output](../../results.txt)

# Telecom ML: Network Fault Prediction

**Professional experience**  
 Oracle | Production ML use case

**How many faults can a team catch within an alert budget?**

A classifier scores future fault risk from earlier telemetry. The validation set determines a threshold for a 15% review budget.

## Business challenge

Network teams need early indications of fault risk from signals such as latency, packet loss and utilization.

## Professional contribution

Built and deployed ML models for network fault prediction in enterprise ML engagements. The exact network feature set and trained model remain confidential.

## Reference architecture

[![Network fault prediction reference architecture](architecture.svg)](architecture.svg)

## End-to-end workflow

Only earlier measurements enter each prediction. Future fault labels are used for training and evaluation.

[![Network fault prediction workflow and decision paths](workflow.svg)](workflow.svg)

<details>
<summary>Read the workflow as text</summary>

| From | Condition | Next step |
| --- | --- | --- |
| Start | — | Build features before each event |
| Build features before each event | — | Label the future fault window |
| Label the future fault window | — | Split history chronologically |
| Split history chronologically | — | Fit model and tune alert cutoff |
| Fit model and tune alert cutoff | — | Score later telemetry |
| Score later telemetry | — | High risk? |
| High risk? | Yes | Prioritize investigation |
| High risk? | No | Continue monitoring |
| Prioritize investigation | — | End |
| Continue monitoring | — | End |

</details>

## How the local demo works

A random forest classifier trained on synthetic pre-event telemetry, with chronological holdout evaluation, for an illustrative future-fault label.

**Tools used at work**  
 enterprise predictive analytics.

**Local example**  
NumPy and scikit-learn RandomForestClassifier.

From the repository root:

```bash
python projects/07-network-fault-prediction/demo.py
```

Install the repository's requirements first for the projects that use scikit-learn.

## Evaluation and operational considerations

Measure recall at a fixed alert budget, average precision, time to detection and false-alert cost. Ensure features predate the prediction target.

*This educational example uses synthetic data. Its metrics apply only to this demo.*
