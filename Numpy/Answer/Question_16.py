# Perform matrix multiplication on [[1, 2], [3, 4]] and [[5, 6], [7, 8]].

import numpy as np

arr1 = np.array([[1, 2], [3, 4]])
arr2 = np.array([[5, 6], [7, 8]])
result = np.matmul(arr1, arr2)
print(result)
