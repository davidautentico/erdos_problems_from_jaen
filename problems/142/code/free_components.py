"""Components of the arithmetic hypergraph induced on the free points of a leaf.

Uses every surviving full triple, including those with a redundant pinned pair.
Each leaf gets weight F(S)^2 before component relaxations. The resulting
distribution differs from uniform pairs conditioned to reach a common leaf.
"""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from math import log2
from pathlib import Path
from components import split, CUTS
from leaf_pairs import compatible_counts, size
from tree import edges, leaves


@lru_cache(maxsize=16384)
def triple_counts(vertices, edges_tuple):
    return compatible_counts(vertices, set(edges_tuple))


def measure(n, limit, hist):
    aps=edges(n,3)
    weights=Counter()
    for pins,free,residual in leaves(n,3,limit,aps):
        weights[free]+=1
    total=0
    unions=[0]*len(CUTS)
    fmax=zmax=largest=0
    for free, mult in weights.items():
        # All full arithmetic triples are retained after dropping pins.
        full=[edge for edge in aps if edge & free == edge]
        left=free
        f=z=1
        rank=0
        relaxed=[1]*len(CUTS)
        for mask, group in split(full):
            assert mask & left == mask
            left ^= mask
            shift=(mask & -mask).bit_length()-1
            a,b,r=triple_counts(mask >> shift,tuple(sorted(e >> shift for e in group)))
            f*=a
            z*=b
            rank+=r
            for i,c in enumerate(CUTS):
                relaxed[i]*=a*a if size(mask)<=c else b
        f <<= size(left)
        z <<= 2*size(left)
        rank+=size(left)
        if n<=16:
            assert (f,z,rank)==compatible_counts(free,set(full))
        total+=mult*f*f
        for i,v in enumerate(relaxed):
            unions[i]+=mult*(v << (2*size(left)))
        fmax=max(fmax,f)
        zmax=max(zmax,z)
        largest=max(largest,rank)
    number=sum(weights.values())
    F=sum(hist)
    Z=sum(3**i*x for i,x in enumerate(hist))
    assert fmax<=F<=number*fmax and zmax<=Z
    assert total<=number*F*F and total*number>=F*F
    assert unions[0]<=number*Z and unions==sorted(unions) and unions[-1]<=total
    if n<=24:
        assert unions[-1]==total
    return (number,len(weights),largest,log2(F/fmax),log2(Z/zmax),
            *(log2(total/u) for u in unions))


if __name__=='__main__':
    arg=ArgumentParser(description=__doc__)
    arg.add_argument('sizes',type=int,nargs='+')
    args=arg.parse_args()
    lines=Path(__file__).with_name('counts3.txt').read_text().splitlines()
    print('n L leaves distinct max_rank gap1 gap3',*(f'cut{c}' for c in CUTS))
    for n in args.sizes:
        if not 3<=n<=len(lines):
            arg.error('n must be between 3 and the size of the stored table')
        k,m,*h=map(int,lines[n-1].split())
        assert k==3 and m==n
        for limit in (2,3,4):
            row=measure(n,limit,h)
            print(n,limit,*row[:3],*(round(x,7) for x in row[3:]),flush=True)
