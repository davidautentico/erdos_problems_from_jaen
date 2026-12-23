"""Integer checks for the selected Fourier bounds at p=449. Python 3.10+."""

from fractions import Fraction
from math import factorial
from pathlib import Path

from moment_holes import B, J, P, check, v

SCALE = 10**22


def atan_interval(n, terms):
    """Enclose atan(1/n) by two consecutive partial sums."""
    assert terms % 2 == 0
    a = sum(Fraction((-1)**i, (2*i+1)*n**(2*i+1)) for i in range(terms))
    return a, a + Fraction(1, (2*terms+1)*n**(2*terms+1))


def cosines():
    # Machin's formula. Verify the rational used for pi to 30 places.
    a, b = atan_interval(5, 24)
    c, d = atan_interval(239, 8)
    pi = Fraction(3141592653589793238462643383279, 10**30)
    assert pi < 16*a-4*d < 16*b-4*c < pi + Fraction(1, 10**30)
    # The degree-41 Taylor polynomial has no term of degree 41.
    assert 4**42 * 10**24 < factorial(42)
    out = []
    for x in range(P//2+1):
        z = -(2*x*pi/P)**2
        f = Fraction(1)
        for k in range(20, 0, -1):
            f = 1+z*f/((2*k)*(2*k-1))
        out.append(int(SCALE*f))
    # Truncation costs <1 unit, angle and Taylor errors together <1.
    return out + out[:0:-1]


def certificate():
    return [list(map(int, line.split()))
            for line in Path(__file__).with_suffix(".txt").read_text().splitlines()]


def verify(actual, rows=None):
    if rows is None:
        rows = certificate()
    assert len(rows) == 2 and all(len(f) == 225 for f in rows)
    center = (v(J)-v(B))*pow(2, -1, P) % P
    assert center == 297
    u, z = [], []
    for x in range(P):
        j = min((x-center) % P, (center-x) % P)
        a, b = rows[0][j], rows[1][j]
        u.append(a+b)
        z.append(a-b)
    true = [a+b for a, b in zip(*actual)]
    assert sum(u) == sum(true) == 2**36
    assert min(u) == 0 and min(true) > 0
    cos = cosines()
    err = 2*sum(u)

    def magnitude(f, t):
        assert all(y == f[(2*center-x) % P] for x, y in enumerate(f))
        return abs(sum(y*cos[(t*(x-center)) % P] for x, y in enumerate(f)))

    # Upper bounds on ratios, in thousandths, rounded outwards.
    for i in range(1, 20, 2):
        t = min((24*i) % P, (-24*i) % P)
        den = magnitude(true, t)-err
        num = magnitude(u, t)+err
        assert den > 0 and 1000*num <= 450*den
        print("frequency", t, "ratio per thousand <=", (1000*num+den-1)//den)
    return u, z


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check(verify)
