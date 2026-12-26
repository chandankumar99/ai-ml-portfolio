import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import average_precision_score, precision_score, recall_score

def main():
    rng = np.random.default_rng(17)
    x = rng.normal(size=(3000, 4))
    logit = -3 + 1.2*x[:, 0] + .8*x[:, 1] - .4*x[:, 2] + .2*x[:, 3]
    y = rng.binomial(1, 1/(1+np.exp(-logit)))
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=.2, random_state=17, stratify=y)
    x_train, x_val, y_train, y_val = train_test_split(x_train, y_train, test_size=.25, random_state=18, stratify=y_train)
    model = make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced", random_state=17))
    model.fit(x_train, y_train)
    val_scores = model.predict_proba(x_val)[:, 1]
    threshold = float(np.quantile(val_scores, .9))  # illustrative 10% validation review capacity
    scores = model.predict_proba(x_test)[:, 1]
    pred = scores >= threshold
    print("Synthetic test — AP:", round(average_precision_score(y_test, scores), 3),
          "precision:", round(precision_score(y_test, pred, zero_division=0), 3),
          "recall:", round(recall_score(y_test, pred, zero_division=0), 3))
    print("Training illustration only; do not use for real financial decisions.")
if __name__ == "__main__":
    main()
