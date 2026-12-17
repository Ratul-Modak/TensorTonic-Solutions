import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    return {
        "pmf": math.comb(n, k) * pow(p, k) * pow(1-p, n-k),
        "cdf": sum(
            [math.comb(n,i) * pow(p, i) * pow(1-p, n-i) for i in range(k+1)]
        )
    }