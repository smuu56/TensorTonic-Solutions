import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # Write code here
    # a = [1, 2], b = [3, 4]
    # a.b = 1*3 + 2*4 = 11
    size = len(x)
    dot_prod = 0
    for i in range(size):
        prod = x[i] * y[i]
        dot_prod = dot_prod + prod
    # return np.dot(x, y)
    return dot_prod