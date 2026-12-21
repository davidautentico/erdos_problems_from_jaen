"""Each disjoint triple forces at least one deletion. Finite experiment only."""
from math import gcd, isqrt

N = 200000
for cutoff in [6, 12, 30, 60, 120, 400, 2000]:
    triples = [
        (u*v, u*(u+v), v*(u+v))
        for v in range(2, isqrt(cutoff)+1)
        for u in range(1, v)
        if v*(u+v) <= cutoff and gcd(u, v) == 1
    ]
    triples.sort(key=lambda edge: edge[-1])
    for reverse in [False, True]:
        used = set()
        for a, b, c in triples:
            factors = range(1, N//c+1)
            for d in reversed(factors) if reverse else factors:
                if a*d not in used and b*d not in used and c*d not in used:
                    used.update([a*d, b*d, c*d])
        print(cutoff, 'descending' if reverse else 'ascending', 1-len(used)/3/N)
