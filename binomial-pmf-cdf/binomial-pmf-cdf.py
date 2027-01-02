import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    pmf = 0.0
    cdf = 0.0
    q = 1.0 - p

    for i in range(k + 1):
        prob = math.comb(n, i) * (p ** i) *(q ** (n - i))
        cdf += prob
        if i == k:
            pmf = prob
    return{"pmf": float(pmf), "cdf": float(cdf)}