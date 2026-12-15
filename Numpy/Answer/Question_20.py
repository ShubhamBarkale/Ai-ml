# Given [[10, 20, 30], [40, 50, 60], [70, 80, 90]], find the row sums, column sums, overall mean, and elements greater than 45.

import numpy as np

arr = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
print("Row sums:", arr.sum(axis=1))
print("Column sums:", arr.sum(axis=0))
print("Overall mean:", arr.mean())
print("Elements greater than 45:", arr[arr > 45])
