from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

iris = load_iris()
Xa, Xb, ya, yb = train_test_split(iris.data, iris.target, test_size=0.3,
                                  random_state=0, stratify=iris.target)
clf = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(Xa, ya)
print("accuracy:", round(clf.score(Xb, yb), 3))
print("probabilities for the first test flower:", clf.predict_proba(Xb[:1]).round(3).tolist())
