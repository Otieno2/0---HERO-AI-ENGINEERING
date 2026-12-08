print(export_text(DecisionTreeClassifier(max_depth=2, random_state=0).fit(X_train, y_train),
                  feature_names=list(data.feature_names)))
