# Find the indices of elements greater than 50 in np.array([10, 60, 30, 80, 45, 90]).

import numpy as np

arr = np.array([10, 60, 30, 80, 45, 90])
indices = np.where(arr > 50)[0]
print(indices)
