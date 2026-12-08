import numpy as np

points = np.array([[1, 1], [1.5, 2], [3, 4], [5, 7], [3.5, 5], [4.5, 5], [3.5, 4.5]])
centres = np.array([[1.0, 1.0], [5.0, 7.0]])       # two starting centres, chosen by hand


def assign(points, centres):
    distances = ((points[:, None, :] - centres[None, :, :]) ** 2).sum(axis=2)
    return distances.argmin(axis=1)


for iteration in range(1, 8):
    labels = assign(points, centres)
    print(f"iter {iteration} labels {labels.tolist()}")
    new_centres = np.array([
        points[labels == k].mean(axis=0) if (labels == k).any() else centres[k]
        for k in range(len(centres))
    ])
    print(f"        centres {new_centres.round(2).tolist()}")
    if np.allclose(new_centres, centres):
        print("        converged")
        break
    centres = new_centres

inertia = float(((points - centres[assign(points, centres)]) ** 2).sum())
print("inertia:", round(inertia, 2))
