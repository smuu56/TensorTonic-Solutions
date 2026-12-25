import numpy as np

def outer_product(u: list, v: list) -> np.ndarray:
    """
    Returns the float64 outer-product matrix.
    """
    row_len = len(u)
    col_len = len(v)
    out_prod = np.empty((row_len, col_len))
    for i in range(row_len):
        for j in range(col_len):
            out_prod[i, j] = u[i]*v[j]
    return out_prod
    pass