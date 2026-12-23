"""Numerical Fourier diagnostic. Floating-point results are evidence only."""
from cmath import exp
from math import ceil, pi, sin


def largest(n):
    hits = bytearray(n*n+1)
    for d in range(n+1, 2*n):
        hits[d::d] = bytes([1])*(n*n//d)
    last = None
    gap = 0
    for m in range(n*n//2, n*n+1):
        if hits[m]:
            if last is not None and m-last > gap:
                gap, left = m-last, last
            last = m
    return left, left+gap


def blocks(n, twice_x, gap):
    # Periodic tent with support radius gap/(4n), integral one.
    radius = gap/(4*n)
    phases = [(twice_x % (2*d))/(2*d) for d in range(n+1, 2*n)]
    direct = sum(max(0, 1-min(x, 1-x)/radius) for x in phases)/radius/(n-1)
    if twice_x % 2:
        assert direct == 0
    roots = [exp(2j*pi*x) for x in phases]
    powers = roots.copy()
    signed = absolute = 0.
    block = 0.
    values = []
    end = 1
    while end < ceil(16/radius):
        end *= 2
    for h in range(1, end+1):
        z = pi*radius*h
        term = 2*(sin(z)/z)**2*sum(powers)/(n-1)
        signed += term.real
        absolute += abs(term)
        block += term.real
        if h & (h-1) == 0:
            values.append(block)
            block = 0.
        powers = [u*v for u, v in zip(powers, roots)]
    tail = 2/(pi*pi*radius**2*end)
    assert abs(direct-1-signed) <= tail + 1e-8
    return direct, signed, absolute, tail, values


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("n left right location direct signed absolute tail_bound signed_blocks")
    for n in (128, 256, 512, 811):
        left, right = largest(n)
        for label, t in (("mid", left+right), ("hit", 2*left)):
            direct, signed, absolute, tail, parts = blocks(n, t, right-left)
            if label == "mid":
                assert direct == 0
            else:
                assert direct > 0
            print(n, left, right, label, *(f"{v:.4f}" for v in
                  (direct, signed, absolute, tail, *parts)))
