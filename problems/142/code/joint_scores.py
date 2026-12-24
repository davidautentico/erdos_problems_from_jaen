"""Exact finite checks for joint-degrees.md and joint-scores.md, Python 3.10+."""

from collections import Counter
from itertools import combinations, product
from math import comb, gcd, isqrt, prod

from hidden_pairs import bits, restrict, subsets


def union(items):
    result = 0
    for item in items:
        result |= item
    return result


def zone(root_mask, arms, edges):
    return root_mask | union(union(group) for group in arms) | union(
        e for e in edges if any((e & union(group)).bit_count() >= 2 for group in arms))


def decode(y, root_mask, paths, old, bad):
    """Use only the edited row, record and full-interval progression table."""
    edges = [e for e, d in bad[-1]]
    groups = []
    for b, path in zip(bits(root_mask), paths):
        group = [0]*len(path)
        temp = y
        for site_index, edge_index, order in path:
            e, _ = bad[temp | b][0]
            site = list(bits(e))[site_index]
            arm = [p for p in edges if p & b and p & site][edge_index] ^ b
            group[order] = arm
            temp &= ~arm
        assert not bad[temp | b]
        groups.append(tuple(group))
    altered = zone(root_mask, groups, edges)
    restored = (y & ~altered) | sum(b for j, b in enumerate(bits(altered)) if old >> j & 1)
    return restored, groups


def star_test(x, roots, arms, available_edges, bad, stats):
    """Simultaneously fill the arms of one or two separated stars, then decode."""
    new = union(roots)
    fill = union(a for group in arms for a in group)
    whole = fill | (x & ~new)
    outside = union(e for e, _ in bad[whole]) & ~fill
    edges = [e for e, d in bad[-1]]
    altered = zone(new, arms, edges)
    assert not outside & ~altered
    y = whole & ~outside
    assert not bad[y] and not fill & ~y and not bad[new]
    paths = []
    for b, group in zip(roots, arms):
        path = []
        active = set(group)
        temp = y
        while active:
            e, _ = bad[temp | b][0]
            choices = [(site, arm) for site in bits(e & ~x & ~b) for arm in active if arm & site]
            assert choices
            site, arm = choices[0]
            assert any(p == b | arm and p & site for p in available_edges)
            index = [p for p in edges if p & b and p & site].index(b | arm)
            path.append((list(bits(e)).index(site), index, group.index(arm)))
            active.remove(arm)
            temp &= ~arm
        assert not bad[temp | b]
        paths.append(path)
    old = sum(1 << j for j, b in enumerate(bits(altered)) if x & b)
    assert decode(y, new, paths, old, bad) == (x, arms)
    stats["edits"] += 1
    stats["multiple_roots"] += len(roots) > 1
    stats["multiple_arms"] += len(arms[0]) > 1
    stats["cleared"] += bool(outside)


def lists(x, available_edges, bad, stats):
    # A finite selection of lists at degrees far below the asymptotic threshold.
    for s in (1, 2):
        groups = {}
        for b in bits(union(available_edges)):
            families = []
            for group in combinations([e ^ b for e in available_edges if b & e], s):
                if sum(a.bit_count() for a in group) != union(group).bit_count() or bad[union(group)]:
                    continue
                families.append(group)
                star_test(x, [b], [group], available_edges, bad, stats)
            if families:
                groups[b] = families
        for b, c in combinations(groups, 2):
            for left, right in product(groups[b], groups[c]):
                u, v = b | union(left), c | union(right)
                if u & v or any(e & u and e & v for e in available_edges):
                    continue
                star_test(x, [b, c], [left, right], available_edges, bad, stats)


def tests(x, full, k, available_edges, bad):
    pairs = [a | b for e in available_edges for a, b in combinations(bits(e), 2)]
    groups = []
    for y in bits(full ^ x):
        ws = [e ^ y for e, _ in bad[x | y]]
        if not ws:
            continue
        limit = (k-1)*comb(k, 2)
        need = (len(ws)+limit-1)//limit
        chosen = []
        for e in ws:
            if not union(chosen) & e:
                chosen.append(e)
            if len(chosen) == need:
                break
        assert len(chosen) == need
        groups.extend(y | sum(terms) for terms in product(*(bits(e) for e in chosen)))
    return pairs + groups


def mask_test(x, full, k, available_edges, aps, bad, stats):
    requirements = tests(x, full, k, available_edges, bad)
    avoid = cube = 0
    stats["triple_tests"] += sum(e.bit_count() == 3 for e in requirements)
    empty_pairs = [e & ~x for e in available_edges if (e & ~x).bit_count() == 2]
    for mask in subsets(full):
        visible = x & ~mask
        _, labels, _, _ = restrict(mask, visible, aps)
        weight = 2**(full ^ mask).bit_count()  # mask probability weight at p = 1/3
        if all(e & ~mask for e in requirements):
            assert not labels
            avoid += weight
        if not labels:
            assert all(e & ~mask for e in empty_pairs)
            cube += weight
        stats["mask_pairs"] += 1
    denoms = [3**e.bit_count() for e in requirements]
    assert cube >= avoid
    assert avoid * prod(denoms) >= 3**full.bit_count() * prod(d-1 for d in denoms)
    return cube


