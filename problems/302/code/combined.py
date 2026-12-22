"""Directed bounds for two combinations with Koch. Run with the paths.cpp executable."""
from fractions import Fraction as Q
import sys
from paths import UNIT, primes, labels, run, direct


def certificate(binary):
    for lo, hi in [(11,150),(100,500),(30,700)]:
        assert direct(lo,hi) == run(binary,lo,hi)
    L, M, B = 160000, 1000000, 5000000
    grid = 10**30
    low = high = grid
    extra = 0
    small = []
    cuts = [250000,500000,M,2000000,B]
    bounds = {}
    ps = primes(B)
    i = 0
    for cut in cuts:
        while i < len(ps) and ps[i] <= cut:
            p = ps[i]
            low = low*(p-1)//p
            high = (high*(p-1)+p-1)//p
            if 257 < p <= 5003:
                small.append(p)
            if 5003 < p <= L:
                extra += grid//p
            i += 1
        bounds[cut] = Q(low,grid), Q(high,grid)
    ts = labels()
    assert 1 in ts
    one = 1+Q(extra,grid)
    rest = sum((1 if any(t%p==0 for p in small) else one)*Q(1,t)
               for t in ts if t!=1)
    print("labels, weights (display only)",len(ts),float(one),float(rest),flush=True)
    total = Q(0)
    upper_next = 0
    for cut in reversed(cuts):
        a,b = bounds[cut]
        assert a > upper_next
        w = run(binary,L,cut)
        if cut == B:
            full = Q(w,UNIT)*a
        total += Q(w,UNIT)*(a-upper_next)
        upper_next = b
        print(cut,w,int(total*(one+rest)*10**15),flush=True)
    high_rows = run(binary,M,B)
    print("high rows",high_rows)
    add = full*rest + bounds[B][0]*Q(high_rows,UNIT)*one
    replace = total*(one+rest)
    base = Q("0.830783022366178")-Q("0.000337429064695112")-Q("0.000130422186798795")
    for credit, bound in [(add,Q("0.830311602828140")),(replace,base)]:
        print("credit floor, upper ceiling in 1e-15",int(credit*10**15),
              -((credit-bound)*10**15//1))
    assert Q("0.830311602828140")-add <= Q("0.830301662389078")
    assert base-replace <= Q("0.830299531019600")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    certificate(sys.argv[1])
