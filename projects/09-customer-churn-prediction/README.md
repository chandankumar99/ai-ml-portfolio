[All projects](../../README.md) · [Python source](demo.py) · [Sample output](../../results.txt)

# Telecom ML: Customer Churn Prediction

**Professional experience**  
 Oracle | Production ML use case

**Who is most likely to leave a telecom service?**

A weighted classifier ranks synthetic subscribers. Average precision summarizes how well the model identifies churners across thresholds.

## Business challenge

A retention team needs to identify customers at risk of leaving and prioritize outreach while monitoring false positives.

## Professional contribution

Built and deployed ML models for customer churn analysis. Supervised binary classification and imbalance handling were discussed. Specific production algorithms and impact metrics are not asserted.

## Reference architecture

[![Customer churn prediction reference architecture](architecture.svg)](architecture.svg)

## End-to-end workflow

A ranking helps allocate outreach capacity. Measuring the effect of outreach requires a separate evaluation.

[![Customer churn prediction workflow and decision paths](workflow.svg)](workflow.svg)

<details>
<summary>Read the workflow as text</summary>

| From | Condition | Next step |
| --- | --- | --- |
| Start | — | Define the churn horizon |
| Define the churn horizon | — | Build customer features |
| Build customer features | — | Split data and train classifier |
| Split data and train classifier | — | Evaluate on held-out customers |
| Evaluate on held-out customers | — | Rank churn risk |
| Rank churn risk | — | Within outreach capacity? |
| Within outreach capacity? | Yes | Review for outreach |
| Within outreach capacity? | No | Monitor remaining customers |
| Review for outreach | — | End |
| Monitor remaining customers | — | End |

</details>

## How the local demo works

A logistic-regression classifier on synthetic customer-level features, with stratified train/test split and class weighting. Scores illustrate the method, not real customer outcomes.

**Tools used at work**  
 enterprise telecom ML.

**Local example**  
NumPy and scikit-learn LogisticRegression.

From the repository root:

```bash
python projects/09-customer-churn-prediction/demo.py
```

Install the repository's requirements first for the projects that use scikit-learn.

## Evaluation and operational considerations

Measure ROC-AUC, average precision, recall at outreach capacity, calibration and incremental retention through controlled experiments.

*This educational example uses synthetic data. Its metrics apply only to this demo.*
