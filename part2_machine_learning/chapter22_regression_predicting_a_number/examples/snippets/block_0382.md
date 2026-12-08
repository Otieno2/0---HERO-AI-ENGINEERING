# Model card — clinic progression model

- **Predicts:** one-year disease progression score (0–350 range in this data)
- **Inputs:** 10 features, already standardised in the source data
- **Trained on:** 353 rows from `sklearn.datasets.load_diabetes`
- **Test performance:** MAE 46.2, RMSE 58.5, R² 0.332 (89 held-out rows)
- **Baseline:** MAE 59.2 — the model beats it by 22%
- **Known weakness:** under-predicts severe cases; worst residual +154 in test
- **Not for:** individual diagnosis, or any patient outside the observed ranges
- **Reproduce with:** `random_state=0`, `test_size=0.2`, scikit-learn version recorded in requirements.txt
