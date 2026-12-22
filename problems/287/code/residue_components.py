"""Actual row targets, cycle elimination and exact checks for Erdős #287.

Run from the repository root with Python 3.10+ and assertions enabled.
All scores used in the tests are integers. Minus infinity means impossible.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt, lcm

from rows import Row, build, edges, feasible, power, primes


BAD = float("-inf")
OR = (BAD, 0, 0, 0)  # table entry for a,b has index 2*a+b


def row_value(row, target, unary, internal, fixed):
    """Optimize at the target, with unary scores and pair terms of degree <=2."""
    adj = {n: [] for n in row.weights}
    for i, (x, y, _) in enumerate(internal):
        adj[x].append(i)
        adj[y].append(i)
    assert all(len(v) <= 2 for v in adj.values())

    # Traverse isolated sites and open paths first. Remaining pieces are cycles.
    starts = [n for n in adj if len(adj[n]) < 2] + list(adj)
    seen = set()
    dp = {0: 0}
    for first in starts:
        if first in seen:
            continue
        prev_edge, n = None, first
        states = {(r, None, None): v for r, v in dp.items()}
        while True:
            seen.add(n)
            nxt = {}
            for (r, initial, last), score in states.items():
                for bit in (0, 1):
                    if n in fixed and fixed[n] != bit:
                        continue
                    v = score + unary[n][bit]
                    if prev_edge is not None:
                        x, _, table = internal[prev_edge]
                        v += table[2*bit+last if x == n else 2*last+bit]
                    key = ((r + bit*row.weights[n]) % row.modulus,
                           bit if initial is None else initial, bit)
                    if v > nxt.get(key, BAD):
                        nxt[key] = v
            states = nxt
            edge = next((i for i in adj[n] if i != prev_edge), None)
            if edge is None:
                break
            x, y, table = internal[edge]
            other = y if x == n else x
            if other == first:
                for key in states:
                    _, a, b = key
                    states[key] += table[2*b+a if x == n else 2*a+b]
                break
            assert other not in seen
            prev_edge, n = edge, other
        dp = {}
        for (r, _, _), v in states.items():
            if v > dp.get(r, BAD):
                dp[r] = v
    return dp.get(target % row.modulus, BAD)


def cactus_value(rows, targets, must, scores, links):
    """Suppress external degree <=2. Return None if a denser graph remains."""
    owner = {x: p for p, r in rows.items() for x in r.weights}
    unary = {x: [BAD if x in must else 0, scores.get(x, 0)] for x in owner}
    factors = [(x, y, OR) for x, y in links]
    live = set(rows)
    total = 0
    while live:
        # Simple scans for small examples. Adjacency lists give linear scheduling.
        degree = dict.fromkeys(live, 0)
        for x, y, _ in factors:
            if owner[x] != owner[y]:
                degree[owner[x]] += 1
                degree[owner[y]] += 1
        p = min(live, key=lambda q: (degree[q], q))
        if degree[p] > 2:
            return None
        live.remove(p)
        outside, inside, send = [], [], []
        for x, y, table in factors:
            if owner[x] == p and owner[y] == p:
                inside.append((x, y, table))
            elif owner[x] == p:
                send.append((x, y, table))
            elif owner[y] == p:
                send.append((y, x, tuple(table[i] for i in (0, 2, 1, 3))))
            else:
                outside.append((x, y, table))
        factors = outside
        local = [x for x, _, _ in send]
        cache = {}
        for bits in product(range(2), repeat=len(local)):
            fixed = dict(zip(local, bits))
            if all(fixed[n] == b for n, b in zip(local, bits)):
                cache[bits] = row_value(rows[p], targets.get(p, 0), unary, inside, fixed)
        msg = []
        for remote in product(range(2), repeat=len(local)):
            msg.append(max(v + sum(t[2*a+b] for (_, _, t), a, b in zip(send, bits, remote))
                           for bits, v in cache.items()))
        if not send:
            total += msg[0]
        elif len(send) == 1 or send[0][1] == send[1][1]:
            x = send[0][1]
            unary[x][0] += msg[0]
            unary[x][1] += msg[-1]
        else:
            factors.append((send[0][1], send[1][1], tuple(msg)))
    return total


def optimum(rows, targets, must, scores, links, cut=()):
    """Branch on covering endpoints of cut edges before eliminating the rest."""
    # An omitted row with no sites can only attain the zero target.
    # Targets are reduced modulo the relevant prime power by the caller.
    if any(v != 0 and p not in rows for p, v in targets.items()):
        return BAD
    rest = [e for e in links if e not in cut]
    best = BAD
    for extra in product(*cut):
        value = cactus_value(rows, targets, must | set(extra), scores, rest)
        if value is None:
            raise ValueError("Provide more cut edges")
        best = max(best, value)
    return best


CORE = {9013: (26, 13), 10601: (20, 10), 11159: (19, 21),
        11717: (20, 10), 11779: (18, 9)}
AUX = {15451, 19571, 25057, 29153, 42061, 84121, 139487, 187471}
COUNTS = {9013: (7, 2, 3, 0), 10601: (1, 1, 2, 0), 11159: (3, 1, 2, 0),
          11717: (0, 1, 1, 0), 11779: (1, 2, 3, 0)}
EXTRA = (200862, 200863)
LEFT, RIGHT = 90131, 279402


def zero_choices(p, m, M):
    """Independent enumeration by integer sums. Bit i corresponds to cofactor a+i."""
    a, b = (m+p-1)//p, M//p
    T = lcm(*range(a, b+1))
    sums = [0]
    for j in range(a, b+1):
        sums += [s + T//j for s in sums]
    return [frozenset(j*p for j in range(a, b+1) if mask >> (j-a) & 1)
            for mask, w in enumerate(sums) if w % p == 0]


def target_counts(rows, pins):
    """Distinguish either contact separately from both together for every target."""
    separately = failure = 1
    for p, (a, b) in CORE.items():
        row = rows[p]
        must = row.weights.keys() & pins
        free = row.weights.keys() - must - {a*p, b*p}
        got = row.residues(free)
        def pattern(contact):
            shift = sum(row.weights[x] for x in must | contact) % p
            return ((got << shift) | (got >> (p-shift))) & ((1 << p)-1)
        both = pattern({a*p, b*p})
        split = pattern({a*p}) & pattern({b*p}) & ~both
        assert split & 1
        # Independently tabulate the four patterns at every residue.
        choices = Counter()
        for mask in range(1 << len(free)):
            w = sum(row.weights[x] for i, x in enumerate(free) if mask >> i & 1)
            w += sum(row.weights[x] for x in must)
            for s, t in product(range(2), repeat=2):
                v = (w+s*row.weights[a*p]+t*row.weights[b*p]) % p
                choices[v] |= 1 << (2*s+t)
        assert {v for v in range(p) if split >> v & 1} == {
            v for v, pat in choices.items() if pat & 14 == 6}
        assert both.bit_count() == sum(bool(pat & 8) for pat in choices.values())
        print(p, "both", both.bit_count(), "separate only", split.bit_count())
        separately *= (both | split).bit_count()
        failure *= split.bit_count()
    print("Failure count", failure, "among", separately)
    assert (failure, separately) == (990048516603840, 56372165569611483600)


def actual_rows(m, M, E, z):
    """Build every equation (2), including empty rows. Use exact targets."""
    z = Fraction(z)
    D = lcm(*range(1, M+1))
    if not (2 <= m < M and E > 0 and D % E == 0
            and E % lcm(*range(1, isqrt(M)+1)) == 0 and D % z.denominator == 0):
        raise ValueError("Check interval, modulus and rational target")
    rows, targets = {}, {}
    for p in primes(M):
        top = power(p, M)
        base = 1
        while E % (p*base) == 0:
            base *= p
        d = top // base
        if d == 1:
            continue
        Q = p * base
        weights = {}
        for n in range(((m+Q-1)//Q)*Q, M+1, Q):
            w = Fraction(top, n)
            weights[n] = w.numerator * pow(w.denominator, -1, d) % d
        rows[p] = Row(d, weights)
        w = top*z
        targets[p] = w.numerator * pow(w.denominator, -1, d) % d
    return rows, targets


def rational_checks():
    """Compare with exact path sums for uneven prime cutoffs and empty rows."""
    z = Fraction(1, 8) + Fraction(1, 9) + Fraction(1, 7)
    rows, target = actual_rows(8, 9, 6, z)
    assert rows[7].weights == {} and target[7] == 1
    assert optimum(rows, target, {8, 9}, {}, edges(rows)) == BAD
    sparse = build(8, 9, 3)
    assert optimum(sparse, target, {8, 9}, {}, edges(sparse)) == BAD
    cases = 0
    for M in range(5, 11):
        D = lcm(*range(1, M+1))
        low = lcm(*range(1, isqrt(M)+1))
        for m in {2, M//2, M-1}:
            sums = set()
            for bits in product(range(2), repeat=M-m-1):
                if any(not a and not b for a, b in zip(bits, bits[1:])):
                    continue
                sums.add(D//m + D//M + sum(D//n for n, bit in enumerate(bits, m+1) if bit))
            for E in {low, D, *(D//p for p in primes(M) if (D//p) % low == 0)}:
                residues = {n % (D//E) for n in sums}
                for t in {0, 1, D//E-1, min(sums), max(sums)}:
                    rows, targets = actual_rows(m, M, E, Fraction(t, D))
                    clauses = edges(rows)
                    cut = []
                    while cactus_value(rows, targets, {m, M}, {}, clauses[len(cut):]) is None:
                        cut.append(clauses[len(cut)])
                    value = optimum(rows, targets, {m, M}, {}, clauses, cut)
                    assert (value == 0) == (t % (D//E) in residues)
                    cases += 1
    print(cases, "exact path tests with varying moduli, plus empty-row regression")


def two_rows():
    """Eight individually possible contacts from the earlier repair example."""
    rows = build(14087, 42259, 2112, {2113, 2377})
    links = edges(rows)
    possible = (14261, 14263, 16640, 19018, 21394, 25355, 26146, 33277)
    sites = set().union(*(row.weights.keys() for row in rows.values()))
    scores = Counter()
    for n in possible:
        required = sites & {n-1, n+1}
        assert len(required) == 1 and optimum(rows, {}, required, {}, links) == 0
        scores.update(required)
    assert optimum(rows, {}, set(), scores, links) == 5
    assert optimum(rows, {}, {38032, 38034}, {}, links) == BAD
    assert optimum(rows, {}, {14262, 16639}, {}, links) == BAD
    options = []
    for p in rows:
        options.append(zero_choices(p, 14087, 42259))
    covers = []
    for assignment in product(*options):
        present = frozenset().union(*assignment)
        if all(x in present or y in present for x, y in links):
            covers.append({n for n in possible if sites & {n-1, n+1} <= present})
    assert len(covers) == 6 and max(map(len, covers)) == 5
    assert any(a | b == set(possible) for a, b in product(covers, repeat=2))
    assert not any({14261, 16640} <= a for a in covers)
    print("42259 best 5 of 8, fractional minimum clearance 1/2")


def small_checks():
    """Compare every target with full products of site bits, including prime powers."""
    from math import prod
    cases = 0
    for M in range(5, 14):
        rows = build(2, M, isqrt(M))
        links = edges(rows)
        sites = sorted(n for r in rows.values() for n in r.weights)
        scores = {n: (11*n + 3*M) % 17 - 8 for n in sites}
        must = {2, M} & set(sites)
        expected = {}
        # Compute targets by ordinary integer sums using D(M)/n, without inverses
        # on individual sites. Each row has an invertible complementary factor.
        D = lcm(*range(1, M+1))
        for bits in product(range(2), repeat=len(sites)):
            A = {x for x, bit in zip(sites, bits) if bit}
            if must - A or any(x not in A and y not in A for x, y in links):
                continue
            w = sum(D//n for n in A)
            key = tuple(w*pow(D//power(p, M), -1, r.modulus)
                        % r.modulus for p, r in rows.items())
            expected[key] = max(expected.get(key, BAD), sum(scores[n] for n in A))
        cut = []
        while cactus_value(rows, {}, must, scores, links[len(cut):]) is None:
            cut.append(links[len(cut)])
        # Also exercise a cut on an already tractable instance.
        if M == 10:
            cut = links[:2]
        for target in product(*(range(r.modulus) for r in rows.values())):
            observed = optimum(rows, dict(zip(rows, target)), must, scores, links, cut)
            assert observed == expected.get(target, BAD)
        cases += prod(r.modulus for r in rows.values())
    print(cases, "small target vectors checked at signed scores")


def certificate():
    selected = AUX | CORE.keys()
    assert selected <= set(primes(max(selected))) and min(selected)**2 > RIGHT
    rows = build(LEFT, RIGHT, isqrt(RIGHT), selected)
    pairs = edges(rows)
    pairs.remove(EXTRA)
    assert len(pairs) == 14 and pairs[0][0] == 106010 and pairs[-1][1] == 278975
    assert 10*RIGHT + 27 < 27*106010
    assert all(zero_choices(p, LEFT, RIGHT) == [frozenset()] for p in AUX)
    central = {p: zero_choices(p, LEFT, RIGHT) for p in CORE}
    # Each auxiliary site is absent, so its clauses force the other site.
    aux = {n for p in AUX for n in rows[p].weights}
    pins = {x+y-(x if x in aux else y) for x, y in pairs if x in aux or y in aux}
    assert len(pins) == 8
    target_counts(rows, pins)
    for p, (a, b) in CORE.items():
        required = pins & rows[p].weights.keys()
        def pattern(A):
            return 2*(p*a in A) + (p*b in A)
        hist = Counter(pattern(A) for A in central[p] if required <= A)
        result = tuple(hist[i] for i in range(4))
        assert result == COUNTS[p]
        print(p, "required", sorted(x//p for x in required), "patterns", result)
        if p == 11159:
            assert {1, 2} <= {pattern(A) for A in central[p]
                              if required | {200862} <= A}

    # Independently exhaust the Cartesian product after exact contact projection.
    boundary = {z for pair in pairs for z in pair}
    choices = [{A & boundary for A in sets} for sets in central.values()]
    failures = set()
    for assignment in product(*choices):
        present = frozenset().union(*assignment)
        missed = tuple(e for e in pairs if present.isdisjoint(e))
        assert missed
        if len(missed) == 1:
            failures.add(missed[0])
    assert failures == set(pairs)
    assert feasible(rows, set(), pairs, branch=False) is None
    assert optimum(rows, {}, set(), {}, pairs) == BAD
    for pair in pairs:
        assert optimum(rows, {}, set(), {}, [e for e in pairs if e != pair]) == 0
    for p in selected:
        rest = {q: r for q, r in rows.items() if q != p}
        links = [e for e in pairs if rows[p].weights.keys().isdisjoint(e)]
        assert optimum(rest, {}, set(), {}, links) == 0
    for m, M in [(LEFT-1, RIGHT), (LEFT, RIGHT+1)]:
        enlarged = build(m, M, isqrt(M), selected)
        assert optimum(enlarged, {}, set(), {}, pairs) == 0
        assert feasible(enlarged, set(), pairs)
    print("All 13 rows and 14 clauses essential. Both one-site extensions pass.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the verification")
    rational_checks()
    two_rows()
    small_checks()
    certificate()
