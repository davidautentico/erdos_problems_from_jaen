"""Exact integer checks for representation counts in Erdős #287. Python 3.10+."""

from collections import Counter
from itertools import combinations
from math import isqrt
from pathlib import Path


def tables(w, seed, depth=3):
    """Expand the products over undeleted sites, sharing common prefixes."""
    out = {}
    sites = list(w)

    def visit(i, A, a):
        if i == len(sites):
            out[A] = a
            return
        j = sites[i]
        h = w[j]
        visit(i + 1, A, [x + y for x, y in zip(a, a[-h:] + a[:-h])])
        if len(A) < depth:
            visit(i + 1, A + (j,), a)

    visit(0, (), seed)
    return out


def check(p, J, kernel, B, short=3, reverse=False):
    depth = 3
    assert 2 < p and all(p % i for i in range(2, isqrt(p) + 1))
    w = {j: pow(j, -1, p) for j in J}
    assert len(kernel) == p and kernel[1:] == kernel[:0:-1]
    mass = sum(kernel)
    assert mass > 0
    true = tables(w, [1] + [0] * (p - 1), depth)
    trial = tables(w, kernel, depth)
    holes = {}
    requests = failures = edges = genuine = 0

    def v(T):
        return sum(w[j] for j in T) % p

    for A, f in trial.items():
        R = w.keys() - set(A)
        V = v(R)
        genuine += true[A].count(0)
        assert sum(f) == mass << len(R) and min(f) >= 0 and f[0] >= mass
        assert all(a == f[(V-x) % p] for x, a in enumerate(f))
        for j in A:
            parent = trial[tuple(i for i in A if i != j)]
            assert all(a == f[x] + f[x-w[j]] for x, a in enumerate(parent))
            edges += 1
        H = {x for x, a in enumerate(f) if not a}
        if H:
            holes[A] = H
            for k in range(short + 1):
                assert all(v(T) not in H for T in combinations(R, k))
        for k in range(len(A) + 1):
            for T in combinations(A, k):
                requests += 1
                fails = (-v(T) % p) in H
                if reverse:
                    assert not fails
                    failures += true[A][-v(T)] == 0
                else:
                    assert fails == set(B).issubset(T)
                    failures += fails
    assert genuine == (12 if reverse else 0)
    print(p, "nodes, edges, requests, disagreements", len(trial), edges, requests, failures)
    print("holes per affected node", Counter(map(len, holes.values())))
    print("true target count", true[B][-v(B)])
    return true, trial, holes, w


def short_deficits(w, p, f, order, scale=1):
    """Count all short subsets and their complements, retaining multiplicity."""
    for A, a in f.items():
        R = w.keys() - set(A)
        assert len(R) > 2 * order
        V = sum(w[j] for j in R)
        lower = Counter()
        for k in range(order + 1):
            for T in combinations(R, k):
                z = sum(w[j] for j in T)
                lower.update((z % p, (V-z) % p))
        for x, bound in lower.items():
            if a[x] < scale * bound:
                yield A, x, a[x], scale * bound


def integer_example():
    p = 331
    kernel = [0] * p
    kernel[0] = -1
    kernel[154] = kernel[-154] = 1
    B = (2, 9, 14)
    true, trial, holes, w = check(p, range(2, 18), kernel, B)
    assert holes == {B: {30, 41, 241, 252}}
    R = w.keys() - set(B)
    assert holes[B] <= {sum(w[j] for j in T) % p for T in combinations(R, 4)}
    assert not list(short_deficits(w, p, trial, 2))
    assert set(short_deficits(w, p, trial, 3)) == {
        ((4, 6, 11), 0, 4, 5), ((4, 6, 11), 43, 4, 5)
    }
    target = -sum(w[j] for j in B) % p
    assert target == 241 and true[B][target] == 34
    assert sum(w[j] for j in (3, 4, 10, 11)) % p == target


def half_integer_example():
    p = 331
    kernel = [0] * p
    kernel[0] = -2
    for s in (85, 154):
        kernel[s] = kernel[-s] = 1
    B = (2, 9, 14)
    _, trial, holes, w = check(p, range(2, 18), kernel, B)
    assert sum(kernel) == 2 and trial[B][1] == 5
    assert holes == {B: {30, 41, 241, 252}}
    assert not list(short_deficits(w, p, trial, 3, scale=2))


def false_positive():
    p = 23
    kernel = [0] * p
    kernel[0] = -1
    kernel[2] = kernel[-2] = 1
    B = (6, 7, 8)
    true, trial, holes, w = check(p, range(5, 15), kernel, B, reverse=True)
    assert not holes
    t = -sum(w[j] for j in B) % p
    assert t == 6 and true[B][t] == 0 and trial[B][t] == 2
    witnesses = {T for k in range(2, 11) for T in combinations(w, k)
                 if {7, 8}.issubset(T) and sum(w[j] for j in T) % p == 0}
    assert witnesses == {(7, 8, 10, 11, 14), (5, 7, 8, 11, 13, 14)}
    assert len(list(short_deficits(w, p, trial, 2))) == 29
    for A in combinations(B, 2):
        assert true[A][-sum(w[j] for j in A) % p] > 0


def binary_rank(rows, pair):
    basis = {}
    for A, x in rows.items():
        if pair.issubset(A):
            continue
        while x:
            k = x.bit_length()
            if k not in basis:
                basis[k] = x
                break
            x ^= basis[k]
    return len(basis)


def recovery(true, w):
    rows = {}
    for A, f in true.items():
        if len(A) == 3:
            rows[A] = sum(((f[i] + f[-i]) % 2) << (i-1) for i in range(1, 705))
    ranks = Counter(binary_rank(rows, set(B)) for B in combinations(w, 2))
    bounds = min((max(true[A]), A) for A in rows)
    print("binary ranks", ranks, "smallest peak", bounds)
    assert ranks == {704: 153} and bounds == (28, (1, 4, 13))


def rational_example():
    p = 1409
    half = list(map(int, Path(__file__).with_suffix(".txt").read_text().split()))
    kernel = half + half[:0:-1]
    assert sum(kernel) == 24012945795695494795253332989
    print("rational denominator", sum(kernel))
    B = (13, 17)
    true, trial, holes, w = check(p, range(1, 19), kernel, B, short=2)
    assert (true[()][0], true[(13,)][0], true[(17,)][0], true[B][0]) == (180, 87, 92, 43)
    assert true[B][121] == 44
    assert (sum(w.values()) % p, -(w[13]+w[17]) % p) == (208, 121)
    assert (2*121 - 17*w[16]) % p == 329
    required = {B: {121, 208}}
    for j in w.keys() - set(B):
        h = w[j]
        H = {121, 208, (121-h) % p, (208-h) % p}
        if j in (16, 8, 4, 2):
            H.update(((121-3*h) % p, (208+2*h) % p))
            assert len(H) == 6
        required[tuple(sorted(B + (j,)))] = H
    assert holes == required
    y = sum(w[j] for j in (7, 9, 15)) % p
    assert y == (121 - 3*w[16]) % p == 385
    assert y in holes[(13, 16, 17)]
    recovery(true, w)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so the certificate checks are enabled.")
    integer_example()
    half_integer_example()
    false_positive()
    rational_example()
