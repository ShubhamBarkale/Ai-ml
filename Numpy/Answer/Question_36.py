# Find the maximum value in each row of [[1,5,3],[8,2,6],[4,9,7]].

import numpy as np

arr = np.array([[1, 5, 3], [8, 2, 6], [4, 9, 7]])
print(arr.max(axis=1))
