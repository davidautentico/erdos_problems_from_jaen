"""Count targets covered by tangent lines using two exact enumerations."""
from math import isqrt


def covered(n, R, L, E, prune):
    """Return targets for integer E. Pruning requires the hypotheses of (1)."""
    seen = set()
    for p in range(1, R+1):
        for q in range(1, R+1):
            # Largest integer difference allowed by the strip inequality.
            width = isqrt(isqrt(81*n*n*L*L*p*q))
            for d in range(n+1, 2*n):
                lo, hi = 1, (n*n+E)//d
                if prune:
                    lo = max(lo, (p*d-width+q-1)//q)
                    hi = min(hi, (p*d+width)//q)
                for b in range(lo, hi+1):
                    s = p*d+q*b
                    for x in range(max((n*n+1)//2, b*d-E), min(n*n, b*d+E)+1):
                        if max(0, s-L)**2 <= 4*p*q*x <= (s+L)**2:
                            seen.add(x)
    return seen


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    cases = 0
    for n in range(2, 33):
        for R in range(1, min(n, 4)+1):
            for L in (1, 2):
                for E in range(3):
                    if R*E > n*L:
                        continue
                    assert covered(n, R, L, E, True) == covered(n, R, L, E, False)
                    cases += 1
    print("Matching target sets:", cases)
    print("n R L E covered total")
    for n in (64, 256, 1024, 4096):
        for R in (1, 2, 4):
            print(n, R, 1, 1, len(covered(n, R, 1, 1, True)), n*n//2+1)
