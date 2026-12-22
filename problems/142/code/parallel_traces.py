"""Small certificates for parallel-traces.md. Python 3.10+ without -O."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb

from tree import bits


def exponent(o, t, b, u):
    if o <= t:
        return Q(1, 2)
    if t == 0:
        return Q(0)
    if u*(o-t) <= 2*b*(t+1):
        return Q(1, 2)
    return Q(b*t, u*(o-t))


def check(k, m, t):
    full = (1 << k) - 1
    closed = {x for x in range(full) if x.bit_count() == k-1}
    opened = set(range(full)) - closed
    small = {x for x in opened if (k-1-x.bit_count()) % 2 == 0}
    b, u = (1 << (k-1))-k, k-1
    unmatched = opened - small - {x ^ 1 for x in small}
    assert len(small) == b and len(unmatched) == u

    def weight(row):
        o = sum(x in opened for x in row)
        count = sum(x in small for x in row)
        q = exponent(o, t, b, u)
        return (1-q)**count * q**(o-count) / (q**min(t, o))

    rows = {r: weight(r) for r in product(range(full), repeat=m)}
    # Partial tests omit one coordinate. Enumerate their actual possible words.
    partial = []
    for bit in bits(full):
        for y in range(full):
            if not y & bit:
                partial.append(tuple(x for x in range(full) if x & ~bit == y))
    whole = [(x,) for x in range(full)]
    tests = 0
    for flags in product((0, 1), repeat=m):
        if sum(flags) > t:
            continue
        for factors in product(*(whole if i else partial for i in flags)):
            assert sum(rows[r] for r in product(*factors)) >= 1
            tests += 1

    # Disjoint fibers use closed singletons, open pairs and unmatched singletons.
    parts = [(x,) for x in closed | unmatched] + [(x & ~1, x | 1) for x in small]
    seen = set()
    packed = 0
    for cell in product(parts, repeat=m):
        j = sum(pair[0] in unmatched for pair in cell)
        if j > t:
            continue
        left = t-j
        choices = []
        for pair in cell:
            if len(pair) == 2 and left:
                left -= 1
                choices.append([(x,) for x in pair])
            else:
                assert pair in partial or pair[0] in unmatched
                choices.append([pair])
        for factors in product(*choices):
            packed += 1
            for r in product(*factors):
                assert r not in seen
                seen.add(r)
    formula = 0
    for o in range(m+1):
        lo = sum(comb(o, j)*b**(o-j)*u**j*2**(min(o, t)-j)
                 for j in range(min(o, t)+1))
        formula += comb(m, o)*k**(m-o)*lo
    assert packed == formula and packed <= sum(rows.values()) <= (m+1)*packed
    return tests, packed


def geometry(k):
    # A small constant-norm digit set with no carries for all needed weights.
    label = [(4*k)**j + (4*k)**i + 1 for j in range(1, 5) for i in range(j)]
    low, high = label[:8], label
    stride, c = 2*max(low)+1, 4*k*max(high)
    expected = set()
    for x, y in product(low, high):
        expected.add(tuple(x+stride*((i+1)*y+c*i) for i in range(k)))
    v = set().union(*expected)
    assert len(v) == k*len(low)*len(high)
    found = {tuple(x+j*(y-x) for j in range(k)) for x in v for y in v
             if x < y and all(x+j*(y-x) in v for j in range(2, k))}
    assert found == expected
    return len(found)



def tree_optima(k, m, t):
    """Optimize by full query histories for one step, without the potential."""
    n = k*m
    full = (1 << n) - 1
    blocks = [((1 << k)-1) << (k*i) for i in range(m)]
    free = {x for x in range(full+1) if all(x & e != e for e in blocks)}
    avail = {x: sum(i for i in bits(full) if x | i in free) for x in free}

    @lru_cache(None)
    def visit(asked, yes):
        rows = [x for x in free if x & asked == yes]
        if not rows:
            return 0, 0
        if sum(not (e & (asked ^ yes)) for e in blocks) <= t:
            # Further questions cannot improve either objective.
            mass = sum(1 << (n-(avail[x] & asked).bit_count()) for x in rows)
            return mass, yes.bit_count()*len(rows)
        best = 0
        least = n*len(rows)
        for i in bits(full ^ asked):
            a, b = visit(asked | i, yes)
            c, d = visit(asked | i, yes | i)
            best = max(best, a+c)
            least = min(least, b+d)
        return best, least

    score, cost = visit(0, 0)
    assert Q(score, (1 << n)*len(free)) == ((1+Q(2)**(2-k))/3)**(m-t)
    assert Q(cost, len(free)) == (m-t)*(1-Q(k, (1 << k)-1))
    visit.cache_clear()


if __name__ == '__main__':
    tests = packed = instances = 0
    for k, limit in [(3, 4), (4, 2), (5, 2), (6, 1), (7, 1)]:
        for m in range(1, limit+1):
            for t in range(m+1):
                a, b = check(k, m, t)
                tests += a
                packed += b
                instances += 1
    print(instances, "instances,", tests, "tests,", packed, "packed fibers")
    print(sum(geometry(k) for k in range(3, 13)), "intended progressions, no others")

    for k, m in ((3, 3), (4, 2)):
        for t in range(m+1):
            tree_optima(k, m, t)
    print("Both adaptive optima verified for 7 threshold cases.")
