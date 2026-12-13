import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    if norm_type == "l1":
        norm = np.sum(np.abs(matrix), axis=axis, keepdims=True)

    elif norm_type == "l2":
        norm = np.sqrt(np.sum(np.abs(matrix) ** 2, axis=axis, keepdims=True))

    elif norm_type == "max":
        norm = np.max(np.abs(matrix), axis=axis, keepdims=True)

    return np.divide(
        matrix,
        norm,
        out=np.zeros_like(matrix, dtype=float),
        where=norm != 0
    )
        