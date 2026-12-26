import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import average_precision_score, recall_score

def main():
    rng = np.random.default_rng(19)
    x = rng.normal(size=(2400, 3))  # pre-event normalized latency, loss and utilization
    p = 1/(1+np.exp(-(-2 + 1.1*x[:,0] + .9*x[:,1] + .6*x[:,2])))
    y = rng.binomial(1, p)  # synthetic future fault labels
    train, val = 1440, 1920
    model = RandomForestClassifier(n_estimators=100, min_samples_leaf=8, random_state=19, class_weight="balanced")
    model.fit(x[:train], y[:train])
    threshold = np.quantile(model.predict_proba(x[train:val])[:,1], .85)
    scores = model.predict_proba(x[val:])[:,1]
    print("Synthetic chronological test — AP:", round(average_precision_score(y[val:], scores), 3),
          "recall:", round(recall_score(y[val:], scores >= threshold, zero_division=0), 3))
if __name__ == "__main__":
    main()
