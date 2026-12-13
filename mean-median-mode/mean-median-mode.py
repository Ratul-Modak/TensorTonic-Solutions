from collections import Counter
from scipy import stats
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    x=np.array(x)
    return {
        "mean": np.mean(x),
        "median": np.median(x),
        "mode": stats.mode(x).mode
    }