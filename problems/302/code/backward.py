"""Close the weighted anchors over all heights, using distinct largest entries."""
from minimum_check import HERE,verify
from joint_test import PS,layers,grid
from pathlib import Path
from array import array
import sys


def inputs(path):
    stream=iter((HERE/'backward.tsv').read_text().splitlines())
    keys={(p,h) for p in PS if 29<=p<=61 for h in range(1782,2048)}
    for line in stream:
        p,h,v,n,z=map(int,line.split())
        for _ in range(n):
            w,k,q,*_=next(stream).split()
            q=int(q)
            if k in ('s','p'):keys.add((q,h))
            if k=='h':keys.add((p,q))
            if k=='d':keys.add((p,h//q))
    g=grid()
    a=array('i')
    with Path(path).open('rb') as f:
        a.fromfile(f,len(g)*len(PS))
    with (HERE/'backward_inputs.tsv').open('w') as f:
        for p,h in sorted(keys):
            print(p,h,a[PS.index(p)*len(g)+g[h]],file=f)


def close(path,binary=None):
    verify(path,binary,backward=True)
    old={(p,h):r for p,h,r in (map(int,line.split()) for line in
         (HERE/'backward_inputs.tsv').read_text().splitlines())}
    g=grid()
    if binary:
        a=array('i')
        with Path(binary).open('rb') as f:
            a.fromfile(f,len(g)*len(PS))
        assert all(a[PS.index(p)*len(g)+g[h]]==r for (p,h),r in old.items())
    points={(p,h):v for p,h,v,_ in (map(int,line.split()) for line in Path(path).read_text().splitlines())}
    E=layers(2047)
    births=set()
    count=0
    with Path(path).open('w') as out:
        for p in PS:
            if p>61:break
            births.update(t[2] for t in E[p])
            if p<29:continue
            def scan(seeds):
                w={h:seeds.get((p,h),old[p,h]) for h in range(1782,2048)}
                for h in range(2047,1782,-1):
                    w[h-1]=max(w[h-1],w[h]-(h in births))
                for h in range(1783,2048):
                    w[h]=max(w[h],w[h-1])
                return w
            plain=scan({})
            enhanced=scan(points)
            for h,v in enhanced.items():
                if v>old[p,h]:
                    print(p,h,v,0,file=out)
                    count+=v>plain[h]
    print('strict vs height propagation alone',count)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    close(*sys.argv[1:])
