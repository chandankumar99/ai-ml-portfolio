import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

def main():
    rng = np.random.default_rng(22)
    t = np.arange(120)
    sales = 100 + 1.0*t + 16*np.sin(2*np.pi*t/12) + rng.normal(0, 5, len(t))
    idx = np.arange(12, len(t))
    # Rolling one-step forecast; each feature uses only data available before t.
    x = np.column_stack([idx, np.sin(2*np.pi*idx/12), np.cos(2*np.pi*idx/12),
                         sales[idx-1], sales[idx-12]])
    y = sales[idx]
    cut = int(.8*len(idx))
    model = LinearRegression().fit(x[:cut], y[:cut])
    prediction = model.predict(x[cut:])
    baseline = sales[idx[cut:]-12]
    for name, pred in [("linear", prediction), ("seasonal naive", baseline)]:
        print(name, "synthetic holdout MAE:", round(mean_absolute_error(y[cut:], pred), 2),
              "RMSE:", round(mean_squared_error(y[cut:], pred)**.5, 2))
if __name__ == "__main__":
    main()
