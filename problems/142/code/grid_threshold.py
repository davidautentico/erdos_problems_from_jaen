"""Check the two grid partitions and prime weights in grid-threshold.md."""
from math import isqrt, prod


def labels(n, m, q, reverse):
    """Return a part index for each site, in natural order."""
    width = m*q
    end = n//width*width
    ids = [x//width*q+x%q if x < end else x//m for x in range(n)]
    if reverse:
        ids.reverse()
    parts = [[] for _ in range((n+m-1)//m)]
    for x, label in enumerate(ids):
        parts[label].append(x)
    for part in parts:
        assert 1 <= len(part) <= m
        if len(part) >= 2:
            step = part[1]-part[0]
            assert step in (1, q)
            assert all(y-x == step for x, y in zip(part, part[1:]))
    return ids


def check(limit):
    comparisons = cases = 0
    for n in range(3, limit+1):
        primes = []
        for q in range(2, n+1):
            if all(q % j for j in range(2, isqrt(q)+1)):
                primes.append(q)
                if prod(primes) > n:
                    break
        total = prod(primes)
        if total <= n:
            continue
        for m in range(1, n//primes[-1]+1):
            partitions = [(q, labels(n, m, q, False), labels(n, m, q, True))
                          for q in primes]
            for x in range(n):
                for y in range(x):
                    weight = 1
                    for q, left, right in partitions:
                        separated = (left[x] != left[y]) + (right[x] != right[y])
                        assert separated or (x-y) % q == 0
                        weight *= q**separated
                    # Exponentiate the log-weight lower bound to avoid roundoff.
                    assert n*weight >= total
                    comparisons += 1
            cases += 1
    print('Length pairs', cases, 'site pairs', comparisons)


if __name__ == '__main__':
    check(96)
