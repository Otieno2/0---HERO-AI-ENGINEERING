from sklearn.tree import DecisionTreeClassifier, export_text

for depth in (1, 2, None):
    tree = DecisionTreeClassifier(max_depth=depth, random_state=0).fit(X_train, y_train)
    print(f"depth {str(depth):>4}: train {tree.score(X_train, y_train):.3f}  "
          f"test {tree.score(X_test, y_test):.3f}")
