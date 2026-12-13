import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    mag_a = np.linalg.norm(a)
    mag_b = np.linalg.norm(b)
    a_dot_b = np.dot(a, b)
    denom = mag_a * mag_b
    return a_dot_b / denom if denom != 0 else 0.0