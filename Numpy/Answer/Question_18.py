# Replace all values greater than 3 with 100 in np.array([1, 2, 3, 4, 5]).

import numpy as np

arr = np.array([1, 2, 3, 4, 5])
arr[arr > 3] = 100
print(arr)
