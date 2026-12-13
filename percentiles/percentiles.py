import numpy as np

def percentiles(x: list, q: list) -> np.ndarray:
    """
    Returns a NumPy array of percentiles.
    """
    x = sorted(np.array(x))
    return [np.percentile(x, num) for num in q]