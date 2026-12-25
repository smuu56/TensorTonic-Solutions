import numpy as np

def matrix_multiply(A: list, B: list) -> np.ndarray:
    """
    Returns the matrix product as a float64 array.
    """
    A = np.array(A)
    B = np.array(B)
    # B_t = B.T
    a_row_len = A.shape[0]
    a_col_len = A.shape[1]
    b_row_len = B.shape[0]
    b_col_len = B.shape[1]
    mat_mul = np.empty((a_row_len, b_col_len))
    # for i in range(a_row_len):
    #     for j in range(b_col_len):
    #         a_row = A[i]
    #         b_col = B_t[j]
    #         mul_row_col = a_row * b_col
    #         mat_mul_ele = np.sum(mul_row_col)
    #         mat_mul[i][j] = mat_mul_ele
    # return  mat_mul
    for i in range(a_row_len):
        for j in range(b_col_len):
            mat_mul[i, j] = np.dot(A[i], B[:, j])
    return mat_mul
    pass