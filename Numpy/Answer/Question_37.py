# Find the minimum value in each column of [[5,2,8],[1,7,3],[6,4,9]].

import numpy as np

arr = np.array([[5, 2, 8], [1, 7, 3], [6, 4, 9]])
print(arr.min(axis=0))
