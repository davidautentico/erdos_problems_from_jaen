"""Finite witness generator for the completion theorem. Python 3.10+."""
from fractions import Fraction
from math import gcd, lcm


def primes(m):
    flags = bytearray([1]) * (m + 1)
    for p in range(2, m + 1):
        if flags[p]:
            yield p
            for i in range(p * p, m + 1, p):
                flags[i] = 0


def structure(m, y):
    """For each n, record its largest prime-power part with base <= y."""
    parts = [1] * (m + 1)
    bases = {}
    for p in primes(y):
        q = p
        while q <= m:
            bases[q] = p
            for i in range(q, m + 1, q):
                parts[i] = max(parts[i], q)
            q *= p
    return parts, bases


def extend(paths, n, q, p):
    a = pow(n // q, -1, p)
    for residue, path in list(paths.items()):
        paths.setdefault((residue + a) % p, path + (n,))


def reserve(q, p, candidates):
    """Keep one witness for all achievable inverse sums modulo p."""
    paths = {0: ()}
    for n in candidates:
        extend(paths, n, q, p)
        if len(paths) == p:
            return paths
    raise ValueError(f"unfilled residues at {q}")


def construct(m, y):
    """Greedy search. Failure does not certify impossibility."""
    assert 3 <= y < m and y * y > m
    lo = (m + 2) // 3
    interval = range(lo, m + 1)
    parts, bases = structure(m, y)
    high = {i for i in interval if parts[i] > y}
    # At high sites start with all included, clearing digits from the top.
    # This greedy choice need not succeed on other instances.
    omitted = set()
    for q in sorted((q for q in bases if q > y), reverse=True):
        p = bases[q]
        row = [i for i in range(((lo + q - 1) // q) * q, m + 1, q)
               if i not in omitted]
        digit = sum((Fraction(q, i) for i in row), Fraction())
        assert digit.denominator % p
        target_digit = digit.numerator * pow(digit.denominator, -1, p) % p
        paths = {0: ()}
        for n in row:
            if target_digit in paths:
                break
            if (n // q) % p == 0 or n in (lo, m) or n - 1 in omitted or n + 1 in omitted:
                continue
            extend(paths, n, q, p)
        if target_digit not in paths:
            raise ValueError(f"high conflict at {q}")
        omitted.update(paths[target_digit])
    blocked = high | {i + d for i in high for d in (-1, 1)}
    paths, reserved = {}, set()
    for q in sorted((q for q in bases if q <= y), reverse=True):
        candidates = (n for n in range((lo // q + 1) * q, m, q)
                      if n % 2 == 0 and parts[n] == q and n not in blocked)
        paths[q] = reserve(q, bases[q], candidates)
        for path in paths[q].values():
            reserved.update(path)
    pool = [p for p in primes(m - 1) if p > max(y, m // 2)
            and p not in blocked and p - 1 not in reserved and p + 1 not in reserved]
    # Finite choice: protect only enough primes to cover every repair.
    scale = lcm(*interval)
    term = {i: scale // i for i in interval}
    total = sum(term[i] for i in interval if i not in omitted)
    budget = sum(max(sum(term[i] for i in path) for path in table.values())
                 for table in paths.values())
    target = scale + budget + term[lo] + 1
    protected = blocked | reserved
    mass = 0
    chosen = []
    for p in pool:
        chosen.append(p)
        protected.update((p - 1, p + 1))
        mass += term[p]
        if mass >= target - scale:
            break
    for i in range(lo + 1, m):
        if total <= target:
            break
        if not i % 2 and i not in protected:
            total -= term[i]
            omitted.add(i)
    for q, table in paths.items():
        p = bases[q]
        # Reduce q*total/scale modulo p, cancelling the p-part first.
        unit = scale
        while unit % p == 0:
            unit //= p
        coeff, rem = divmod(q * total, scale // unit)
        if rem:
            raise ValueError(f"high digit failure at {q}")
        residue = coeff * pow(unit, -1, p) % p
        for n in table[residue]:
            omitted.add(n)
            total -= term[n]
    for p in chosen:
        if total - term[p] <= scale:
            break
        total -= term[p]
        omitted.add(p)
    if not 0 < (total - scale) * m < 2 * scale:
        raise ValueError("insufficient calibration")
    return set(interval) - omitted


def verify(m, y, included):
    """Recompute the sum from scratch, independently of the construction."""
    lo = (m + 2) // 3
    assert min(included) == lo and max(included) == m
    assert all(i in included or i + 1 in included for i in range(lo, m))
    s = sum(Fraction(1, i) for i in included)
    assert 1 < s < 1 + Fraction(2, m)
    assert gcd(s.denominator, lcm(*range(1, y + 1))) == 1
    return m, y, len(included), s.denominator.bit_length()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("M, cutoff, set size, reduced denominator bit length")
    for m, y in [(1000, 40), (5046, 80), (10000, 110), (10000, 180)]:
        print(verify(m, y, construct(m, y)))
