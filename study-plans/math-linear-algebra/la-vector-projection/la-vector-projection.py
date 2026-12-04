import numpy as np

def vector_projection(u: list, v: list) -> np.ndarray:
    """
    Returns the float64 projection of u onto v.
    """
    u = np.asarray(u, dtype=float)
    v = np.asarray(v, dtype=float)

    numerator = np.dot(u,v)
    denominator = np.dot(v,v)

    return (numerator / denominator) * v 