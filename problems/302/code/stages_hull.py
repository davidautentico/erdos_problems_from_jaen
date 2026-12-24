"""Constrain optimistic ranks by the same difference inequalities as true costs."""
from stages import *
from stages_cost import transfers
from block_transfer import block_moves


def hull(W,C,J):
    spans,prices=block_moves()
    V={p:row.copy() for p,row in W.items()}
    for turn in range(100):
        old={p:row.copy() for p,row in V.items()}
        for i,p in enumerate(primes[1:],1):
            q=primes[i-1]
            if p>=37:
                for h in heights:V[p][h]=min(V[p][h],V[q][h]+prices[p,h])
            for s,row in J.get(p,{}).items():
                for h in heights:V[p][h]=min(V[p][h],V[s][h]+row[h])
            for h,t,c in sorted(spans[p]):
                V[p][h]=min(V[p][h],V[p][t]+c)
        for i in range(len(primes)-1,0,-1):
            p=primes[i]
            q=primes[i-1]
            for h in reversed(heights):
                if h<8191:V[p][h]=min(V[p][h],V[p][h+1])
                if i>=2:V[q][h]=min(V[q][h],V[p][h]-C[p,h//p])
        if V==old:break
    else:raise AssertionError
    assert all(v<=V[p][h] for (p,h),v in C.items() if h in heights)
    print('upper rounds',turn,flush=True)
    return V
