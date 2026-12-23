"""Upper comparison from actual covers and disjoint scaled layers."""
from pathlib import Path
from joint_test import PS,layers,rank

HERE=Path(__file__).resolve().parent
HEIGHTS=range(1782,2048)


def envelope(out,all_stages=False):
    E=layers(2047)
    covers=[]
    for line in (HERE/'backward_covers.tsv').read_text().splitlines():
        h,n,*row=map(int,line.split())
        S=set(row)
        assert 1782<=h<=2047 and len(S)==n and 1<=min(S)<=max(S)<=h
        assert all(S.intersection(t) for p in PS if p<=61 for t in E[p] if t[2]<=h)
        covers.append((h,S))
    assert len(covers)==18 and max(h for h,S in covers)==2047
    small=layers(30)
    ordinary=[rank(tuple(t for group in small.values() for t in group if t[2]<=m))
              for m in range(31)]
    bounds={}
    for h in HEIGHTS:
        V=set()
        for p in PS:
            if p<=61:
                for t in E[p]:
                    if t[2]<=h:
                        V.update(t)
                if p==3 or (p<29 and not all_stages):
                    continue
                value=min(len(V&S) for end,S in covers if h<=end)
            else:
                value+=ordinary[h//p]
            bounds[p,h]=value
    with Path(out).open('w') as f:
        for (p,h),value in sorted(bounds.items()):
            print(p,h,value,0,file=f)
    print('optimistic points',len(bounds))


if __name__=='__main__':
    import sys
    if not __debug__:
        raise RuntimeError('Assertions required')
    envelope(sys.argv[1])
