"""Measure the conditional union cost after relaxing whole small components."""
from argparse import ArgumentParser
from math import log2, prod
from pathlib import Path
from tree import bits, edges, leaves
from leaf_pairs import size, compatible_counts

CUTS=(0,3,6,9,12,16,24)


def split(constraints):
    # Only triples and pairs can remain. Drop supersets before connecting.
    unique=set(constraints)
    remaining=[e for e in unique if not any((e^v) in unique for v in bits(e))]
    while remaining:
        group=[remaining.pop()]
        mask=group[0]
        while True:
            out=[]
            before=mask
            for edge in remaining:
                if mask&edge:
                    mask |= edge
                    group.append(edge)
                else:
                    out.append(edge)
            remaining=out
            if mask==before:
                break
        yield mask, set(group)


def measure(n, limit, hist):
    f=z=same=0
    union=[0]*len(CUTS)
    for pins,free,residual in leaves(n,3,limit,edges(n,3)):
        components=[]
        left=free
        for mask,group in split(residual):
            assert mask & left == mask
            left ^= mask
            a,b,_=compatible_counts(mask,group)
            components.append((size(mask),a,b))
        sets=(1<<size(left))*prod(a for _,a,_ in components)
        f+=sets
        same+=sets**2
        compatible=(1<<(2*size(left)))*prod(b for _,_,b in components)
        z+=compatible*3**size(pins)
        if n<=16:
            assert (sets,compatible)==compatible_counts(free,set(residual))[:2]
        for j,c in enumerate(CUTS):
            union[j]+=(1<<(2*size(left)))*prod(a*a if m<=c else b
                                               for m,a,b in components)
    assert f==sum(hist) and z==sum(v*3**i for i,v in enumerate(hist))
    assert union==sorted(union) and union[-1]<=same
    if n<=24:
        assert union[-1]==same
    return [log2(same/u) for u in union]


if __name__=='__main__':
    arg=ArgumentParser(description=__doc__)
    arg.add_argument('sizes',type=int,nargs='+')
    args=arg.parse_args()
    lines=Path(__file__).with_name('counts3.txt').read_text().splitlines()
    print('n L',*(f'cut{c}' for c in CUTS))
    for n in args.sizes:
        k,m,*h=map(int,lines[n-1].split())
        assert k==3 and m==n
        for limit in (2,3,4):
            print(n,limit,*(round(x,7) for x in measure(n,limit,h)),flush=True)
