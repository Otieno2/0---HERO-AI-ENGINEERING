from sklearn.model_selection import KFold, cross_val_score

kf = KFold(n_splits=5, shuffle=True, random_state=0)
scores = cross_val_score(model, X_train, y_train, cv=kf,
                         scoring="neg_root_mean_squared_error")
print("CV RMSE per fold:", (-scores).round(3))
print(f"mean {(-scores).mean():.3f}  sd {(-scores).std():.3f}")
