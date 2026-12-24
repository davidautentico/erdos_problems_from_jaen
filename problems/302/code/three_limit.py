"""Grant arbitrary rank inputs at selected heights and prime stages."""
from runs import estimates,tighten,primes,heights,HERE,propagate


def comparisons(upper,C,w):
    W=tighten(estimates(upper),HERE/'runs_covers.tsv')
    for name in ('band','narrow','cap'):
        U={p:[0]*8192 for p in primes}
        for p in primes:
            for h in heights:
                region=h>=4096 if name=='cap' else 5632<=h<=6143
                if region or (name!='band' and p>=97):
                    U[p][h]=W[p][h]
        propagate(C,U,w/('three'+name),False)
