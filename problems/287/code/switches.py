"""Finite two-site switch and exact lattice experiments. Python 3.10+."""
from fractions import Fraction
from math import gcd, isqrt, lcm, prod
from complete import primes, extend


def instance(m):
    lo = (m + 2) // 3
    ps = list(primes(m))
    assert m not in ps
    rows = [p for p in ps if m < p*p and 2500*p*p <= 2601*m]
    assert rows
    base = set(range(lo, m + 1)) - {p for p in ps if 2*p > m}
    pairs = []
    for p in rows:
        cofactors = [j for j in range(1, m//p + 1) if p*j >= lo]
        target = sum(pow(j, -1, p) for j in cofactors) % p
        paths = {0: ()}
        for j in cofactors:
            if j % 2 == 0 and lo < p*j and 2*p*j < m-2:
                extend(paths, p*j, p, p)
            if target in paths:
                break
        if target not in paths:
            raise ValueError(f"no starting correction for {p}")
        base.difference_update(paths[target])
        for j in cofactors:
            k = p-j
            if (j % 2 == 0 and lo < p*j and 2*p*j < m-2
                    and m < 2*p*k < 2*m and p*j in base):
                assert Fraction(1, p*j) + Fraction(1, p*k) == Fraction(1, j*k)
                pairs.append(((p*j, p*k), j*k))
    singles = [((i,), i) for i in sorted(base) if i % 2 == 0 and lo < i
               and 2*i < m-2 and all(i % p for p in rows)]
    items = pairs + singles
    sites = [n for group, _ in items for n in group]
    assert len(set(sites)) == len(sites) and set(sites) <= base
    # Checking simultaneous deletion suffices for arbitrary subfamilies.
    check_shape(m, base - set(sites))
    return ps, rows, base, items


def check_shape(m, sites):
    assert min(sites) == (m+2)//3 and max(sites) == m
    assert all(i in sites or i+1 in sites for i in range(min(sites), m))


def start(items, e):
    """Bitset subset sums, retaining every prefix for backtracking."""
    group = [(g, e//d) for g, d in items if e % d == 0]
    history = [1]
    for _, w in group:
        history.append(history[-1] | (history[-1] << w))
    bits = bin(history[-1])[2:][::-1]
    run = max(bits.split('0'), key=len)
    low = bits.index(run)
    high = low + len(run) - 1

    def recover(t):
        result = []
        assert low <= t <= high
        for (g, w), previous in zip(reversed(group), reversed(history[:-1])):
            if not (previous >> t) & 1:
                result.append(g)
                t -= w
        assert t == 0
        return result

    return low, high, recover


def lift(items, e, interval, p):
    """Take an exact residue cover and then extend with the unused items."""
    low, high, recover = interval
    selected = [(g, e*p//d) for g, d in items if e*p % d == 0 and e % d]
    paths = {0: (0, [])}
    extras = []
    for g, w in selected:
        if len(paths) == p:
            extras.append((g, w))
        else:
            for a, (weight, path) in list(paths.items()):
                paths.setdefault((a+w) % p, (weight+w, path+[g]))
    if len(paths) != p:
        return None
    left, right = p*low + max(w for w, _ in paths.values()), p*high
    if left > right:
        return None
    tail = []
    for g, w in sorted(extras, key=lambda x: x[1]):
        if w > right-left+1:
            break
        tail.append((g, w, right))
        right += w

    def back(t):
        assert left <= t <= right
        result = []
        for g, w, old_right in reversed(tail):
            if t > old_right:
                t -= w
                result.append(g)
        weight, path = paths[t % p]
        return result + path + recover((t-weight)//p)

    return left, right, back


def trial(m, seed, cap):
    ps, rows, base, items = instance(m)
    e = seed
    interval = start(items, e)
    # Finite choice of levels. Skip unsuccessful refinements.
    levels = sorted((p**a, p) for p in ps if p not in rows
                    for a in range(1, cap.bit_length()+1) if p**a <= cap)
    for q, p in levels:
        if e % q and e % (q//p) == 0:
            improved = lift(items, e, interval, p)
            if improved:
                interval = improved
                e *= p
    low, high, back = interval
    s0 = sum(Fraction(1, n) for n in base)
    t = int(e*(s0-1))
    print("M, rows, candidate pairs, grid bits, relative target:",
          m, rows, sum(len(g) == 2 for g, _ in items), e.bit_length(),
          float((t-low)/max(1, high-low)))
    if not low <= t < high:
        raise ValueError("the interval does not bracket one")
    for pos in (t, t+1):
        chosen = back(pos)
        deleted = {n for g in chosen for n in g}
        assert len(deleted) == sum(map(len, chosen))
        a = base-deleted
        check_shape(m, a)
        s = sum(Fraction(1, n) for n in a)
        assert s == s0 - Fraction(pos, e)
        assert gcd(s.denominator, prod(p for p in ps if p in rows or 2*p > m)) == 1
        assert 0 < (s-1 if pos == t else 1-s) < Fraction(1, e)
        print("terms, selected pairs, signed error:", len(a),
              sum(len(g) == 2 for g in chosen), float(s-1))
    return e


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for maximum, cutoff in [(10000, 65), (16600, 100), (50000, 500)]:
        trial(maximum, lcm(*range(1, 19)), cutoff)
