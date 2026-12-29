import numpy as np


def sample_var_std(x: list) -> dict:
    """Returns a dictionary with variance and standard_deviation."""
    arr = np.asarray(x, dtype=float)
    n = arr.size
    if n < 2:
        raise ValueError("x must contain at least two values.")
    variance = float(np.var(arr, ddof=1))
    standard_deviation = float(np.sqrt(variance))
    return {
        "variance": variance,
        "standard_deviation": standard_deviation,
    }