"""Small signed kernels for the stronger multiplicity test at 331. Run with Python 3.10+."""

from collections import defaultdict
from itertools import combinations, combinations_with_replacement
from pathlib import Path

from counts import check as verify_table, short_deficits, tables


def check():
    p = 331
    w = {j: pow(j, -1, p) for j in range(2, 18)}
    true = tables(w, [1] + [0] * (p - 1))

    def pair_sums(A, x):
        f = true[A]
        return [f[x-s] + f[(x+s) % p] for s in range(166)]

    B = (2, 9, 14)
    target = -sum(w[j] for j in B) % p
    h = pair_sums(B, target)
    pairs = list(combinations_with_replacement(range(166), 2))
    index = defaultdict(list)
    for c, d in pairs:
        index[h[c]+h[d]].append((c, d))
    live = [(a, b, c, d) for a, b in pairs
            for c, d in index[true[B][target] + h[a] + h[b]]]
    print("ordered pairs of multisets passing the target equality", len(live))
    assert len(live) == 1426939
    rows = Path(__file__).with_suffix(".txt").read_text().splitlines()
    for line in rows:
        i, j, k, x = map(int, line.split())
        assert 2 <= i < j < k <= 17 and 0 <= x < p
        A = (i, j, k)
        R = w.keys() - set(A)
        V = sum(w[t] for t in R)
        bound = 0
        for size in range(4):
            for T in combinations(R, size):
                z = sum(w[t] for t in T)
                bound += (z % p == x) + ((V-z) % p == x)
        h = pair_sums(A, x)
        slack = true[A][x] - bound
        live = [(a, b, c, d) for a, b, c, d in live
                if slack + h[a] + h[b] >= h[c] + h[d]]
    print("inequalities, survivors", len(rows), len(live))
    assert len(rows) == 83
    assert live == [(38, 116, 77, 105), (38, 144, 77, 104)]
    for a, b, c, d in live:
        kernel = [1] + [0] * (p - 1)
        for s in (a, b):
            kernel[s] += 1
            kernel[-s] += 1
        for s in (c, d):
            kernel[s] -= 1
            kernel[-s] -= 1
        assert sum(map(abs, kernel)) == 9
        _, trial, holes, _ = verify_table(p, range(2, 18), kernel, B)
        assert holes == {B: ({41, 241} if b == 116 else {41, 103, 179, 241})}
        assert not list(short_deficits(w, p, trial, 3))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so the certificate checks are enabled.")
    check()
