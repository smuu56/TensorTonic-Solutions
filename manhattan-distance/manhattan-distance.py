import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    # Write code here
    # If you had to walk from one point to another in a grid
    # You are allowed to only move horizontally or vertically
    # No diagonal movement 
    manhattan_distance = 0
    for i in range(len(x)):
        manhattan_distance = manhattan_distance + abs(x[i]-y[i])
    return manhattan_distance
    pass