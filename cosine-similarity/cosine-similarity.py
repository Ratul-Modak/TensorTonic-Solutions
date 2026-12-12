import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """

    norm = np.linalg.norm(a)*np.linalg.norm(b)
    
    return np.dot(a, b)/norm if norm else 0