import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    return {
        "pmf": [p if var else (1-p) for var in x],
        "mean": p,
        "variance": p*(1-p)
    }