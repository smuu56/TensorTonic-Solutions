import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    # Write code here
    squared_difference_sum = 0
    for i in range(len(x)):
        squared_difference_sum = squared_difference_sum + (x[i] - y[i])**2
    return squared_difference_sum**0.5
    return np.linalg.norm(x - y)