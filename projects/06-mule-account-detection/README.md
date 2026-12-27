[All projects](../../README.md) · [Python source](demo.py) · [Sample output](../../results.txt)

# Banking ML: Mule Account Risk Detection

**Professional experience**  
 Oracle | Production ML use case

**Which accounts should a human analyst review first?**

A validation set determines a review threshold. A separate test set measures the precision of flagged cases.

## Business challenge

Financial institutions need to identify potentially suspicious account behavior for analyst review without treating a model score as proof of wrongdoing.

## Professional contribution

Built and deployed ML models for mule account detection as part of enterprise AI/ML work. Exact customer data, algorithms, production feature definitions and business KPIs are not disclosed.

## Reference architecture

[![Mule account risk detection reference architecture](architecture.svg)](architecture.svg)

## End-to-end workflow

The review threshold reflects analyst capacity. A risk score alone cannot establish misconduct.

[![Mule account risk detection workflow and decision paths](workflow.svg)](workflow.svg)

<details>
<summary>Read the workflow as text</summary>

| From | Condition | Next step |
| --- | --- | --- |
| Start | — | Build labeled account features |
| Build labeled account features | — | Separate training, validation and test data |
| Separate training, validation and test data | — | Train risk classifier |
| Train risk classifier | — | Set review threshold on validation data |
| Set review threshold on validation data | — | Score held-out accounts |
| Score held-out accounts | — | Above cutoff? |
| Above cutoff? | Yes | Queue for analyst review |
| Above cutoff? | No | Keep in monitoring |
| Queue for analyst review | — | End |
| Keep in monitoring | — | End |

</details>

## How the local demo works

A supervised logistic-regression risk model using synthetic behavioral features and imbalanced synthetic labels. Outputs average precision and recall at a threshold chosen from validation data, never using test labels to choose the threshold.

**Tools used at work**  
 enterprise banking ML and data architecture.

**Local example**  
NumPy and scikit-learn LogisticRegression.

From the repository root:

```bash
python projects/06-mule-account-detection/demo.py
```

Install the repository's requirements first for the projects that use scikit-learn.

## Evaluation and operational considerations

Use precision-recall, review capacity, temporal validation, bias testing and investigation feedback. Never make a real adverse account decision from this example.

*This educational example uses synthetic data. Its metrics apply only to this demo.*
