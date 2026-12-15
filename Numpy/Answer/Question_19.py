# Create a 5 x 5 array containing numbers from 1 to 25 and extract the second row and third column.

import numpy as np

arr = np.arange(1, 26).reshape(5, 5)
print("Array:")
print(arr)
print("Second row:", arr[1, :])
print("Third column:", arr[:, 2])
