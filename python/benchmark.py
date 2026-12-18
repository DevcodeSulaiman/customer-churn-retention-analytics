"""Retrospective classification on the bundled paired customer snapshot."""
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import StratifiedGroupKFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from validation import SOURCE, read_clean, require


def dependency_groups(df):
    """Join known source pairs and any identical predictor profiles across pairs."""
    n = 2815
    ids = df.customer_id.to_numpy()
    require(np.array_equal(ids, np.arange(50001, 55631)), "Unrecognised source IDs")
    offset = df.cashback_amount.to_numpy()
    require(np.allclose(offset[n:] - offset[:n], 25, rtol=0, atol=1e-7),
            "Pair structure changed. Review before splitting.")
    parent = list(range(n))

    def root(i):
        while i != parent[i]:
            i = parent[i]
        return i

    for positions in df.groupby(SOURCE[2:], dropna=False, observed=True).indices.values():
        for i in positions[1:]:
            parent[root(i % n)] = root(positions[0] % n)
    return np.array([root(i % n) for i in range(len(df))])


def folds(df):
    groups = dependency_groups(df)
    splitter = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=42)
    return list(splitter.split(df, df.churn, groups))


def evaluate(df):
    df = df.sort_values("customer_id").reset_index(drop=True)
    splits = folds(df)
    x, y = df[SOURCE[2:]], df.churn
    numeric = x.select_dtypes(include="number").columns
    prep = ColumnTransformer([
        ("numbers", make_pipeline(SimpleImputer(strategy="median", add_indicator=True),
                                  StandardScaler()), numeric),
        ("categories", OneHotEncoder(handle_unknown="ignore"), x.columns.difference(numeric)),
    ])
    models = {
        "Prior": DummyClassifier(strategy="prior"),
        "Logistic": LogisticRegression(max_iter=2000, random_state=42),
        "Forest": RandomForestClassifier(n_estimators=200, min_samples_leaf=3,
                                         random_state=42, n_jobs=2),
    }
    results = []
    for name, model in models.items():
        scores = cross_val_predict(make_pipeline(prep, model), x, y, cv=splits,
                                   method="predict_proba")[:, 1]
        # Average within-fold metrics so fold-specific priors do not affect ranking.
        metrics = []
        for _, test in splits:
            actual, prob = y.iloc[test], scores[test]
            metrics.append([roc_auc_score(actual, prob), average_precision_score(actual, prob),
                            precision_score(actual, prob >= .5, zero_division=0),
                            recall_score(actual, prob >= .5)])
        results.append([name, *np.mean(metrics, axis=0)])
    return pd.DataFrame(results, columns=["Model", "ROC AUC", "Average precision",
                                          "Precision", "Recall"])


if __name__ == "__main__":
    print(evaluate(read_clean()).round(4).to_string(index=False))
