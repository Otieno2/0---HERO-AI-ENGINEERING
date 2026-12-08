from sklearn.datasets import load_breast_cancer
data = load_breast_cancer()
print([str(name) for name in data.target_names])  # ['malignant', 'benign']
