import numpy as np
from sklearn.model_selection import validation_curve
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import f1_score, make_scorer

depths = [1, 2, 3, 4, 5, 8, None]
depths_plot = [d if d is not None else 20 for d in depths]   # for the axis only
train, val = validation_curve(
    DecisionTreeClassifier(random_state=0), X_train, y_train,
    param_name="max_depth", param_range=depths, cv=5, scoring="f1",
)
