[All projects](../../README.md) · [Python source](demo.py) · [Sample output](../../results.txt)

# In-Database ML & Automated Model Lifecycle

**Professional experience**  
 Oracle | HeatWave AutoML technical work and published learning

**Which model performs best on unseen examples?**

Four-fold cross-validation selects a classifier before the held-out test set is scored.

## Business challenge

Moving data out of operational platforms for training can introduce cost, latency and governance complexity.

## Professional contribution

Authored technical material on banking outlier/anomaly detection with Oracle MySQL HeatWave AutoML and explored automated training, inference and model lifecycle workflows, including database-connected analytics dashboards.

## Reference architecture

[![HeatWave AutoML reference architecture](architecture.svg)](architecture.svg)

## End-to-end workflow

Model selection uses training folds. The held-out set provides a separate assessment of the selected model.

[![HeatWave AutoML workflow and decision paths](workflow.svg)](workflow.svg)

<details>
<summary>Read the workflow as text</summary>

| From | Condition | Next step |
| --- | --- | --- |
| Start | — | Reserve a test set |
| Reserve a test set | — | Compare candidates on training folds |
| Compare candidates on training folds | — | Select best validation score |
| Select best validation score | — | Refit selected model |
| Refit selected model | — | Evaluate on untouched test data |
| Evaluate on untouched test data | — | Meets requirements? |
| Meets requirements? | Yes | Register for inference |
| Meets requirements? | No | Review model limitations |
| Register for inference | — | End |
| Review model limitations | — | End |

</details>

## How the local demo works

A local model-selection illustration compares two classifiers using training-only cross-validation and evaluates the selected model once on a synthetic holdout. This is not a MySQL HeatWave service call or a reproduction of proprietary AutoML.

**Tools used at work**  
 Oracle MySQL HeatWave AutoML, in-database ML, analytics dashboards.

**Local example**  
scikit-learn model selection.

From the repository root:

```bash
python projects/10-heatwave-automl/demo.py
```

Install the repository's requirements first for the projects that use scikit-learn.

## Evaluation and operational considerations

Track cross-validation error, held-out performance, inference latency, reproducibility, model metadata and data governance.

*This educational example uses synthetic data. Its metrics apply only to this demo.*
