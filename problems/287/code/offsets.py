"""Check reciprocal-offset correlations for Erdős #287 with Python 3.10+."""

from fractions import Fraction
from functools import cache
from itertools import combinations, product

from competing import separated
from forbidden import arithmetic
from propagation import read_case
from rows import Row


def interval(m, M, q):
    return (m + q - 1) // q, M // q


@cache
def row(m, M, q):
    lo, hi = interval(m, M, q)
    return Row(q, {i: pow(i, -1, q) for i in range(lo, hi + 1)})


def classify(m, M, q, owner):
    # The full set of site neighbors is tested before any propagation.
    pinned, linked = set(), set()
    for j in row(m, M, q).weights:
        assert owner[j*q] == q
        for x in (j*q - 1, j*q + 1):
            if x in owner:
                r = owner[x]
                assert r != q
                linked.add(j)
                if not row(m, M, r).allows({x // r}):
                    pinned.add(j)
    return pinned, linked - pinned


def shift(bits, d, p):
    """Output at x is input at x-d."""
    d %= p
    return ((bits << d) & ((1 << p) - 1)) | (bits >> (p - d))


def correlate(holes, d, p):
    return (holes & shift(holes, d, p)).bit_count()


def missing(r, free):
    return ((1 << r.modulus) - 1) ^ r.residues(free)


def check_pair(r, pins, contacts, a, b, private_holes):
    q, w = r.modulus, r.weights
    rest = contacts - {a, b}
    # Intersect the shifted private holes, one optional contact at a time.
    H = private_holes
    for j in rest:
        H &= shift(H, w[j], q)
    free = w.keys() - pins - {a, b}
    assert H == missing(r, free)
    U = sum(w.values()) % q
    V = sum(w[j] for j in free) % q
    for cost in (0, w[a], w[b], w[a] + w[b]):
        t = (U - cost) % q
        assert (correlate(H, 2*t - V, q) & 1) == ((H >> t) & 1)
    K = H & ~shift(H, w[a], q) & ~shift(H, w[b], q)
    conflict = (K >> U) & 1
    assert conflict == (r.allows(pins | {a}) and r.allows(pins | {b})
                        and not r.allows(pins | {a, b}))
    distinct = conflict and separated(q, set(w), pins, a, b)
    return K.bit_count(), H.bit_count(), conflict, distinct


def replay():
    m, M, path, _ = read_case()
    owner = arithmetic(m, M)
    classes = {interval(m, M, owner[x]) for x, _ in path}
    pool = {q for q in owner.values() if interval(m, M, q) in classes}
    assert (len(classes), len(pool)) == (22, 357)
    selected, records = set(), []
    for q in sorted(pool):
        r = row(m, M, q)
        P, C = classify(m, M, q, owner)
        H = missing(r, r.weights.keys() - P - C)
        for a, b in combinations(sorted(C), 2):
            values = check_pair(r, P, C, a, b, H)
            if values[-1]:
                selected.add(q)
            records.append((q, *values))
    assert len(selected) == 47
    expected = {
        "all": ((7908, 1275152, 29872297, 319, 313), 293308801),
        "selected": ((2061, 789004, 4281383, 318, 313), 184957879),
    }
    for label, rows in (("all", records),
                        ("selected", [s for s in records if s[0] in selected])):
        pairs = len(rows)
        totals = (pairs, *(sum(z) for z in list(zip(*rows))[1:]))
        avg = sum(Fraction(k, q) for q, k, *_ in rows)
        assert (totals, int(avg * 10**6)) == expected[label]
        print(label, totals, "mean conflict count x 10^6, floored", int(avg * 10**6))


def check_twins(m, other, M, q, a, b, expected, targets):
    prior = None
    for index, start in enumerate((m, other)):
        r = row(start, M, q)
        w = r.weights
        P, C = classify(start, M, q, arithmetic(start, M))
        F = w.keys() - P - C
        assert {a, b} <= C
        U = sum(w.values()) % q
        assert U == targets[index]
        if prior:
            pins, contacts, free = prior
            assert (C, F) == (contacts, free) and len(P ^ pins) == 1
        prior = P, C, F
        holes = missing(r, F | (C - {a, b}))
        assert holes == sum(1 << t for t in expected)
        assert all(correlate(holes, w[j], q) == 0 for j in (a, b))
        k, size, conflict, distinct = check_pair(r, P, C, a, b, missing(r, F))
        assert k == size and conflict == distinct == 1 - index
        V = sum(w[j] for j in F | (C - {a, b})) % q
        values = [(U - cost) % q for cost in (0, w[a], w[b], w[a] + w[b])]
        correlations = [correlate(holes, 2*t - V, q) for t in values]
        assert correlations == [1 - index, 0, 0, 0]
        print("twin", start, M, q, "V", V, "positions", values, "R", correlations)


def sharp():
    m, M, q = 3525, 33480, 881
    a, b, c = 35, 37, 13
    r = row(m, M, q)
    w = r.weights
    P, live = classify(m, M, q, arithmetic(m, M))
    C = {a, b, c}
    assert C <= live
    F = w.keys() - P - C
    H = missing(r, F)
    assert H == sum(1 << x for x in (32, 60, 303, 670))
    assert check_pair(r, P, C, a, b, H)[2:] == (1, True)
    D = (sum(w.values()) + sum(w[j] for j in P)) % q
    Z = {(i*w[a] + j*w[b] + k*w[c]) % q for i, j, k in product((-1, 0, 1), repeat=3)}
    assert len({(z + t*D) % q for t in (-1, 0, 1) for z in Z}) == 81
    offsets = [(D + w[a] + w[b] + e*w[c]) % q for e in (-1, 0, 1)]
    values = [correlate(H, d, q) for d in offsets]
    assert values == [1, 2, 1]
    print("sharp", D, offsets, values)


if __name__ == "__main__":
    replay()
    check_twins(1835, 1966, 5373, 131, 19, 29, (70, 95), (95, 60))
    check_twins(8083, 7634, 22003, 449, 29, 41, (161,), (161, 186))
    sharp()
