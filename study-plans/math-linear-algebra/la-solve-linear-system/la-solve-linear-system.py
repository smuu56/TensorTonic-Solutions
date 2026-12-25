import numpy as np

def solve_linear_system(A: list, b: list) -> np.ndarray:
    """
    Returns the float64 solution vector.
    """
    # A = np.array(A)
    # b = np.array([b]).T
    # A_row, A_col = A.shape
    # b_row, b_col = b.shape
    # x = np.empty((A_row, b_col))
    return np.linalg.solve(A, b)
    pass