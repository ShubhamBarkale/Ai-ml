# Generate a 3 x 3 matrix of random integers between 1 and 20.

import numpy as np

np.random.seed(42)
matrix = np.random.randint(1, 21, size=(3, 3))
print(matrix)
