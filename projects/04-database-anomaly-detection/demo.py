import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.metrics import precision_score, recall_score

def main():
    rng = np.random.default_rng(42)
    center = [45, 50, 4, 100]  # CPU%, memory%, I/O wait%, connections
    scale = [7, 6, 1.0, 12]
    normal_train = rng.normal(center, scale, size=(750, 4))
    normal_test = rng.normal(center, scale, size=(210, 4))
    faults = rng.normal([85, 82, 15, 210], [4, 5, 3, 18], size=(40, 4))
    model = IsolationForest(contamination=0.03, random_state=42).fit(normal_train)
    predicted = (model.predict(np.vstack((normal_test, faults))) == -1).astype(int)
    actual = np.r_[np.zeros(len(normal_test)), np.ones(len(faults))]
    print("Synthetic test — precision:", round(precision_score(actual, predicted, zero_division=0), 3),
          "recall:", round(recall_score(actual, predicted, zero_division=0), 3))
if __name__ == "__main__":
    main()
