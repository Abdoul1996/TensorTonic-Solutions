import numpy as np

def row_extremes(data: list) -> np.ndarray:
    """
    Returns float64 rows of maxima, maximum indices, minima, and minimum indices.
    """
    arr = np.asarray(data)
    # step 1: Index retrieving 
    idx_max  = arr.argmax(axis=1)
    idx_min = arr.argmin(axis=1)

    # step 2: Retrieving values index
    max_values = arr[np.arange(arr.shape[0]), idx_max]
    min_values = arr[np.arange(arr.shape[0]), idx_min]

    # step 3: Stack them 

    result = np.stack([max_values, idx_max, min_values, idx_min]).astype(np.float64)
    return result
