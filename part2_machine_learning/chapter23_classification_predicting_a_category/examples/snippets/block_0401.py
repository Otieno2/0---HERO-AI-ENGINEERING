"""screening.py — a classification report that does not flatter itself."""
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score,
                             precision_score, recall_score)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

data = load_breast_cancer()
X_train, X_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.25, random_state=0, stratify=data.target
)
majority = int(np.bincount(y_train).argmax())

model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
model.fit(X_train, y_train)
pred = model.predict(X_test)
proba_benign = model.predict_proba(X_test)[:, 1]

print("classes:", [str(name) for name in data.target_names], "->", list(range(len(data.target_names))))
print(f"train {len(X_train)}  test {len(X_test)}  "
      f"malignant in test {int((y_test == 0).sum())}")
print("majority baseline accuracy:",
      round(accuracy_score(y_test, np.full(len(y_test), majority)), 3))
print("accuracy:", round(accuracy_score(y_test, pred), 3))
print("confusion matrix:\n", confusion_matrix(y_test, pred))
print("malignant precision:", round(precision_score(y_test, pred, pos_label=0), 3))
print("malignant recall:   ", round(recall_score(y_test, pred, pos_label=0), 3))
print("malignant f1:       ", round(f1_score(y_test, pred, pos_label=0), 3))
print("first three P(benign):", proba_benign[:3].round(4).tolist())
