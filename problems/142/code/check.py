"""Exact small threshold checks and arithmetic comparisons. Python 3.9+."""
from math import isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def can_hit(k, n):
    # Enumerate ordered holes. A gap > k leaves k consecutive points.
    progressions = [
        sum(1 << (a + j*d) for j in range(k))
        for d in range(1, (n-1)//(k-1)+1)
        for a in range(1, n-(k-1)*d+1)
    ]

    def visit(last, left, mask):
        if not left:
            return all(mask & ap for ap in progressions)
        lo = max(last+1, n+1-left*k)
        hi = min(last+k, n+1-left)
        return any(visit(i, left-1, mask | (1 << i)) for i in range(lo, hi+1))

    return visit(0, k-1, 0)


if __name__ == "__main__":
    for k in (4, 6, 8):
        p = max(i for i in range(k) if prime(i))
        low, high = (k-1)*p+3, k*(k-1)+1
        assert can_hit(k, low-1) and not can_hit(k, high)
        while low < high:
            mid = (low+high)//2
            if can_hit(k, mid):
                low = mid+1
            else:
                high = mid
        print("exact", k, low)

    print("k p lower proposed previous")
    for k in range(9, 1003):
        if prime(k):
            continue
        p = next(i for i in range(k-1, 1, -1) if prime(i))
        g, s = k-p, isqrt(k)
        if k >= (3*s+1)*g:
            lower = (k-1)*p+3
            proposed = (k-1)*p+3*s*g
            previous = k*(k-1)+1
            assert g+2 < p and lower <= proposed < previous
            if k in (30, 102, 1002):
                print(k, p, lower, proposed, previous)
