"""Optimistic grants at successive prime thresholds, with the original band retained."""
from runs import estimates,tighten,primes,heights,HERE,read,propagate
from shared_replay import merge

thresholds=(127,113,109,107,103,101,97)


def grant(W,threshold,out):
    C={(p,h):v for p,h,v in read(HERE/'three_inputs.tsv')}
    U={p:[0]*8192 for p in primes}
    for p in primes:
        for h in heights:
            if 5632<=h<=6143 or (97<=p<127 if threshold==0 else p>=threshold):U[p][h]=W[p][h]
    propagate(C,U,out,False)
