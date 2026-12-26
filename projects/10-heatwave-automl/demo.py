from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import average_precision_score

def main():
    x, y = make_classification(n_samples=1200, n_features=8, n_informative=5, weights=[.8,.2], random_state=42)
    a,b,c,d = train_test_split(x,y,test_size=.25, stratify=y, random_state=42)
    models = {"logistic": make_pipeline(StandardScaler(), LogisticRegression(random_state=42)),
              "forest": RandomForestClassifier(n_estimators=60, random_state=42, min_samples_leaf=5)}
    cv = StratifiedKFold(n_splits=4, shuffle=True, random_state=42)
    cv_scores = {name: cross_val_score(model,a,c,cv=cv,scoring="average_precision").mean()
                 for name,model in models.items()}
    winner = max(cv_scores, key=cv_scores.get)
    model = models[winner].fit(a,c)
    print("Training CV AP:", {k: round(v,3) for k,v in cv_scores.items()})
    print("Selected:", winner, "synthetic holdout AP:", round(average_precision_score(d, model.predict_proba(b)[:,1]),3))
if __name__ == "__main__":
    main()
