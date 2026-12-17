import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    n= len(p)
    return sum(
        [x[i]*p[i] for i in range(n)]
    )