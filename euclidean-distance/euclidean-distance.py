import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    if len(x) == len(y):
        sqrd_diff = np.sum(
            (np.array(x)-np.array(y))**2
        )
        return sqrd_diff**0.5