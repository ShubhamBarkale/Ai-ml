# Replace all odd numbers with -1 in np.array([1,2,3,4,5,6,7]).

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])
arr[arr % 2 == 1] = -1
print(arr)
