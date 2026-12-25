import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    # Write code here
    A = np.array(A)
    rows, cols  = A.shape
    trace = 0
    for i in range(rows):
            trace = trace + A[i, i]
    return trace
    pass