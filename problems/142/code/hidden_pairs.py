"""Small exhaustive checks for hidden-pairs.md, Python 3.10+ with assertions."""
from collections import Counter
from math import prod


def bits(x):
    while x:
        yield x & -x
        x &= x - 1


def subsets(x):
    y = x
    while y:
        yield y
        y = (y - 1) & x
    yield 0


def restrict(mask, visible, aps):
    """No access to the original hidden bits."""
    residual = [(p & mask, d) for p, d in aps if not p & ~(mask | visible)]
    assert all(c for c, _ in residual)
    forced = 0
    for c, _ in residual:
        if c.bit_count() == 1:
            forced |= c
    labels = [(c, d) for c, d in residual if not c & forced]
    components = list(bits(mask ^ forced))
    for c, _ in labels:
        merged = sum(b for b in components if b & c)
        components = [b for b in components if not b & c] + [merged]
    pairs = [b for b in components if b.bit_count() == 2]
    isolated = Counter(d for b in pairs for d in {d for c, d in labels if c == b})
    return forced, labels, components, isolated


def check(n, k):
    full = (1 << n) - 1
    aps = [(sum(1 << (i + j*d) for j in range(k)), d)
           for d in range(1, n) for i in range(n - (k-1)*d)]
    violations = [[p for p, _ in aps if p & ~x == 0] for x in range(full + 1)]
    free = {x for x in range(full + 1) if not violations[x]}
    available = {x: sum(i for i in bits(full) if x | i in free) for x in free}
    regions = {}
    for p, _ in aps:
        r = p
        for e, _ in aps:
            if (e & p).bit_count() >= 2:
                r |= e
        regions[p] = r
    edits = tests = fibers = joint = repeated = 0
    for x in free:
        for p, _ in aps:
            if p & ~available[x]:
                continue
            r = regions[p]
            missing = sum(list(bits(p))[:2])
            z = (x & ~r) | (p ^ missing)
            assert z in free and not p & ~available[z] and p & ~z == missing
            assert (z & ~r) | (x & r) == x
            edits += 1
        for h in (0, 1):
            weak = sum(i for i in bits(full) if len(violations[x | i]) <= h)
            for p, _ in aps:
                if p & ~weak:
                    continue
                erased = 0
                for i in bits(p):
                    for e in violations[x | i]:
                        erased |= next(bits(e ^ i))
                z = x & ~erased
                assert not p & ~available[z]
                assert all(not e & ~available[z] for i in bits(p) for e in violations[x | i])
                tests += 1

    # Group by what is visible. Enumerate completions independently of the constraints.
    for mask in range(full + 1):
        for y in subsets(full ^ mask):
            if y not in free:
                continue
            forced, labels, components, isolated = restrict(mask, y, aps)
            assert mask & ~available[y] == forced
            rows = {z for z in subsets(mask) if y | z in free}
            valid = {z for z in subsets(mask ^ forced)
                     if all(c & ~z for c, _ in labels)}
            assert rows == valid
            assert len(rows) == prod(len({z & b for z in rows}) for b in components)
            for b in components:
                if b.bit_count() == 2:
                    assert Counter(z & b for z in rows) == {s: len(rows)//3 for s in subsets(b) if s != b}
            direct = [(p & mask, d) for p, d in aps if not p & ~(y | (mask & available[y]))]
            assert labels == direct
            tags = {(c, d) for c, d in direct if c.bit_count() == 2 and
                    all(not e & c or e == c for e, _ in direct)}
            assert isolated == Counter(d for _, d in tags)
            fibers += 1
            joint += len(rows)
            repeated += len(rows) * (max(isolated.values(), default=0) >= 2)
    assert joint == len(free) * (1 << n)
    return len(free), edits, tests, fibers, joint, repeated


if __name__ == "__main__":
    print("k n F edits weak_edits fibers sample_mask_pairs repeated_step_pairs")
    for k in (3, 4, 5):
        for n in range(k, 11):
            print(k, n, *check(n, k))
