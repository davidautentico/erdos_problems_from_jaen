"""Global, designated and simultaneous availability in small systems for #287."""

from fractions import Fraction
from itertools import product
from math import isqrt, lcm

from rows import Row, build, edges, feasible, primes


def log_floor(M):
    """Certify floor(log M) by Taylor bounds for exp at integer arguments."""
    for k in range(1, M.bit_length() + 1):
        term = total = Fraction(1)
        for t in range(1, 200):
            term *= Fraction(k, t)
            total += term
            if total > M:
                return k - 1
            if t + 1 > k and total + term * Fraction(k, t + 1 - k) < M:
                break
        else:
            raise ArithmeticError("Increase Taylor precision")
    raise AssertionError("Missing upper bound")


def global_test(rows, endpoints, required=(), omitted=()):
    """Fix bits, including zeroes, then solve the remaining row equations."""
    omitted = set(omitted)
    keep = endpoints | set(required) | {i for n in omitted for i in (n - 1, n + 1)}
    if not omitted:
        return feasible(rows, keep)
    if omitted & keep:
        return False
    # Removing an omitted site may erase its adjacency clauses.
    # Their opposite endpoints are already in keep above.
    return feasible({p: Row(r.modulus, {n: v for n, v in r.weights.items()
                                       if n not in omitted})
                     for p, r in rows.items()}, keep)


def integer_choices(row, D, end):
    """Independent check of a row using exact rationals and the full lcm."""
    sites = sorted(row.weights)
    terms = [Fraction(D, n) for n in sites]
    for bits in product(range(2), repeat=len(sites)):
        included = {n for n, b in zip(sites, bits) if b}
        if (row.weights.keys() & end) - included:
            continue
        if sum((t for t, b in zip(terms, bits) if b), Fraction()).denominator == 1:
            yield included


def available(rows, end, D):
    """Enumerate all compatible assignments. Unselected sites stay present."""
    links = edges(rows)
    choices = [tuple(integer_choices(r, D, end)) for r in rows.values()]
    for assignment in product(*choices):
        taken = set().union(*assignment)
        if all(x in taken or y in taken for x, y in links):
            yield taken


def classify(M, V, selected=None, pinned=()):
    m = (M + 2) // 3
    end = {m, M}
    D = lcm(*range(1, V + 1))
    rows = build(m, M, V, selected)
    sites = set().union(*(row.weights.keys() for row in rows.values()))
    assignments = list(available(rows, end, D))
    assert assignments and global_test(rows, end)
    assert all(any(e in pinned for e in edge) for edge in edges(rows))
    restricted = [s for s in assignments if set(pinned) <= s]
    assert restricted and global_test(rows, end, pinned)
    compulsory = set.intersection(*assignments)
    for n in sites:
        assert global_test(rows, end, omitted={n}) == (n not in compulsory)
    statuses = {}
    seen = set()
    log_m = log_floor(M)
    # Finite analogue. Use all prime powers sqrt(M)<q<=V. The largest
    # prime factor is tested on the cofactor, never on q itself.
    largest = [1] * (isqrt(M) + 1)
    for p in primes(isqrt(M)):
        for t in range(p, len(largest), p):
            largest[t] = p
    for p in primes(V):
        q = p
        while q <= V:
            if q * q > M:
                for j in range(m // q + 1, (M - 1) // q + 1):
                    if j % p == 0 or largest[j] <= log_m:
                        continue
                    n = q * j
                    nbr = sites & {n - 1, n + 1}
                    if not nbr:
                        continue
                    assert n not in seen and n not in sites
                    seen.add(n)
                    single = [global_test(rows, end, {x}) for x in sorted(nbr)]
                    joint = global_test(rows, end, nbr)
                    pin = global_test(rows, end, nbr | set(pinned))
                    assert single == [any(x in s for s in assignments) for x in sorted(nbr)]
                    assert joint == any(nbr <= s for s in assignments)
                    assert pin == any(nbr <= s for s in restricted)
                    if not all(single):
                        kind = "forced"
                    elif not joint:
                        kind = "joint"
                    elif not pin:
                        kind = "designation"
                    else:
                        kind = "clearable"
                    statuses[n] = (q, kind, nbr)
            q *= p
    counts = [sum(kind == key for _, kind, _ in statuses.values())
              for key in ("forced", "joint", "designation", "clearable")]
    def score(A):
        return sum(nbr <= A for _, _, nbr in statuses.values())
    best = max(map(score, assignments))
    # Minimize the number of row changes separately for each contact,
    # then take the worst baseline satisfying the designations.
    costs = {}
    for n, (_, kind, nbr) in statuses.items():
        if kind in {"joint", "forced"}:
            continue
        costs[n] = max(min(sum(bool((A ^ X) & r.weights.keys())
                               for r in rows.values())
                           for X in assignments if nbr <= X)
                       for A in restricted)
    print(M, "assignments", len(assignments), "contacts", len(statuses),
          "classes", counts, "best together", best)
    print("  Exceptions", sorted((n, q, k) for n, (q, k, _) in statuses.items()
                                 if k != "clearable"))
    print("  Worst minimum changes", sorted(costs.items()))
    return statuses, counts, best, costs


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to verify the examples")
    data, counts, best, costs = classify(570, 285)
    assert counts == [7, 0, 0, 0] and best == 0
    assert data[434] == (31, "forced", {433})
    assert data[511] == (73, "forced", {512})
    data, counts, best, costs = classify(111, 12, {13, 19}, {39})
    assert data[77] == (11, "designation", {76, 78})
    assert costs == {77: 2} and best == 1
    data, counts, best, costs = classify(42259, 2112, {2113, 2377}, {19016})
    assert data[38033] == (521, "joint", {38032, 38034})
    assert counts == [0, 1, 3, 5] and best == 5 < len(costs) == 8
    assert {n for n in costs if costs[n] == 2} == {14261, 14263, 16640}
    data, counts, best, costs = classify(10697, 562, {563})
    assert counts == [0, 0, 0, 4] and best == len(costs) == 4
