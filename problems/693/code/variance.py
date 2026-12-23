"""Exact checks for the variance note, including finite optimization bounds."""
from fractions import Fraction
from math import comb, exp, gcd, lcm, log


def kernel(n, H):
    def entry(g):
        r = H % g
        return r * (g-r)
    return [[entry(gcd(d, e)) for d in range(n+1, 2*n)] for e in range(n+1, 2*n)]


def enumerate_period(n, H):
    # Independent direct counts. Use integers with the common weight denominator removed.
    ds = range(n+1, 2*n)
    a = [1+(7*d+H) % 11 for d in ds]
    K = kernel(n, H)
    expected = sum(x*y*k for x, row in zip(a, K) for y, k in zip(a, row))
    period = lcm(*ds)
    mass = sum(a)
    total = squares = 0
    for start in range(period):
        S = sum(w*d*((start+H)//d-start//d) for w, d in zip(a, ds))
        total += S
        squares += (S-H*mass)**2
    assert total == period*H*mass and squares == period*expected


def enclose(n, H, steps):
    """Greedy equal-mass additions, with exact tangent bounds from convexity."""
    K = kernel(n, H)
    # After m steps a is counts/m and q is m^2 times the variance.
    v = [0]*(n-1)
    q = 0
    low, high = 0, K[0][0]*steps**2
    for m in range(1, steps+1):
        j = min(range(n-1), key=v.__getitem__)
        q += 2*v[j] + K[j][j]
        v = [x+y for x, y in zip(v, K[j])]
        # Scale the bounds by steps^2 to keep integer enclosures.
        low = max(low, (2*m*min(v)-q)*steps**2//(m*m))
        high = min(high, (q*steps**2+m*m-1)//(m*m))
        assert low <= high
    flat = sum(map(sum, K))
    assert low*(n-1)**2 <= flat*steps**2
    uniform = Fraction(flat, (n-1)**2)
    return Fraction(low, steps**2), min(Fraction(high, steps**2), uniform), uniform


def outward(value, up):
    sign = -1 if up else 1
    units = sign * ((sign * value * 10**6) // 1)
    whole, part = divmod(units, 10**6)
    return f"{whole}.{part:06d}"


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    checks = 0
    for n in range(3, 8):
        for H in range(1, 2*n+2):
            enumerate_period(n, H)
            checks += 1
    print(checks, "full-period comparisons passed")
    lo, hi = 0, 0.6
    for _ in range(60):
        y = (lo+hi)/2
        beta = y+y*y
        eta = 1-beta+beta*log(beta)
        if eta > 2*beta*log(1+y)-y*y:
            lo = y
        else:
            hi = y
    print("y beta eta", y, beta, eta)
    lo, hi = 0, 1
    for _ in range(60):
        a = (lo+hi)/2
        if -a*log(a)-(1-a)*log(1-a)+a*log(1-exp(-1)) > 0:
            lo = a
        else:
            hi = a
    print("Bonferroni threshold", a)
    # Test the Taylor bounds for a rational p. Use 1/3 as a lower bound for 1/e.
    p = Fraction(63, 100)
    for r in range(1, 81):
        partial = 0
        exact = (1-p)**r
        for m in range(r):
            partial += (-p)**m * comb(r, m)
            if m % 2 == 0:
                upper = comb(r, m+1)*p**(m+1)
                assert upper*(m+1)/(3*r) <= partial-exact <= upper
    print("n H lower upper uniform (all divided by H, bounds rounded outwards)")
    for n in (64, 128, 256, 512, 811):
        for H in (1, 8, 16):
            lower, upper, uniform = enclose(n, H, 8192)
            print(n, H, outward(lower/H, False), outward(upper/H, True),
                  f"{float(uniform/H):.6f}")
