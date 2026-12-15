# Exercises.
# 8. Calculate the average marks in each subject (column-wise mean).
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

# The first column is age, while the two mark columns are averaged together.
subject_average = matrix[:, 1:].mean(axis=0)
print(subject_average)
