# Split np.array([1,2,3,4,5,6]) into three equal parts.

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6])
parts = np.split(arr, 3)
print(parts)
