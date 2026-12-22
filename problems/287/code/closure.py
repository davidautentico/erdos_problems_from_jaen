"""Assignment-independent prime-row closure for Erdős #287 (Python 3.10+)."""

from itertools import product
from math import isqrt

from rows import Row, build, edges, feasible


def threshold(M):
    """Floor of M^(11/20), by integer arithmetic."""
    lo, hi = 1, M
    while lo+1 < hi:
        mid = (lo+hi)//2
        if mid**20 <= M**11:
            lo = mid
        else:
            hi = mid
    return lo


def covers(row, sites):
    if (1 << len(sites)) < row.modulus:
        return False
    return row.residues(sites).bit_count() == row.modulus


def energy(row, sites, M):
    """Condition (4) with inverse weights already supplied in the row."""
    p = row.modulus
    target = 10*(M-1).bit_length()*p*p
    if len(sites)*(p//2)**2 < target:
        return False
    weights = [row.weights[n] for n in sites]
    for t in range(1, p//2+1):
        if sum(min(v, p-v)**2 for w in weights for v in [t*w % p]) < target:
            return False
    return True


def close(rows, m, M, initial):
    """Use m as the fixed lower end of the working interval.

    Input rows cover [m,M]. Initially retain all proper-power rows.
    The extra seed rows are explicit so finite examples can specify a cutoff.
    """
    retained = set(initial)
    assert retained <= rows.keys()
    for p in rows.keys() - retained:
        assert p*p > M and rows[p].modulus == p
    history = []
    while True:
        blocked = {x for p in retained for x in rows[p].weights}
        free = {p: {x for x in rows[p].weights if m < x < M and
                    x-1 not in blocked and x+1 not in blocked}
                for p in rows.keys() - retained}
        bad = {p for p, sites in free.items() if not covers(rows[p], sites)}
        if bad:
            history.append(("coverage", tuple(sorted(bad))))
        else:
            union = set().union(*free.values())
            isolated = {p: {x for x in sites if x-1 not in union and x+1 not in union}
                        for p, sites in free.items()}
            bad = {p for p in free if not covers(rows[p], isolated[p])
                   and not energy(rows[p], free[p], M)}
            if not bad:
                return retained, isolated, free, history
            history.append(("simultaneous", tuple(sorted(bad))))
        retained.update(bad)


def row_patterns(row):
    """Exhaustive inclusion masks grouped by their residue."""
    result = {}
    for bits in product(range(2), repeat=len(row.weights)):
        sites = frozenset(n for n, b in zip(row.weights, bits) if b)
        target = sum(row.weights[n] for n in sites) % row.modulus
        result.setdefault(target, []).append(sites)
    return result


def two_steps():
    m, M = 261, 782
    rows = build(m, M, threshold(M), {283, 71, 61})
    assert edges(rows) == [(283, 284), (426, 427)]
    patterns = {p: row_patterns(row) for p, row in rows.items()}
    for p, x in [(71, 284), (61, 427)]:
        assert len(patterns[p]) == p
        assert covers(rows[p], rows[p].weights)
        left = {r for r, sets in patterns[p].items() if any(x not in a for a in sets)}
        assert len(left) == {71: 60, 61: 46}[p]
    assert patterns[283][0] == [frozenset()]
    choices = [a for a in patterns[71][0] if 284 in a]
    assert choices == [frozenset(71*j for j in (4, 5, 7, 10, 11))]
    assert all(427 not in a for a in patterns[61][0])
    assert feasible({p: rows[p] for p in (283, 71)}, {m, M})
    assert not feasible(rows, {m, M})
    retained, _, _, steps = close(rows, m, M, {283})
    assert steps == [("coverage", (71,)), ("coverage", (61,))]
    assert retained == rows.keys()
    print("782 zero targets", steps, "jointly impossible")


def joint_failure():
    m, M = 99, 297
    rows = build(m, M, threshold(M), {37, 31})
    assert edges(rows) == [(185, 186)]
    patterns = {p: row_patterns(r) for p, r in rows.items()}
    for p, x, missing in [(37, 185, {1, 5, 7, 12, 21, 26, 28, 32, 35}),
                          (31, 186, {18, 21, 22, 25})]:
        assert len(patterns[p]) == p
        assert {k for k, sets in patterns[p].items() if
                all(x not in a for a in sets)} == missing
    failures = {(v, w) for v, xs in patterns[37].items()
                for w, ys in patterns[31].items() if not
                any(185 in x or 186 in y for x, y in product(xs, ys))}
    assert len(failures) == 36 and (0, 0) not in failures
    retained, _, _, steps = close(rows, m, M, set())
    assert retained == rows.keys() and steps == [("simultaneous", (31, 37))]
    print("297 jointly impossible", len(failures), "of", 37*31)


def fixed_target():
    m, M = 724, 2170
    rows = build(m, M, threshold(M), {271, 197, 241})
    assert {p for p in rows if M < 9*p} == {271}
    assert edges(rows) == [(2167, 2168), (2168, 2169)]
    zero = {p: row_patterns(r)[0] for p, r in rows.items()}
    for p in (197, 241):
        assert zero[p] == [frozenset()]
    assert set(zero[271]) == {frozenset(), frozenset(271*j for j in (3, 5, 6, 7, 8))}
    assert all(not ({m, M} & r.weights.keys()) for r in rows.values())

    def assignments(labels):
        clauses = edges({p: rows[p] for p in labels})
        return {bits for bits in product(*(zero[p] for p in labels))
                if all(x in set().union(*bits) or y in set().union(*bits)
                       for x, y in clauses)}

    full = assignments([271, 197, 241])
    assert len(full) == 1
    assert {a[:1] for a in full} < assignments([271])
    for i, p in enumerate((197, 241), 1):
        assert {(a[0], a[i]) for a in full} == assignments([271, p])
    print("2170 two incomparable minimal extensions at zero")


def certify_batch(rows, required, batch, m, M):
    """Produce one admissible choice of blocker bits per mandatory row."""
    allowed = {n for p in required for n in rows[p].weights if m < n < M}
    for p in batch:
        row = rows[p]
        interior = {x for x in row.weights if m < x < M}
        holes = {min({x-1, x+1} & allowed) for x in interior
                 if {x-1, x+1} & allowed}
        assert not any(n+1 in holes for n in holes)
        clear = {n for n in interior if {n-1, n+1}.isdisjoint(holes)}
        bits = row.residues(clear)
        assert bits.bit_count() < p


def all_rows():
    M, m = 26195, 8732
    V = threshold(M)
    assert V == 269
    rows = build(m, M, V)
    seed = {p for p in rows if p <= isqrt(M) or M//p <= 5}
    retained, isolated, free, steps = close(rows, m, M, seed)
    print(M, m, V, "seed", len(seed), "rounds",
          [(kind, len(added)) for kind, added in steps],
          "remaining", sorted(free))
    assert len(seed) == 2320 and [len(s) for _, s in steps] == [454, 55, 17, 10, 1]
    assert steps[-1][1] == (317,) and set(free) == {271, 311}
    required = seed.copy()
    for kind, batch in steps:
        assert kind == "coverage"
        certify_batch(rows, required, batch, m, M)
        required.update(batch)
    assert required == retained
    for p in free:
        assert covers(rows[p], isolated[p])
    for kept, expected in [(required-set(steps[-1][1])-set(steps[-2][1]), (11, 317)),
                           (required-{317}, (8, 197))]:
        blocked = {n for p in kept for n in rows[p].weights}
        available = {x for x in rows[317].weights if m < x < M
                     and {x-1, x+1}.isdisjoint(blocked)}
        assert (len(available), rows[317].residues(available).bit_count()) == expected


def brute():
    """Compare all residue projections by direct products of inclusion bits."""
    cases = extensions = 0
    for M in range(25, 176, 5):
        m, V = (M+2)//3, threshold(M)
        candidates = build(m, M, V)
        labels = [p for p in candidates if p > V]
        for p in labels:
            for q in labels:
                if p == q:
                    continue
                rows = {r: candidates[r] for r in (p, q)}
                if not edges(rows) or sum(len(r.weights) for r in rows.values()) > 15:
                    continue
                keep, isolated, free, _ = close(rows, m, M, {q})
                if keep == rows.keys():
                    continue
                assert keep == {q} and covers(rows[p], isolated[p])
                required = {m, M}
                pairs = edges(rows)
                data = [row_patterns(rows[r]) for r in (p, q)]
                for b, masks in data[1].items():
                    for B in masks:
                        if not required.intersection(rows[q].weights) <= B:
                            continue
                        for a in range(p):
                            assert any(required.intersection(rows[p].weights) <= A
                                       and all(x in A | B or y in A | B for x, y in pairs)
                                       for A in data[0].get(a, ()))
                            extensions += 1
                cases += 1
    print(cases, "two-row projections", extensions, "extensions")
    assert cases > 0 and extensions > 0


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    two_steps()
    joint_failure()
    fixed_target()
    all_rows()
    brute()
