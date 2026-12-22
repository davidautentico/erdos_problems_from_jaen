"""Reproduce the two numerical diagnostics, keeping simulation and proof separate."""
from math import ceil, exp, log, log2
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).parent


def rows(name):
    for line in (ROOT / name).read_text().splitlines():
        yield line.split()


def exact_quadrature(n, h, grid):
    # In this function only, the expected sizes use the full size table.
    # The derivation is analytic. Floating-point comparisons are diagnostics.
    last = ceil(grid * log(100*n))
    m = []
    for i in range(last+1):
        weights = [x*exp(-i*j/grid) for j,x in enumerate(h)]
        m.append(sum(j*w for j,w in enumerate(weights))/sum(weights))
    lo = sum(m[1:])/grid
    hi = sum(m[:-1])/grid+n*exp(-last/grid)
    assert lo <= log(sum(h)) <= hi
    assert hi-lo <= (len(h)-1)/grid+0.0100001
    return lo/log(2),hi/log(2)


if __name__ == '__main__':
    for fields in rows('counts3.txt'):
        k,n,*h = map(int, fields)
        assert k==3
        lo,hi = exact_quadrature(n,h,64)
        if n==64:
            print('size table at n=64: lower, true log2 F, upper', lo,log2(sum(h)),hi)
    print('n Simpson32 Simpson64 log_grid_midpoint G/F G/(F log2 F)')
    simulated = [list(map(float, r)) for r in rows('samples.txt')]
    alternate = [list(map(float, r)) for r in rows('log_samples.txt')]
    for n in sorted(set(int(r[0]) for r in simulated)):
        a = [r for r in simulated if r[0]==n]
        b = [r for r in alternate if r[0]==n]
        assert len(a)==4 and len(b)==2
        simpson = [mean(r[5] for r in a if r[1]==s) for s in (32,64)]
        mid = mean((r[5]+r[6])/2 for r in b)
        g = mean(r[7] for r in b)
        print(n,*(round(x,5) for x in (*simpson,mid,g,g/mid)))
