"""Full order-two and restricted order-three integer parity tests at 331."""

from itertools import combinations
from math import prod
from pathlib import Path

from counts import tables
from size_classes import ALTS, B, J, P, W, ordinary, short


def move(f, i, j):
    """Replace i by j in the deletion set using a cyclic window sum."""
    k = W[i] * j % P
    h = W[j]
    g = [0]*P
    g[0] = sum(f[-(t*h % P)] for t in range(k))
    for t in range(1, P):
        x = t*h % P
        g[x] = g[x-h] + f[x] - f[x-W[i]]
    assert all(g[x]-g[x-h] == f[x]-f[x-W[i]] for x in range(P))
    return g


def check(indices, line, full):
    U = tables(W, ordinary(indices))
    V = sum(W[j] for j in J if j not in B)
    reps = [x for x in range(P) if x < (V-x) % P]
    f = [0]*P
    values = list(map(int, line.split()))
    assert len(reps) == len(values) == 165
    for x, y in zip(reps, values):
        f[x], f[(V-x) % P] = y, -y
    moment = sum(x*y for x, y in enumerate(f)) % P
    expected = (284, 63) if full else (11, 228)
    assert moment == expected[ALTS.index(indices)]
    e, o = short(B, 2)
    choices = prod(U[B][x]-e[x]-o[x]+1 for x in reps)
    D = {}
    failed = []
    deficits = []
    for A in combinations(J, 3):
        g = f
        for i, j in zip(sorted(set(B)-set(A)), sorted(set(A)-set(B))):
            g = move(g, i, j)
        D[A] = g
    for k in (2, 1, 0):
        for A in combinations(J, k):
            for j in W.keys() - set(A):
                g = D[tuple(sorted(A+(j,)))]
                v = [g[x]-g[x-W[j]] for x in range(P)]
                previous = D.setdefault(A, v)
                assert v == previous
    assert len(D) == 697
    for A, g in D.items():
        V = sum(W[j] for j in W.keys()-set(A)) % P
        assert sum(g) == 0
        assert all(g[V-x] == (-1)**len(A)*g[x] for x in range(P))
        assert all((s-t) % 2 == 0 for s, t in zip(g, U[A]))
        e, o = short(A, 2)
        assert all(t >= y+z for t, y, z in zip(U[A], e, o))
        if any(abs(s-y+z) > t-y-z for s,t,y,z in zip(g,U[A],e,o)):
            assert len(A) == 3
            if not full:
                assert not set(A).intersection(B)
            failed.append(A)
            deficits.extend((abs(s-y+z)-(t-y-z))//2 for s, t, y, z in zip(g, U[A], e, o)
                            if abs(s-y+z) > t-y-z)
        if full:
            e, o = short(A, 2, order=2)
            assert all(abs(s-y+z) <= t-y-z for s,t,y,z in zip(g,U[A],e,o))
    first = indices == ALTS[0]
    assert len(str(choices)) == (216 if first else 211)
    if full:
        assert len(failed) == (10 if first else 4)
        assert deficits == [1] * (22 if first else 8)
    else:
        assert len(failed) == (63 if first else 70)
    print(indices, "full order two" if full else "restricted order three",
          "digits in choices at B", len(str(choices)), "order-three failing triples", len(failed))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so the certificate checks are enabled.")
    lines = Path(__file__).with_suffix(".txt").read_text().splitlines()
    assert len(lines) == 4
    for i, line in enumerate(lines):
        check(ALTS[i % 2], line, i >= 2)
