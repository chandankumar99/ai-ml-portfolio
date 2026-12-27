[All projects](../../README.md) · [Python source](demo.py) · [Sample output](../../results.txt)

# Automotive Demand Forecasting

**Professional experience**  
 Oracle | Production ML use case and HeatWave forecasting work

**Does a forecast beat last year’s demand?**

On 22 synthetic test months, the model averaged 3.22 units of absolute error. Using the same month last year averaged 12.18 units.

## Business challenge

Forecast demand at branch, item and location level to inform inventory and planning decisions.

## Professional contribution

Worked on sales-quantity forecasting using Oracle MySQL HeatWave ML, considering customer/item/location and branch/item/location segmentation. The discussed architecture used PostgreSQL source data, object storage and HeatWave inference. Customer identity, proprietary data and unverified accuracy figures are excluded.

## Reference architecture

[![Demand forecasting reference architecture](architecture.svg)](architecture.svg)

## End-to-end workflow

This reference design covers data transfer and planning. The local experiment compares rolling one-month forecasts with the same month last year.

[![Demand forecasting workflow and decision paths](workflow.svg)](workflow.svg)

<details>
<summary>Read the workflow as text</summary>

| From | Condition | Next step |
| --- | --- | --- |
| Start | — | Group monthly sales by planning unit |
| Group monthly sales by planning unit | — | Build lag and seasonal features |
| Build lag and seasonal features | — | Reserve the latest months |
| Reserve the latest months | — | Train on earlier months |
| Train on earlier months | — | Compare forecast and seasonal baseline |
| Compare forecast and seasonal baseline | — | Lower test error? |
| Lower test error? | Yes | Share forecast with planners |
| Lower test error? | No | Revisit features and retain baseline |
| Share forecast with planners | — | End |
| Revisit features and retain baseline | — | End |

</details>

## How the local demo works

Synthetic monthly sales data with trend and seasonality. A linear model uses lag and calendar features, evaluates rolling one-step-ahead predictions against a seasonal naive baseline on a chronological holdout.

**Tools used at work**  
 MySQL HeatWave ML, PostgreSQL, OCI Object Storage.

**Local example**  
NumPy and scikit-learn LinearRegression.

From the repository root:

```bash
python projects/08-demand-forecasting/demo.py
```

Install the repository's requirements first for the projects that use scikit-learn.

## Evaluation and operational considerations

Compare MAE and RMSE with seasonal baseline, verify no look-ahead, evaluate by item/location and monitor changing demand.

*This educational example uses synthetic data. Its metrics apply only to this demo.*
