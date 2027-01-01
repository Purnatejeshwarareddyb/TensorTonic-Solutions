import numpy as np


def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    x_arr = np.asarray(x)
    p_float = float(p)
    pmf = np.where(x_arr == 1, p_float, 1.0 - p_float).astype(float)
    mean = p_float
    variance = p_float * (1.0 - p_float)

    return {
        "pmf": pmf,
        "mean": mean,
        "variance": variance,
    }