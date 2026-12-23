"""Integer verification for minimum-cover overlap and rank certificates."""
from pathlib import Path
from collections import Counter
from array import array
from joint_test import PS,layers,grid
import sys

HERE=Path(__file__).resolve().parent


def read(rows):
    return tuple(map(int,next(rows).split()))


def triangle(A,G,rows,k,limit):
    count,surcharge=read(rows)
    loads=Counter()
    total=0
    assert surcharge>=0
    for _ in range(count):
        w,*points=read(rows)
        vertices=set(points)
        assert w>0 and len(points)==len(vertices)
        edges=[set(t) for t in A if vertices.issuperset(t)]
        assert edges
        price=1 if len(points)==3 else 2
        if price==2:
            assert not set.intersection(*edges)
        for v in vertices:
            loads[v]+=w
        total+=w*price
    cap=max(loads[v]-surcharge*(v in G) for v in loads)
    assert cap>0 and total>cap*limit+surcharge*k
    print('local sets',k,limit,cap,surcharge,total,total-cap*limit-surcharge*k)


def example():
    E=layers(1680)
    A={t for p in PS if p<41 for t in E[p]}
    B={t for p in (41,43,47) for t in E[p]}
    V=set().union(*A)
    products={t[0] for p in (41,43,47) for t in E[p] if t[0]%p}
    assert len(products)==44
    rows=iter((HERE/'minimum_example.tsv').read_text().splitlines())
    old,full,new=[set(read(rows)) for _ in range(3)]
    for cover,family,n in [(old,A,209),(full,A|B,226),(new,B,48)]:
        assert len(cover)==n and cover<=set().union(*family)
        assert all(cover.intersection(e) for e in family)
    G=V&new
    assert len(G)==35 and G<=products
    for group,k,limit in [(products,7,209),(G,5,209),(G,12,190)]:
        count,surcharge=read(rows)
        assert surcharge>=0
        loads=Counter()
        total=0
        for _ in range(count):
            a,b,c,w=read(rows)
            assert (a,b,c) in A and w>0
            for v in (a,b,c):
                loads[v]+=w
            total+=w
        capacity=max(loads[v]-surcharge*(v in group) for v in V)
        assert capacity>0 and total>capacity*limit+surcharge*k
        print(len(group),k,limit,capacity,surcharge,total)
    triangle(A,G,rows,14,192)
    assert next(rows,None) is None


def verify(file,binary=None,*,backward=False,wide=False):
    prefix='backward' if backward else 'minimum'
    limit=2047 if backward else 1680
    if wide:
        prefix,limit="p89",4095
    dependent=0
    g=grid()
    bounds={}
    stream=iter((HERE/(prefix+'.tsv')).read_text().splitlines())
    anchors=[]
    if binary:
        values=array('i')
        with Path(binary).open('rb') as f:
            values.fromfile(f,len(g)*len(PS))
    def rank(p,h):
        assert p in PS and h in g
        if binary:
            assert bounds[p,h]==values[PS.index(p)*len(g)+g[h]]
        return bounds[p,h]
    for line in (HERE/(prefix+'_inputs.tsv')).read_text().splitlines():
        p,h,r=map(int,line.split())
        assert (p,h) not in bounds and 0<=r<=h
        bounds[p,h]=r
    E=layers(limit)
    for line in stream:
        p,h,value,n,scale=map(int,line.split())
        assert 1<=h<=limit and p in PS and 5<=p<=(89 if wide else 61) and scale>0
        if backward:
            assert p>=29 and h>=1782
        A={t for q in PS if q<=p for t in E[q] if t[-1]<=h}
        V=set().union(*A)
        total=0
        loads=Counter()
        base_load=Counter()
        base_total=0
        for _ in range(n):
            weight,kind,*args=next(stream).split()
            weight=int(weight)
            assert weight>0
            q,*tail=map(int,args)
            if kind=='t':
                vertices=(q,*tail)
                assert vertices in A
                price=1
            elif kind=='s':
                assert p<q and q in PS
                S=set(tail)
                assert all(S.intersection(t) for l in PS if p<l<=q for t in E[l] if t[-1]<=h)
                vertices=V-S
                price=rank(q,h)-len(S)
            elif kind=='p':
                assert q in PS and 2<=q<p
                vertices=set().union(*(t for l in PS[:PS.index(q)+1] for t in E[l] if t[-1]<=h))
                price=rank(q,h)
            elif kind=='h':
                assert 0<q<h
                vertices={v for v in V if v<=q}
                price=rank(p,q)
            else:
                assert kind=='d' and q in PS and q<=p
                vertices={v for v in V if v%q==0}
                price=rank(p,h//q)
            assert set(vertices)<=V
            total+=weight*price
            if backward and kind!='s':
                base_total+=weight*price
                for v in vertices:
                    base_load[v]+=weight
            for v in vertices:
                loads[v]+=weight
        assert max(loads.values())<=scale
        assert value==(total+scale-1)//scale>rank(p,h)
        anchors.append((p,h,value,0))
        if backward:
            cap=max(base_load.values(),default=1)
            dependent+=int((base_total+cap-1)//cap<value)
    assert len(set((p,h) for p,h,*_ in anchors))==len(anchors)
    with Path(file).open('w') as f:
        for row in sorted(anchors):
            print(*row,file=f)
    print(len(anchors),'verified rank improvements')
    if backward:
        print(dependent,'weaken if extension rows are removed')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    example()
    if len(sys.argv)>1:
        verify(*sys.argv[1:])
