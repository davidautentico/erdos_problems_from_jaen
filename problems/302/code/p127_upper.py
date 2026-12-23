"""Bound the effect of replacing every rank on the 4096..8191 interval."""
from pathlib import Path
from joint_test import PS,layers
from removal_small import minimum as rank

HERE=Path(__file__).resolve().parent
HEIGHTS=range(4096,8192)


def envelope(out):
    E=layers(8191)
    covers=[]
    for line in (HERE/'p127_covers.tsv').read_text().splitlines():
        h,n,*row=map(int,line.split())
        S=set(row)
        assert h in HEIGHTS and len(S)==n and 1<=min(S)<=max(S)<=h
        assert all(S.intersection(t) for p in PS if p<=127 for t in E[p] if t[2]<=h)
        covers.append((h,sum(1<<v for v in S)))
    assert len(covers)==129 and max(h for h,S in covers)==8191
    small=layers(62)
    ordinary=[rank(tuple(t for group in small.values() for t in group if t[2]<=m))
              for m in range(63)]
    born=[0]*8192
    count=0
    with Path(out).open('w') as f:
        for p in PS:
            if p<=127:
                for a,b,c in E[p]:
                    born[c]|=(1<<a)|(1<<b)|(1<<c)
                if p==3:
                    continue
                vertices=0
                values=[]
                for h,mask in enumerate(born):
                    vertices|=mask
                    if h in HEIGHTS:
                        values.append(min((vertices&S).bit_count() for end,S in covers if h<=end))
            else:
                values=[v+ordinary[h//p] for h,v in zip(HEIGHTS,values)]
            previous=-1
            for h,v in zip(HEIGHTS,values):
                assert v>=previous
                if v>previous:
                    print(p,h,v,0,file=f)
                    count+=1
                previous=v
    print(count,'upper comparison jumps')


if __name__=='__main__':
    import sys
    if not __debug__:
        raise RuntimeError('Assertions required')
    envelope(sys.argv[1])
