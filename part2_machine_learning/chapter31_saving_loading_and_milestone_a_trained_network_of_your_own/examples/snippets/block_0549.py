from sklearn.datasets import load_digits

data = load_digits()
print(data.data.shape)          # (1797, 64)
print(data.data.min(), data.data.max())   # 0.0 16.0
print(len(set(data.target)))    # 10
