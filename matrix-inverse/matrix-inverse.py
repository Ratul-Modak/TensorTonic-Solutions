import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """
    A = np.array(A)
    if np.linalg.det(A):
        return np.linalg.inv(A) 