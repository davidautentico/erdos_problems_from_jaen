"""Restrict a cover to prefixes by assigning each edge to one selected vertex."""
from collections import Counter
from joint_test import layers,PS
from p127 import HERE,read
from removal_small import minimum


def build(path):
    E=layers(8191)
    small=layers(62)
    rank=[minimum(tuple(t for group in small.values() for t in group if t[2]<=m))
          for m in range(63)]
    extra=list(read(HERE/'block_covers.tsv'))
    assert all(r[0] in (89,127) for r in extra)
    with open(path,'w') as f:
        for P,start,end,name in [(61,1782,2047,'backward'),(89,2048,4095,'p89'),(127,4096,8191,'p127')]:
            covers=list(read(HERE/(name+'_covers.tsv')))
            covers.extend(r[1:] for r in extra if r[0]==P)
            edges=[]
            for p in PS:
                if p<=P:
                    edges.extend(t for t in E[p] if t[2]<=end)
                    if p==3:continue
                    edges.sort(key=lambda t:t[2])
                    degree=Counter(v for t in edges for v in t)
                    values=[10000]*(end+1)
                    for h,n,*row in covers:
                        S=set(row)
                        assert start<=h<=end and len(S)==n and 1<=min(S)<=max(S)<=h
                        used=set()
                        for a,b,c in edges:
                            if c>h:break
                            if a in used or b in used or c in used:continue
                            x=max(S.intersection((a,b,c)),key=lambda v:(degree[v],-v))
                            if c>start:values[c-1]=min(values[c-1],len(used))
                            used.add(x)
                        values[h]=min(values[h],len(used))
                    assert values[end]<10000
                    for h in range(end-1,start-1,-1):
                        values[h]=min(values[h],values[h+1])
                else:
                    for h in range(start,end+1):values[h]+=rank[h//p]
                last=-1
                for h in range(start,end+1):
                    if values[h]>last:
                        last=values[h]
                        print(p,h,last,0,file=f)


if __name__=='__main__':
    import sys
    build(sys.argv[1])
