"""Verify the signed moment certificates with integer arithmetic. Python 3.10+."""

from collections import Counter
from math import prod
from pathlib import Path

from counts import tables
from size_classes import ALTS, B, J, P, W, ordinary, short


def signed(seed):
    out = {}

    def visit(i, A, f):
        if i == len(J):
            out[A] = f
            return
        j = J[i]
        w = W[j]
        visit(i+1, A, [x-y for x, y in zip(f, f[-w:] + f[:-w])])
        if len(A) < 3:
            visit(i+1, A+(j,), f)

    visit(0, (), seed)
    return out


def bounds(lengths, index):
    """Prove relative error < 1 / limit via the squared bound in section 2."""
    assert len(lengths) == 165 and 1 <= min(lengths) <= max(lengths) <= P
    for k, start, limit in [(0, (145, 133)[index], 10**6),
                            (11, (131, 112)[index], 2)]:
        r = sorted(lengths, reverse=True)[k:]
        reserve = r[start:start+12]
        rest = r[:start] + r[start+12:]
        assert len(reserve) == 12
        num = P**6 * (10*P)**len(rest)
        den = prod(max(10*P, 31*s*max(0, (i-5)//11+1))
                   for i, s in enumerate(rest))
        rhs = prod(reserve)*den**2
        assert (limit*num)**2 < rhs
        print("  pairs pinned", k, "squared error times 10^18 <=",
              (10**18*num**2 + rhs - 1)//rhs)


def moment(f, k, center=0):
    return sum(a*pow(i-center, k, P) for i, a in enumerate(f)) % P


def verify(index, line, true, diff):
    g = ordinary(ALTS[index])
    a = list(map(int, line.split()))
    assert len(a) == 165
    h = [0] + a + a[::-1]
    assert all((u-v) % 2 for u, v in zip(g, h))
    med = sorted(h)[165]
    norm = sum(abs(x-med) for x in h)
    U, D = tables(W, g), signed(h)
    assert len(U) == 697 and U.keys() == D.keys()
    edges = nodes = 0
    failed = Counter()
    for A, f in U.items():
        R = W.keys() - set(A)
        m = len(R)
        V = sum(W[j] for j in R) % P
        z = D[A]
        assert sum(f) == 1 << m and sum(z) == 0
        assert all(moment(z, k) == 0 for k in range(m))
        even, odd = short(A, 2)
        ok = True
        for x, (u, v, e, o) in enumerate(zip(f, z, even, odd)):
            assert u >= e+o and (u-v) % 2 == 0
            assert u == f[V-x] and v == (-1)**m * z[V-x]
            if u+v < 2*e or u-v < 2*o:
                ok = False
        for j in A:
            parent = tuple(i for i in A if i != j)
            assert all(y == f[x]+f[x-W[j]] for x, y in enumerate(U[parent]))
            assert all(y == z[x]-z[x-W[j]] for x, y in enumerate(D[parent]))
        outside = len(set(A)-set(B))
        if outside <= 1:
            assert ok
            nodes += 1
            edges += len(A)
        if not ok:
            failed[len(A), outside] += 1
        if A == B:
            assert V == 282 and z[141] == 0
            assert all(moment(z, k, 141) == 0 for k in range(1, 13, 2))
            assert f[241] == z[241] == 0
            lengths = [u+1-even[x]-odd[x] for x, u in enumerate(f)
                       if x < (V-x) % P]
            assert len(str(prod(lengths))) == (216, 211)[index]
            bounds(lengths, index)
            delta = (moment(f, 2)-moment(true[B], 2)) % P
            assert delta == moment(g, 2)*2**m % P and delta
            # Number of coordinates contradicting the true signed vector.
            bad = sum((u-v) % 2 or u+v < 2*e or u-v < 2*o
                      for u, v, e, o in zip(f, diff[B], even, odd))
            assert max(f) + max(map(abs, diff[B])) < P and bad
            print("  second moment of g", moment(g, 2), "difference", delta,
                  "incompatible entries with true signed counts", bad)
    assert (nodes, edges) == (99, 220)
    print("  norm", norm, "restricted nodes and edges", nodes, edges,
          "failed nodes (depth, outside B)", dict(sorted(failed.items())))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    seed = [1] + [0]*(P-1)
    true, diff = tables(W, seed), signed(seed)
    assert -sum(W[j] for j in B) % P == 241
    assert (true[B][241], diff[B][241]) == (34, -6)
    lines = Path(__file__).with_suffix(".txt").read_text().splitlines()
    assert len(lines) == len(ALTS) == 2
    for index, line in enumerate(lines):
        print("Alternative", index+1)
        verify(index, line, true, diff)
