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

1. Prepare features within governed data platform
2. Train candidate models
3. Evaluate and select model
4. Store model and serve inference
5. Visualize predictions and monitor performance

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
