residuals = y_test - predictions
# worst misses first
order = np.argsort(-np.abs(residuals))[:5]
for i in order:
    print(f"actual {y_test[i]:6.0f}  predicted {predictions[i]:6.1f}  residual {residuals[i]:+6.1f}")
