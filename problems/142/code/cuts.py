"""Exact effect of cutting minimal residual constraints across parity classes.

The last two columns average the largest nontrivial component size under
the original activity-three leaf law, counting zero when no edge remains.
"""
from argparse import ArgumentParser
from math import log2
from pathlib import Path
from components import split
from tree import edges, leaves
from leaf_pairs import size, compatible_counts
from functools import lru_cache


@lru_cache(maxsize=16384)
def count(mask, constraints):
    return compatible_counts(mask,set(constraints))[:2]


def totals(free,constraints):
    f=z=1
    largest=0
    for mask,group in split(constraints):
        shift=(mask & -mask).bit_length()-1
        a,b=count(mask>>shift,tuple(sorted(e>>shift for e in group)))
        f*=a
        z*=b
        largest=max(largest,size(mask))
        free^=mask
    s=size(free)
    return f<<s,z<<(2*s),largest


def measure(n,limit,stored):
    even=sum(1<<j for j in range(0,n,2))
    f=z=g=w=0
    crossed=before=after=0
    for pins,free,residual in leaves(n,3,limit,edges(n,3)):
        minimal={e for _,group in split(residual) for e in group}
        internal={e for e in minimal if not (e & even and e & ~even)}
        a,b,s=totals(free,minimal)
        c,d,t=totals(free,internal)
        assert s>=t and c>=a and d>=b
        if n<=16:
            assert (c,d)==compatible_counts(free,set(internal))[:2]
        weight=3**size(pins)
        f+=a
        z+=weight*b
        g+=c
        w+=weight*d
        crossed+=weight*b*(len(minimal)-len(internal))
        before+=weight*b*s
        after+=weight*b*t
    assert (f,z)==stored[n]
    u,v=stored[n//2]
    x,y=stored[n-n//2]
    assert f<=g<=u*x and z<=w<=v*y
    print(n,limit,*(round(i,7) for i in
          (log2(g/f),log2(u*x/f),log2(w/z),log2(v*y/z),crossed/z,before/z,after/z)),
          flush=True)


if __name__=='__main__':
    arg=ArgumentParser(description=__doc__)
    arg.add_argument('sizes',type=int,nargs='+')
    args=arg.parse_args()
    stored={}
    for line in Path(__file__).with_name('counts3.txt').read_text().splitlines():
        k,m,*h=map(int,line.split())
        assert k==3
        stored[m]=(sum(h),sum(3**j*c for j,c in enumerate(h)))
    print('n L release1 budget1 release3 budget3 mean_crossed largest_before largest_after')
    for n in args.sizes:
        if n<3 or n not in stored:
            arg.error('n is outside the stored range')
        for limit in (2,3,4):
            measure(n,limit,stored)
