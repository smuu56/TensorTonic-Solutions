import numpy as np

def vector_norms(v: list) -> np.ndarray:
    """
    Returns a float64 array containing the L1, L2, and infinity norms.
    """
    l1_norm = 0
    l2_norm = 0
    inf_norm = float('-inf')
    # l1 norm just add all absolute components of vector
    # l2 norm is nothing but magnitute of vector -> sqrt(v1^2 + v2^2 + v3^2 + ..)
    # infinity norm is just maximum absolute value in a vector max(abs(v))
    for i in range(len(v)):
        l1_norm = l1_norm + abs(v[i])  
        l2_norm = l2_norm + abs(v[i])**2
        if inf_norm < abs(v[i]):
            inf_norm = abs(v[i])
    # return [l1_norm, np.linalg.norm(v), max(list(map(abs, v)))]
    return [l1_norm, l2_norm**0.5, inf_norm]