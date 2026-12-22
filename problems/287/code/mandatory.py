"""Generate or check consecutive mandatory omissions using integer arithmetic."""
from math import gcd, isqrt, lcm
from pathlib import Path
import sys

from complete import primes

START, STOP = 40, 256
CERT = Path(__file__).with_name("mandatory.txt")


def score(j):
    return sum(lcm(*range(1, j + 1)) // i for i in range(1, j + 1))


def small_test(limit=65536):
    # Mark every multiple of every prime for the exact L(j) H_j test.
    # An adjacent pair z,z+1 witnesses all maxima M with
    # z+1 <= M <= (27/10)(z-1), while both labels remain active.
    through = [0] * (limit + 1)
    strict = [0] * (limit + 1)
    scores = [0]
    while scores[-1] < limit:
        scores.append(score(len(scores)))
    for p in primes(limit):
        j = next(index for index, value in enumerate(scores) if value >= p)
        last = min(limit, j * p - 1)
        for n in range(p, last+1, p):
            through[n] = max(through[n], last)
            # log M >= 0.69 floor(log2 n) for M>=n. The score is checked too.
            end = (69 * (n.bit_length() - 1) * p - 1) // 200
            if end >= n:
                strict[n] = max(strict[n], min(last, end))

    def failures(expiry):
        right = 0
        missed = []
        for m in range(3, limit+1):
            z = m-1
            right = max(right, min(27*(z-1)//10, expiry[z], expiry[m]))
            if m > right:
                missed.append(m)
        return missed

    missed = failures(through)
    strong = failures(strict)
    print("lcm test missed:", missed)
    print("last miss with conservative 2M/log M cutoff:", max(strong))
    return missed


def brute(m):
    scale = lcm(*range(1, m+1))
    w = [0] + [scale//i for i in range(1, m+3)]
    suffix = [sum(w[i+1:m+1]) for i in range(m+1)]

    def visit(i, total):
        if i > m or total > scale or total + suffix[i] < scale:
            return
        if i == m:
            assert total != scale
        else:
            for j in (i+1, i+2):
                visit(j, total + w[j])
    for start in range(2, m):
        visit(start, w[start])


def small_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def early(b):
    top = 1 << b
    for q in range(top//2-1, 3*top//8, -2):
        if small_prime(q) and small_prime(2*q+1):
            return q
    raise ValueError(b)


def generate(b):
    top = 1 << b
    s = b - 19 if b < 60 else b - 26
    # q = odd * 2^s + 1, 2q + 1 prime
    for k in range((top >> (s+1))-1, (3*top) >> (s+3), -2):
        q = (k << s) + 1
        p = 2*q + 1
        if gcd(p*q, TRIAL) > 1:
            continue
        if pow(2, p-1, p) != 1 or pow(2, q-1, q) != 1:
            continue
        for a in range(3, 60):
            if pow(a, (q-1)//2, q) == q-1:
                return k, a
    raise ValueError(b)


def certify(b, k, a):
    s = b - 19 if b < 60 else b - 26
    q = (k << s) + 1
    # Each prime factor of q has order of a divisible by 2^s.
    assert 0 < k < 2**s and k % 2 == 1
    assert pow(a, (q-1)//2, q) == q-1
    # For p=2q+1 each prime divisor has order of 2 dividing 2q.
    # Orders 1 and 2 are impossible, since gcd(p,3)=1.
    p = 2*q + 1
    assert gcd(p, 3) == 1 and pow(2, 2*q, p) == 1
    return q


def block(b, q):
    top = 1 << b
    p = 2*q + 1
    # For every M in [top,2top), both sites 2q,p are in the span.
    assert p <= top and 27*(2*q-1) >= 10*(2*top-1)
    assert 69*b*q > 200*(2*top-1)
    assert score((2*top-1)//q) < q
    assert score((2*top-1)//p) < p


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    if sys.argv[1:] == ["--generate"]:
        from math import prod
        TRIAL = prod(primes(5000))
        data = [(b, *generate(b)) for b in range(START, STOP)]
        CERT.write_text("".join(f"{b} {k} {a}\n" for b, k, a in data))
    for m in small_test():
        brute(m)
    for b in range(16, START):
        block(b, early(b))
    data = [list(map(int, row.split())) for row in CERT.read_text().splitlines()]
    assert [row[0] for row in data] == list(range(START, STOP))
    for b, k, a in data:
        block(b, certify(b, k, a))
    print("All maxima through 2^%d - 1 checked" % STOP)
