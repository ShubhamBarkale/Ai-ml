# Convert the following 1D array into a 3 x 3 array: np.array([1,2,3,4,5,6,7,8,9]).

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
print(arr.reshape(3, 3))
