import numpy as np

def matrix_transpose(A):
    """
    Return the transpose of matrix A (swap rows and columns).
    """
    rows = len(A)
    colms = len(A[0])
    result = [ [0]* rows for _ in range(colms)]
    

    for i in range(rows):
        for j in range(colms):
            result[j][i] = A[i][j]

    return np.array(result)
