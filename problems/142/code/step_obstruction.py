"""Finite models for step-obstruction.md, Python 3.9+. Only integer counts."""
from itertools import product
from math import comb, factorial, prod


def cycle(d):
    rows = [()]
    for n in range(1, d+1):
        rows = [row[:j] + (n,) + row[j:] for i, row in enumerate(rows)
                for j in (range(n-1, -1, -1) if i % 2 == 0 else range(n))]
    vs = [tuple(row.index(x)+1 for x in range(1, d+1)) for row in rows]
    assert len(set(vs)) == factorial(d)
    assert all(sum((x-y)**2 for x, y in zip(vs[i-1], v)) == 2 for i, v in enumerate(vs))
    return vs


def widths(d, s):
    """Use ceil(log2(7^(s*i*M) d^i)/M) with exact rounding. Small M only."""
    m = factorial(d)
    sums = [((7**(s*i*m)*d**i-1).bit_length()+m-1)//m for i in range(m+1)]
    return [b-a for a, b in zip(sums, sums[1:])]


def triples(sites):
    sites = set(sites)
    return {(x, y, 2*y-x) for x in sites for y in sites if x < y and 2*y-x in sites}


def geometry(d, s):
    vs = cycle(d)
    ps = widths(d, s)
    length = (4*s-1).bit_length()
    base = 16*d
    bound = base**(d+2*length+2)
    zero = (0,)*length

    def label(j):
        assert 0 <= j < 1 << length
        return tuple(j >> i & 1 for i in range(length))

    def encode(row):
        n = 0
        for x in row:
            assert 0 <= x+3*d <= 6*d
            n = base*n+x+3*d
        return n+1

    ts = [[encode((-1,) + tuple(-x for x in v) + label(j) + zero + (h,))
           for j in range(s) for h in range(3)] for v in vs]
    us = [[encode((0,) + v + zero + label(l) + (0,))
           for l in range(p)] for v, p in zip(vs, ps)]
    sites = [x for group in ts+us for x in group]
    intended = set()
    for i, group in enumerate(ts):
        for j in range(s):
            x = group[3*j]
            intended.add((x, x+1, x+2))
        for ugroup in (us[i-1], us[i]):
            for l, u in enumerate(ugroup):
                for h, t in enumerate(group):
                    if h % 3 != l % 3:
                        sites.append(2*u-t)
                        intended.add((t, u, 2*u-t))
    assert 1 <= min(sites) and max(sites) <= bound
    assert len(set(sites)) == len(sites) == 3*s*len(vs)+(1+4*s)*sum(ps)
    assert triples(sites) == intended
    assert sum(y-x == 1 for x, y, _ in intended) == s*len(vs)
    # A small free filler instead of a maximum filler. Only test geometry.
    filler = [3*bound+i for i in (1, 2, 4, 5)]
    anchor = sites[0]
    offset = 20*bound
    extended = [0] + [offset+x for x in sites+filler]
    extended += [2*(offset+x) for x in filler+[anchor]]
    lifted = {tuple(offset+x for x in row) for row in intended}
    lifted.update((0, offset+x, 2*(offset+x)) for x in filler+[anchor])
    assert max(extended)+1 <= 49*bound and triples(extended) == lifted
    print('geometry', d, s, len(sites), len(intended))


def states(p):
    """Numbers of selected U sites in each color and their multiplicities."""
    widths = [(p+2-h)//3 for h in range(3)]
    for counts in product(*(range(v+1) for v in widths)):
        yield counts, prod(comb(v, c) for v, c in zip(widths, counts))


def transfer(ps, s):
    # A value is the pair of counts with zero or one unit triple and no
    # crossing triple. The state joining the last and first blocks is fixed.
    spaces = [list(states(p)) for p in ps]
    total = single = 0
    for start, _ in spaces[-1]:
        weights = {start: (1, 0)}
        for i, choices in enumerate(spaces):
            new = {}
            for cur, mult in choices:
                if i == len(ps)-1 and cur != start:
                    continue
                a = b = 0
                for prev, (f, g) in weights.items():
                    joined = [x+y for x, y in zip(prev, cur)]
                    m = [sum(joined)-x for x in joined]
                    # Scale each triple's weight by all its private V bits.
                    extra = 1 << (2*(ps[i-1]+ps[i])-sum(m))
                    proper = extra*(prod((1 << h)+1 for h in m)-1)
                    a += f*proper**s
                    b += g*proper**s+f*s*extra*proper**(s-1)
                new[cur] = a*mult, b*mult
            weights = new
        f, g = weights[start]
        total += f
        single += g
    return total, single


def independent(ps, s):
    """Direct T enumeration. For each U bit count the V choices in its star."""
    total = single = 0
    for masks in product(range(8), repeat=len(ps)*s):
        violations = masks.count(7)
        if violations > 1:
            continue
        ways = 1
        for i, p in enumerate(ps):
            for l in range(p):
                places = 7 ^ (1 << (l % 3))
                used = sum(bin(masks[(i*s+j) % len(masks)] & places).count('1')
                           for j in range(2*s))
                ways *= (1 << (4*s))+(1 << (4*s-used))
        if violations:
            single += ways
        else:
            total += ways
    return total, single


if __name__ == '__main__':
    for d, s in ((3, 1), (3, 2), (4, 2), (5, 1)):
        geometry(d, s)
    for s in (1, 2, 3):
        ps = widths(3, s)
        f, g = transfer(ps, s)
        if s == 1:
            assert (f, g) == independent(ps, s)
        q = 4*s*sum(ps)
        assert f >= (1 << q)*((1 << sum(ps))+7**(len(ps)*s)-1)
        assert g >= (1 << q)*len(ps)*s*7**(len(ps)*s-1)
        print('counts', s, 'F', f, 'G1', g, 'G1/F', round(g/f, 8))
