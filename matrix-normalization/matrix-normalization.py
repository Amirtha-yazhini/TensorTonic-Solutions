import math
import numpy as np

def matrix_normalization(matrix, axis=None, norm_type="l2"):
    """
    Returns a NumPy array with the same shape as matrix.
    """
    def norm(values):
        total = 0.0
        for value in values:
            if norm_type == "l1":
                total += abs(value)
            elif norm_type == "l2":
                total += value * value
            elif abs(value) > total:
                total = abs(value)
        if norm_type == "l2":
            return math.sqrt(total)
        return total

    rows, cols = len(matrix), len(matrix[0])
    if axis == 0:
        column_norms = [norm([row[j] for row in matrix]) for j in range(cols)]
        norms = [column_norms for row in matrix]
    elif axis == 1:
        norms = [[norm(row)] * cols for row in matrix]
    else:
        whole = norm([value for row in matrix for value in row])
        norms = [[whole] * cols for row in matrix]

    result = [[0.0] * cols for row in matrix]
    for i in range(rows):
        for j in range(cols):
            if norms[i][j] != 0:
                result[i][j] = matrix[i][j] / norms[i][j]
    return np.array(result)
