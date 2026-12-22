"""Find and independently check finite conflicts for the high-row repair test."""

from functools import lru_cache
from itertools import combinations, product
from math import isqrt, lcm

from rows import build, edges, feasible, primes


def solutions(p, row, required):
    """Enumerate all choices by clearing the cofactor lcm over the integers."""
    fixed = row.weights.keys() & required
    free = sorted(row.weights.keys() - fixed)
    D = lcm(*(n // p for n in row.weights))
    assert D % p and row.modulus == p
    weights = {n: D // (n // p) for n in row.weights}
    base = sum(weights[n] for n in fixed)
    for bits in product(range(2), repeat=len(free)):
        if (base + sum(b * weights[n] for b, n in zip(bits, free))) % p == 0:
            yield fixed | {n for b, n in zip(bits, free) if b}


def pair(M, p, left, right, freeze_even):
    m = (M + 2) // 3
    rows = build(m, M, p - 1, {p})
    row = rows[p]
    end = {m, M}
    fixed = end | ({n for n in row.weights if n % 2 == 0} if freeze_even else set())
    targets = {left[0], right[0]}
    for n, q, j in [left, right]:
        assert n in row.weights and n % 2 and abs(n - q * j) == 1
        assert q in set(primes(p - 1)) and j % 2 == 0 and j % q
        assert 35 * M < 100 * q * j < 48 * M
    patterns = list(solutions(p, row, fixed))
    for k in range(3):
        for request in combinations(targets, k):
            ok = any(set(request) <= s for s in patterns)
            assert ok == (k < 2)
            assert feasible(rows, fixed | set(request)) == ok
    repairs = [n for n in sorted(fixed - end)
               if feasible(rows, (fixed - {n}) | targets)]
    print(M, "high choices", len(patterns), "single even releases", repairs)
    return len(patterns), repairs


def triple(M, P, Q, R):
    """P is the high row. Q,R may initially omit only even sites."""
    m = (M + 2) // 3
    rows = build(m, M, isqrt(M), {P, Q, R})
    assert rows.keys() == {P, Q, R} and P > max(Q, R) and min(Q, R)**2 > M
    contacts = edges(rows)
    assert contacts == [(129878, 129879), (158740, 158741)]
    end = {m, M}
    odd = {n for p in (Q, R) for n in rows[p].weights if n % 2}
    fixed = end | odd
    choices = {p: list(solutions(p, row, fixed)) for p, row in rows.items()}
    assert [len(choices[p]) for p in (P, Q, R)] == [5, 1, 1]
    targets = set()
    for x, y in contacts:
        low = next(p for p in (Q, R) if x in rows[p].weights)
        assert 35 * M < 100 * x < 48 * M and x % 2 == 0
        assert y in rows[P].weights and x not in choices[low][0]
        targets.add(y)
    assert {frozenset(s & targets) for s in choices[P]} == {
        frozenset(), *(frozenset([n]) for n in targets)}
    # Test every subsystem by enumeration and by the bit-set solver.
    for k in range(1, 4):
        for selected in combinations(rows, k):
            sub = {p: rows[p] for p in selected}
            links = edges(sub)
            ok = any(all(x in A or y in A for x, y in links)
                     for bits in product(*(choices[p] for p in selected))
                     for A in [set().union(*bits)])
            assert ok == (k < 3)
            for drop in (False, True):
                assert feasible(sub, fixed, drop=drop) == ok
    for edge in contacts:
        assert feasible(rows, fixed, [edge])
    assert feasible(rows, end)
    releases = {Q: [], R: []}
    for n in sorted(odd - end):
        p = Q if n % Q == 0 else R
        if feasible(rows, fixed - {n}):
            releases[p].append(n // p)
    assert list(map(len, releases.values())) == [12, 3]
    # Explicit recovery by allowing 17*7937 to be omitted.
    freed = 17 * Q
    q_choices = list(solutions(Q, rows[Q], fixed - {freed}))
    A = next(A for a, b, c in product(choices[P], q_choices, choices[R])
             for A in [a | b | c] if all(x in A or y in A for x, y in contacts))
    assert freed not in A
    print(M, "single odd releases by cofactor", releases)
    print("One recovery", {p: sorted(n // p for n in A if n % p == 0) for p in rows})


def find_conflict(bound):
    """Search selected maxima near multiples of the high prime."""
    largest = [0] * (bound + 2)
    for p in primes(bound + 1):
        for n in range(p, bound + 2, p):
            largest[n] = p

    @lru_cache(maxsize=120000)
    def allows(p, lo, hi, odd, fixed):
        bits = 1
        mask = (1 << p) - 1
        required = 0
        for j in range(lo, hi + 1):
            t = pow(j, -1, p)
            if (odd and j % 2) or (fixed >> j & 1):
                required += t
            else:
                bits |= ((bits << t) | (bits >> (p - t))) & mask
        return (bits >> (-required % p)) & 1

    def search(M, P):
        m = (M + 2) // 3

        def ok(p, extra=0):
            for n in (m, M):
                if n % p == 0:
                    extra |= 1 << (n // p)
            return allows(p, (m + p - 1) // p, M // p, p != P, extra)

        hits = []
        for h in range(1, M // P + 1, 2):
            for n in (h * P - 1, h * P + 1):
                if not 35 * M < 100 * n < 48 * M:
                    continue
                q = largest[n]
                if q * q <= M or q >= P or q < M // 70:
                    continue
                if ok(q) and not ok(q, 1 << (n // q)):
                    hits.append((h, q))
        for (h, q), (j, r) in combinations(hits, 2):
            if h != j and q != r and ok(P, 1 << h) and ok(P, 1 << j):
                if not ok(P, (1 << h) | (1 << j)):
                    return M, P, min(q, r), max(q, r)

    for P in primes(bound // 8):
        if P < 13:
            continue
        for k in range(8, 38):
            for M in (k * P, k * P + 1, (k + 1) * P - 1, k * P + P // 2):
                if M <= bound:
                    result = search(M, P)
                    if result:
                        return result
    raise ValueError("No conflict in search range")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to check the examples")
    assert pair(1340, 67, (469, 47, 10), (603, 43, 14), True) == (2, [536, 804, 1072])
    assert pair(10697, 563, (3941, 197, 20), (5067, 181, 28), False) == (7, [])
    example = find_conflict(340000)
    print("Found", example)
    assert example == (339128, 14431, 7937, 9277)
    triple(*example)
