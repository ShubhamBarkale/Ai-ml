# Count how many elements are greater than 25 in np.array([10, 30, 15, 40, 25, 50]).

import numpy as np

arr = np.array([10, 30, 15, 40, 25, 50])
count = np.sum(arr > 25)
print(count)
