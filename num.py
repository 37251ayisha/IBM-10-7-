import numpy as np

a = np.array([
    [20, 40, 60],
    [80, 100, 120],
    [140, 160, 180]
])

print("Array:\n", a)

print("Mean =", np.mean(a))
print("Median =", np.median(a))
print("Std =", np.std(a))
print("Variance =", np.var(a))
print("Sum =", np.sum(a))
print("Min =", np.min(a))
print("Max =", np.max(a))
print("Shape =", a.shape)
print("Arange =", np.arange(1, 11))
print("Linspace =", np.linspace(0, 20, 5))
print("Random Array:\n", np.random.rand(2, 3))
print("Transpose:\n", a.T)
print("Zeros:\n", np.zeros((2, 2)))
print("Difference:\n", np.diff(a))
print("Unique Values =", np.unique(a))
print("Reshape:\n", a.reshape(9, 1))
print("Diagonal =", np.diag(a))