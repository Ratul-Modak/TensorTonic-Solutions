import numpy as np

def geometric_pmf_mean(k: list, p: float) -> dict:
    """
    Returns a dictionary with pmf and mean.
    """
    return {
        "pmf": [pow(1-p, num-1) * p for num in k ],
        "mean": 1/p
    }