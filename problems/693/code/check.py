"""Exact finite checks for #693. Run with Python 3.9+ and assertions enabled."""
from math import isqrt


def ceildiv(a, b):
    return -(-a // b)


def witness(n, t):
    """Return b,d for x=t/2, using integer arithmetic throughout."""
    if 16 * n**4 > n * t**2:  # Q > sqrt(n)/2
        b = ceildiv(t, 4 * n)
        d = max(n + 1, min(2 * n - 1, (t + b) // (2 * b)))
    else:
        q = ceildiv(3 * n**2, t)
        s = 1 + isqrt(2 * q * t - 1)
        disc = s*s - 2*q*t
        # Flooring sqrt before integer division leaves floor(u + 1/2) unchanged.
        b = (s + isqrt(disc) + q) // (2*q)
        d = s - q*b
    assert b > 0 and n < d < 2*n
    assert (2*b*d - t)**2 <= 9*n
    return b, d


def hits(n, k):
    stop = n**k + n + 1
    marked = bytearray(stop + 1)
    for d in range(n + 1, 2*n):
        marked[d::d] = bytes([1]) * (stop // d)
    if stop <= 10000:
        direct = bytearray(any(m % d == 0 for d in range(n+1, 2*n))
                           for m in range(1, stop+1))
        assert marked[1:] == direct
    return (m for m, present in enumerate(marked) if present)


def gaps(n, k):
    seq = hits(n, k)
    left = next(seq)
    inside = extended = 0
    for right in seq:
        if left >= n**k:
            break
        if k == 2 and n >= 256:
            b, d = witness(n, left + right)
            assert not left < b*d < right
            assert (right-left)**2 <= 9*n
        extended = max(extended, right-left)
        if right <= n**k:
            inside = max(inside, right-left)
        left = right
    return inside, extended


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for k, limit in [(2, 320), (3, 60), (4, 25)]:
        values = [gaps(n, k) for n in range(3, limit+1)]
        print(k, limit, max(v[0] for v in values), max(v[1] for v in values))
    assert gaps(811, 2)[0] == 30
    for n in (256, 257, 400, 625):
        for t in range(2*n, 2*n*n + n + 2):
            witness(n, t)
    for r in range(3, 10001):
        n = 6*r*r
        t = 64*r**4 + 12*r*r + 1
        b, d = witness(n, t)
        assert d + 2*b == 16*r*r + 2
        assert abs(2*b*d-t) >= 4*r - 1
    print("All checks passed")


if __name__ == "__main__":
    main()
