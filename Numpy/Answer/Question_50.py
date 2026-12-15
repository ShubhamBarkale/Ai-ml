# Exercises.
# 10. Replace all Science marks below 75 with 0.
# The matrix data was not included in the PDF text, so this uses a sample 5-student matrix
# with columns: Age, Math marks, Science marks.

import numpy as np

matrix = np.array([
    [18, 85, 78],
    [19, 92, 88],
    [17, 76, 82],
    [20, 95, 74],
    [18, 89, 91]
])

updated_matrix = matrix.copy()
updated_matrix[updated_matrix[:, 2] < 75, 2] = 0
print(updated_matrix)
