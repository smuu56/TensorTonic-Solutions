import numpy as np

def matrix_vector_multiply(A: list, x: list) -> np.ndarray:
    """
    Returns the matrix-vector product as a float64 array.
    """
    A = np.array(A)
    x = np.array([x]).T
    B_t = x.T
    a_row_len = A.shape[0]
    a_col_len = A.shape[1]
    x_row_len = x.shape[0]
    x_col_len = x.shape[1]
    mat_mul = np.zeros((a_row_len, x_col_len))
    for i in range(a_row_len):
        for j in range(x_col_len):
            a_row = A[i]
            b_col = B_t[j]
            mul_row_col = a_row * b_col
            mat_mul_ele = np.sum(mul_row_col)
            mat_mul[i][j] = mat_mul_ele
    return  mat_mul.flatten()
    pass