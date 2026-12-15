# Exercises.
# 5. Get the details of the student who scored more than 90 in Math.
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

students = matrix[matrix[:, 1] > 90]
print(students)
