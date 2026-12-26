import numpy as np


def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    n = len(A)
    m = len(A[0])
    result = np.empty((m, n), dtype=float)

    for i in range(n):
        for j in range(m):
            result[j, i] = A[i][j]

    return result