"""Arithmetic certificate for the extra omission density. Python 3.9+."""
from math import isqrt
from fractions import Fraction as Q
import subprocess
import sys

UNIT = 10**20


def primes(n):
    flags = bytearray([1])*(n+1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(n)+1):
        if flags[p]:
            flags[p*p::p] = bytes((n-p*p)//p+1)
    return [p for p in range(n+1) if flags[p]]


def isolated(x, limit):
    # Both roles of x in the triple. Equality with limit is allowed.
    for d in range(1, x):
        if x*x % d:
            continue
        if x + x*x//d < limit:
            return False
        if d*2 != x and max(x, x*x//d-x) < limit:
            return False
    return True


def labels():
    ps = primes(5003)
    small = [p for p in ps if 11 <= p <= 257]
    candidates = {1} | {p for p in ps if p>=11}
    for p in small:
        candidates.update(p*q for q in ps if p<=q and p*q<=10000)
    return sorted(t for t in candidates if isolated(t,6*t) and isolated(2*t,6*t))


def run(binary, low, high):
    output = subprocess.check_output([binary, str(low), str(high)], text=True)
    rows, overlaps, total = map(int, output.split())
    assert rows >= overlaps >= 0 and total >= 0
    return total


def direct(low, high):
    # Independent sweep over small windows. Recompute the greedy packing at each cut.
    ps = [p for p in primes(high) if p>low]
    events = {}
    for p in ps:
        for q in ps:
            if not p < q < 3*p:
                continue
            w = (p+q)//2
            if w not in ps:
                continue
            a = (UNIT+6*p*w-1)//(6*p*w)
            b = UNIT//(2*q*w)
            if a < b:
                events.setdefault(a, []).append((1,(p,w,q)))
                events.setdefault(b, []).append((-1,(p,w,q)))
    active = set()
    total = prev = 0
    for end, changes in sorted(events.items()):
        used = set()
        for p,w,q in sorted(active):
            edge = (p*q, 2*p*w, 2*q*w)
            if used.isdisjoint(edge):
                total += end-prev
                used.update(edge)
        for sign, row in changes:
            if sign == 1:
                active.add(row)
            else:
                active.remove(row)
        prev = end
    return total


def certificate(binary):
    for low, high in [(11, 150), (100, 500), (30, 700)]:
        assert direct(low, high) == run(binary, low, high)
    print("Small sweeps passed.", flush=True)
    high = 5000000
    scale = 10**30
    rho = scale
    for p in primes(high):
        rho = rho*(p-1)//p
    weight = sum((Q(1,t) for t in labels()), Q(0))
    print("rho and weight (display only)", rho/scale, float(weight), flush=True)
    total = run(binary, 160000, high)
    credit = Q(total, UNIT)*Q(rho, scale)*weight
    print("path integral numerator", total)
    print("credit rounded down in units of 10^-12", int(credit*10**12))
    assert credit > Q(1,100000)
    print("Extra omission density exceeds 1/100000.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O so the checks are enabled.")
    certificate(sys.argv[1])
