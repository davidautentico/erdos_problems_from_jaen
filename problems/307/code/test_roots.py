"""Exact tests of the finite local steps of roots.md, not the asymptotic construction."""
from itertools import combinations_with_replacement
from math import prod
from random import Random

def sign(x,p):
    return 1 if pow(x,(p-1)//2,p)==1 else -1

def realize(p,k,signs,U,S):
    mod=p**k
    assert sign(U,p)==prod(signs)
    indices={s:[i for i,v in enumerate(signs) if v==s] for s in (-1,1)}
    leftover=next(ids.pop() for ids in indices.values() if len(ids)%2)
    pairs=[(ids[j],ids[j+1]) for ids in indices.values() for j in range(0,len(ids),2)]
    x=next(v for v in range(2,p-1) if sign(v,p)==signs[pairs[0][0]])
    table={0:[]}
    for i,j in pairs[1:]:
        table={(a+v+pow(v,-1,p))%p:vs+[v] for a,vs in table.items()
               for v in range(1,p) if sign(v,p)==signs[i]}
    assert len(table)==p
    target=S-pow(U,-1,mod)
    rest=table[(target-x-pow(x,-1,p))%p]
    target-=sum(v+pow(v,-1,mod) for v in rest)
    for level in range(2,k+1):
        m=p**level
        inv=pow(x,-1,m)
        x=(x-(x+inv-target)*pow(1-inv*inv,-1,m))%m
    out=[0]*13
    out[leftover]=U
    for (i,j),v in zip(pairs,[x]+rest):
        out[i],out[j]=v,pow(v,-1,mod)
    assert prod(out)%mod==U%mod
    assert (sum(pow(v,-1,mod) for v in out)-S)%mod==0
    assert [sign(v,p) for v in out]==signs

rng=Random(307)
for p in (29,37,41,53):
    for k in (1,2,5):
        for neg in range(14):
            signs=[-1]*neg+[1]*(13-neg)
            rng.shuffle(signs)
            u=next(v for v in range(1,p) if sign(v,p)==prod(signs))
            realize(p,k,signs,u+p*rng.randrange(p**(k-1)),rng.randrange(p**k))
print('168 prime-power realizations passed')

# Cross-check all possible sign multisets for the five free pairs.
for p in range(29,500,4):
    if any(p%d==0 for d in range(2,p)): continue
    traces={s:{(v+pow(v,-1,p))%p for v in range(1,p) if sign(v,p)==s} for s in (-1,1)}
    for pattern in combinations_with_replacement((-1,1),5):
        values={0}
        for s in pattern:
            values={(a+b)%p for a in values for b in traces[s]}
        assert len(values)==p
print('All five-pair sumsets passed for primes 29..499 congruent to 1 mod 4')
