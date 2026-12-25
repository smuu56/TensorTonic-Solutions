import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    # Write code here
    A = np.array(A)
    A_shape = A.shape
    trace = 0
    for i in range(A_shape[0]):
        for j in range(A_shape[1]):
            if i==j:
                trace = trace + A[i, j]
    return trace
    pass