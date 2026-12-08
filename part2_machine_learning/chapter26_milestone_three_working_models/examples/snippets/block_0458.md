# Model card — mltoolkit/regress, linear

- **Task:** predict one-year disease progression (continuous, 25–346 observed)
- **Trained on:** sklearn diabetes dataset, 331 rows of 10 pre-standardised features
- **Selection:** lowest CV RMSE among {linear, ridge_1, linear_scaled}; linear and
  linear_scaled tie, so linear was kept as the simpler artifact
- **CV (5-fold, seed 0):** MAE 44.29 ± 1.44, RMSE 54.53 ± 2.09, R² 0.489 ± 0.090
- **Held-out (111 rows, one evaluation):** MAE 46.2, RMSE 58.5, R² 0.332
- **Baseline (predict the mean):** MAE ~65.8, R² ~0.000
- **Known weakness:** compresses the tails — under-predicts the highest-progression
  patients and over-predicts the lowest. The held-out gap (0.49 vs 0.33) is larger
  than the CV spread, so the CV figure is probably optimistic.
- **Not for:** individual prognosis, patients outside the observed feature ranges,
  or any use where a 46-unit error is materially harmful.
- **Reproduce:** `python -m mltoolkit regress --seed 0`; see requirements.txt
