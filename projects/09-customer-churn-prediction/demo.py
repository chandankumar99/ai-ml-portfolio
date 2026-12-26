import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score, average_precision_score

def main():
    rng = np.random.default_rng(42)
    x = rng.normal(size=(2500, 4))  # illustrative service and tenure features
    p = 1/(1+np.exp(-(-1.5 - .8*x[:,0] + 1.1*x[:,1] + .7*x[:,2])))
    y = rng.binomial(1, p)
    a, b, c, d = train_test_split(x, y, test_size=.25, random_state=42, stratify=y)
    model = make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced", random_state=42))
    model.fit(a,c); scores = model.predict_proba(b)[:,1]
    print("Synthetic test — ROC-AUC:", round(roc_auc_score(d,scores),3),
          "average precision:", round(average_precision_score(d,scores),3))
if __name__ == "__main__":
    main()
