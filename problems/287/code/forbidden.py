"""Check the forbidden requests in proofs/forbidden.md with Python 3.10+."""

from functools import cache
from itertools import combinations, product
from math import lcm
from pathlib import Path

from residue_components import AUX, CORE, EXTRA, LEFT, RIGHT
from rows import Row, edges, feasible, primes


def read_cases():
    # A signed entry t represents (abs(t), abs(t) + sign(t)).
    def decode(line):
        return [(abs(t), abs(t) + (1 if t > 0 else -1)) for t in map(int, line.split())]

    for block in Path(__file__).with_suffix(".txt").read_text().strip().split("\n\n"):
        header, *lines = block.splitlines()
        k, m, M, p = map(int, header.split())
        yield m, M, p, [decode(line) for line in lines[:k]], decode(" ".join(lines[k:]))


def arithmetic(m, M):
    # Discover the row prime from the site alone.
    owner = {}
    for q in primes(M):
        if q**20 > M**11:
            for x in range(((m + q - 1)//q)*q, M+1, q):
                assert x not in owner
                owner[x] = q
    return owner


@cache
def supports(m, M, p, fixed):
    """Check divisibility after clearing all cofactor denominators."""
    J = range((m+p-1)//p, M//p+1)
    D = lcm(*J)
    assert all(x % p == 0 and x//p in J for x in fixed) and D % p
    need = -sum(D//(x//p) for x in fixed) % p
    free = [D//j for j in J if p*j not in fixed]

    def sums(weights):
        values = {0}
        for a in weights:
            values |= {(b+a) % p for b in values}
        return values

    half = len(free)//2
    left = sums(free[:half])
    return any((need-b) % p in left for b in sums(free[half:]))


def subsets(sites):
    for i in range(len(sites)+1):
        yield from map(frozenset, combinations(sorted(sites), i))


def check(m, M, p, groups, pins):
    k = len(groups)
    owner = arithmetic(m, M)
    core = sum(groups, [])
    linked = {x for e in core for x in e}
    active = {owner[x] for x in linked}
    aux = {owner[y] for x, y in pins}
    selected = active | aux
    assert active.isdisjoint(aux) and p in active
    assert all(owner[x] in active and x not in linked for x, y in pins)
    assert len({x for x, y in pins}) == len(pins)
    assert all(not supports(m, M, owner[y], frozenset([y])) for x, y in pins)
    clauses = core + pins
    assert len(set(map(min, clauses))) == len(clauses)
    assert all(abs(x-y) == 1 for x, y in clauses)
    hard = {q: frozenset(x for x, y in pins if owner[x] == q) for q in active}
    contacts = {q: frozenset(x for x in linked if owner[x] == q) for q in active}
    assert len(core)-len(active)+1 == k

    # Recover the simple cycles and any path from a cycle to p.
    seen, ends, identities = set(), [], []
    for group in groups:
        root = group[0][0]
        j = next(i+1 for i, (x, y) in enumerate(group) if owner[y] == owner[root])
        assert all(owner[e[1]] == owner[f[0]] for e, f in zip(group, group[1:]))
        assert owner[group[-1][1]] == p
        if owner[root] == p:
            assert j == len(group)
        else:
            assert j < len(group) and group[j-1][1] == root
        arm = {owner[x] for edge in group for x in edge} - {p}
        assert len(arm) == len(group)-1 and not arm & seen
        seen |= arm
        ends.append({x for edge in group for x in edge if owner[x] == p})
        A, B, C = 1, 1, 0
        for x, y in group[:j]:
            a, b = x//owner[x], y//owner[y]
            A, B, C = a*A, b*B, a*C+(y-x)*B
        assert (B-A)*owner[root] == C
        identities.append(A == B)
    assert seen == active-{p}

    forbidden = {}
    for q, sites in contacts.items():
        bad = []
        for t in subsets(sites):
            if not any(f <= t for f in bad) and not supports(m, M, q, hard[q] | t):
                bad.append(t)
        assert all(len(f) >= 2 for f in bad)
        if q != p:
            assert len(sites) == 2 and bad == [sites]
        forbidden[q] = bad
    transversals = {frozenset(t) for t in product(*ends)}
    assert set(forbidden[p]) == transversals
    assert all(len(t) == k for t in transversals)

    # Count orientations, keeping only the requested sites at p in each group.
    tables = []
    for group in groups:
        table = {}
        for requests in product(*group):
            requested = set(requests)
            if any(contacts[q] <= requested for q in active-{p}):
                continue
            t = frozenset(requested & contacts[p])
            table[t] = table.get(t, 0)+1
        assert all(table) and all(frozenset([x]) in table for x in ends[len(tables)])
        tables.append(table)
    totals = [0]*k
    for requests in product(*(t.items() for t in tables)):
        union, count = frozenset(), 1
        for t, n in requests:
            union |= t
            count *= n
        for i in range(2, k+1):
            if not any(len(f) <= i and f <= union for f in forbidden[p]):
                totals[i-1] += count
    assert (k == 2 or totals[-2]) and not totals[-1]
    if k == 3:
        assert totals[1] == 4*5*9 and all(len(e) == 2 for e in ends)

    # Recheck forced propagation and pin deletions with modular inverses.
    rows = {q: Row(q, {x: pow(x//q, -1, q) for x, v in owner.items() if v == q})
            for q in selected}
    assert feasible(rows, set(), clauses, drop=False, branch=False) is None
    # For any pin deletion, check that its row can cover a formerly
    # impossible transversal (center) or both contact sites (other rows).
    for x, y in pins:
        q = owner[x]
        assert any(rows[q].allows((hard[q] - {x}) | f) for f in forbidden[q])
    # Test each core deletion by enumerating that modified arm. The other
    # arms can each send a single request to p, supported jointly there.
    for group in groups:
        for i in range(len(group)):
            def releases(requests):
                used = set(requests)
                return not used & contacts[p] and all(
                    not contacts[q] <= used for q in active-{p})
            assert any(releases(t) for t in product(*(group[:i]+group[i+1:])))
    extra = len(edges(rows))-len(clauses)
    if k == 3:
        # Restore every adjacency. Either direction on the extra edge is
        # possible in the pair test, using a suitable cyclic orientation.
        assert set(edges(rows)) - {tuple(sorted(e)) for e in clauses} == {(37415, 37416)}
        assert owner[37415] == 1069 and 37415 in contacts[1069]
        assert owner[37416] == 1559 and 37416 not in linked | set().union(*hard.values())
        assert all(supports(m, M, 1559, hard[1559] | {37416, t}) for t in contacts[1559])
        assert feasible(rows, set(), drop=False, branch=False) is None
        enlarged = core + [(37415, 37416)]
        solutions = []
        for t in product(*enlarged):
            used = set(t)
            if any(contacts[q] <= used for q in active-{p}):
                continue
            assert any(f <= used for f in forbidden[p])
            solutions.append(t)
        assert len(solutions) == 220 and sum(t[-1] == 37416 for t in solutions) == 180
        assert all({t[i] for t in solutions} == set(e) for i, e in enumerate(enlarged))
        print("  all adjacencies restored: 220 pair orientations, no forced direction")
    print(f"rank {k}, p={p}, {len(active)}+{len(aux)} rows, {len(core)}+{len(pins)} clauses, "
          f"{extra} unused edges, span {min(map(min, clauses))}..{max(map(max, clauses))}")
    print("  central pins", sorted(x//p for x in hard[p]), "groups",
          [sorted(x//p for x in e) for e in ends])
    print("  orientations through orders 2..k", totals[1:], "affine identities", identities)


def earlier():
    owner = arithmetic(LEFT, RIGHT)
    chosen = AUX | CORE.keys()
    pairs = [(x, x+1) for x in owner if owner[x] in chosen and
             owner.get(x+1) in chosen and (x, x+1) != EXTRA]
    assert len(pairs) == 14
    groups, pins = [], []
    for n in [212021, 234339]:
        groups.append([(n, n-1), ((n-1)//2, (n+1)//2), (n+1, n)])
    for x, y in pairs:
        if owner[x] in AUX:
            pins.append((y, x))
        if owner[y] in AUX:
            pins.append((x, y))
    assert set(map(min, sum(groups, pins))) == set(map(min, pairs))
    return LEFT, RIGHT, 11159, groups, pins


def graph_check():
    """Compare local counts with all orientations, allowing parallel edges."""
    from itertools import combinations_with_replacement
    from math import prod

    def parts(vertices, graph):
        left = set(vertices)
        while left:
            piece = {left.pop()}
            while True:
                more = {x for e in graph if piece.intersection(e) for x in e if x in left}
                if not more:
                    break
                piece.update(more)
                left.difference_update(more)
            yield piece

    checked = 0
    for n in range(2, 5):
        vertices = set(range(n))
        for size in range(n, 8):
            for graph in combinations_with_replacement(combinations(range(n), 2), size):
                if len(list(parts(vertices, graph))) != 1:
                    continue
                actual = [set() for _ in vertices]
                for heads in product(*graph):
                    if set(heads) == vertices:
                        for v in vertices:
                            actual[v].add(tuple(i for i, w in enumerate(heads) if w == v))
                for v in vertices:
                    rest = [e for e in graph if v not in e]
                    components = list(parts(vertices-{v}, rest))
                    trees = [s for s in components if sum(set(e) <= s for e in rest) == len(s)-1]
                    incident = [i for i, e in enumerate(graph) if v in e]
                    attachments = [{i for i in incident if s.intersection(graph[i])} for s in trees]
                    predicted = {tuple(sorted(t)) for t in subsets(incident)
                                 if t and all(not a <= t for a in attachments)}
                    assert predicted == actual[v]
                    b = len(incident)-sum(map(len, attachments))
                    assert len(predicted)+1 == 2**b * prod(2**len(a)-1 for a in attachments)
                    assert max(map(len, predicted)) == len(incident)-len(trees) <= size-n+1
                    checked += 1
    print(checked, "vertex tests against exhaustive positive-indegree orientations")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the certificate checks.")
    graph_check()
    for case in [earlier(), *read_cases()]:
        check(*case)
