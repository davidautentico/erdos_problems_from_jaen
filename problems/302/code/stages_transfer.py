"""Combine three decision trees and exact multi-layer prices."""
from stages import *
from stages_cost import transfers
from three import audit,leaves
from three_transfer import transport
from runs import extract

targets={3921:540,7095:900,8167:1014}


def combine(C,dest,J):
    W={p:[0]*8192 for p in primes}
    for h,r in targets.items():
        path=HERE/f'stages_{h}.tsv'
        assert audit(path,h)==r
        U=transport(list(leaves(path,h)))
        print('tree',h,C[127,h],U[127][h],flush=True)
        assert U[127][h]>=r>C[127,h]
        for p in primes:W[p]=list(map(max,W[p],U[p]))
    bare={p:row.copy() for p,row in W.items()}
    for h in targets:
        print('joint price',h,J[127][89][h],sum(J[p][q][h] for p,q in zip(thresholds,thresholds[1:]+(89,))),flush=True)
    propagate(C,W,dest,False,J)
    propagate(C,bare,str(dest)+'.bare',False)
    assert bare==W
    print('increases',[(p,sum(W[p][h]>r for (q,h),r in C.items() if q==p and h in heights)) for p in thresholds])
