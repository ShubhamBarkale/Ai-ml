# Given two NumPy arrays, find the elements that are common to both arrays.

import numpy as np

arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([3, 4, 6, 7, 8])
common = np.intersect1d(arr1, arr2)
print(common)