def check_ratios(full, n, k, bad, free, stats):
    prime_list = [q for q in range(max(k, isqrt(n))+1, n+1)
                  if all(q % j for j in range(2, isqrt(q)+1))]
    if len(prime_list) < 2:
        return
    steps = range(1, (n-1)//(k-1)+1)

    def labels(u, v):
        found = Counter()
        for y in bits(v & ~u):
            common = u
            for e, d in bad[u | y]:
                common &= e
            if common:
                for d in {d for e, d in bad[u | y]}:
                    found[d] |= y
        return found

    actual = {x: labels(x, full) for x in free}
    missed = Counter()
    errors = Counter()
    for q in prime_list:
        for i in range(q):
            v = sum(1 << j for j in range(i, n, q))
            cache = {}
            for x in free:
                u = x & ~v
                if u not in cache:
                    cache[u] = labels(u, v)
                    a = sum(b for b in bits(v) if not bad[u | b])
                    den = sum(not bad[z] for z in subsets(a))
                    for d in steps:
                        b = cache[u][d]
                        num = sum(not bad[z] for z in subsets(a | b))
                        assert den <= num <= den << b.bit_count()
                        if b:
                            assert (min(num, 2*den)-den) << v.bit_count() >= den
                        stats["ratios"] += 1
                for d in steps:
                    predicted = cache[u][d]
                    errors[x] += (predicted & ~actual[x][d]).bit_count()
                    if d % q:
                        assert not actual[x][d] & v & ~predicted
                    missed[x, d] += (actual[x][d] & v & ~predicted).bit_count()
    for x in free:
        assert errors[x] <= k*(k-1)*n
        assert all(missed[x, d] <= actual[x][d].bit_count() for d in steps)
        stats["joint_errors"] += errors[x]
        stats["prime_rows"] += 1


def check(n, k, stats):
    full = (1 << n)-1
    aps = [(sum(1 << (i+j*d) for j in range(k)), d)
           for d in range(1, n) for i in range(n-(k-1)*d)]
    bad = [[(e, d) for e, d in aps if not e & ~x] for x in range(full+1)]
    free = [x for x in range(full+1) if not bad[x]]
    maximum = max(free, key=int.bit_count)
    den = mass = total = cube = 0
    for x in free:
        available = sum(b for b in bits(full) if not bad[x | b])
        edges = [e for e, d in bad[available]]
        lists(x, edges, bad, stats)
        weight = 2**(n-(x & ~maximum).bit_count())
        den += weight
        mass += weight * (x & ~maximum).bit_count()
        total += weight * (available & ~maximum).bit_count()
        if n <= 9:
            cube += mask_test(x, full, k, edges, aps, bad, stats)
    assert total == 3*mass
    assert den >= 2**(n+maximum.bit_count())
    # Jensen on W with weights 2^(n-W), ensuring E W <= H-r.
    div = gcd(mass, den)
    assert len(free)**(den//div) >= 1 << ((mass+maximum.bit_count()*den)//div)
    check_ratios(full, n, k, bad, free, stats)
    stats["rows"] += len(free)
    stats["cases"] += 1
    if n <= 9:
        print(k, n, len(free), cube, len(free)*3**n)


if __name__ == "__main__":
    stats = Counter()
    print("k n F cube_numerator denominator_at_one_third")
    for k in (3, 4, 5):
        for n in range(k, 12):
            check(n, k, stats)
    # A separate row on [21] in zero-based notation with eight witnesses at 10.
    aps = [(sum(1 << (i+j*d) for j in range(3)), d) for d in range(1, 11)
           for i in range(21-2*d)]
    x = sum(1 << i for i in (0, 4, 5, 7, 13, 15, 16, 20))
    full = (1 << 21)-1
    bad = {x | b: [(e, d) for e, d in aps if not e & ~(x | b)] for b in bits(full)}
    assert not bad[x] and len(bad[x | 1 << 10]) == 8
    avail = sum(b for b in bits(full) if not bad[x | b])
    requirements = tests(x, full, 3, [e for e, d in aps if not e & ~avail], bad)
    assert any(e.bit_count() == 3 for e in requirements)
    for mask in subsets(x | 1 << 10):
        if all(e & ~mask for e in requirements):
            assert not restrict(mask, x & ~mask, aps)[1]
        stats["special_masks"] += 1
    stats["special_triples"] += sum(e.bit_count() == 3 for e in requirements)
    # Two simultaneous rooted lists, each with two arms.
    aps = [(sum(1 << (i+j*d) for j in range(3)), d) for d in range(1, 7)
           for i in range(14-2*d)]
    bad = [[(e, d) for e, d in aps if not e & ~z] for z in range(1 << 14)]
    x = sum(1 << i for i in (0, 3, 10, 13))
    available = sum(b for b in bits((1 << 14)-1) if not bad[x | b])
    assert available == 31 | (31 << 9)
    edges = [e for e, _ in bad[available]]
    assert not any(e & 31 and e & (31 << 9) for e in edges)
    extra = Counter()
    star_test(x, [1 << 2, 1 << 11], [(3, 24), (3 << 9, 24 << 9)], edges, bad, extra)
    stats["special_two_by_two"] += extra["edits"]
    for name in sorted(stats):
        print(name, stats[name])
