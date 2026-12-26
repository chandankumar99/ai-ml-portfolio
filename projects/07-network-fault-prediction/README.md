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

1. Collect timestamped network telemetry
2. Create pre-event features and future fault labels
3. Train classifier with temporal splits
4. Score risk and prioritize monitoring
5. Evaluate drift and operational lead time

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
