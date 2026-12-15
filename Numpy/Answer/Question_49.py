# Exercises.
# 9. Get the data of students who scored at least 80 in both subjects.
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

students = matrix[(matrix[:, 1] >= 80) & (matrix[:, 2] >= 80)]
print(students)
