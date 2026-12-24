import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    lst_t = []
    row_list = len(A)
    if row_list > 0:
        col_list = len(A[0])
        lst_t = np.zeros((col_list, row_list))
        for i in range(row_list):
            for j in range(col_list):
                ele = A[i][j]
                lst_t[j][i] = ele
        return lst_t
    else: 
        return np.array(A)
    pass
