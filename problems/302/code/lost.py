"""Find transitions from improved to unchanged regular ranks."""
from block_transfer import extract,primes,heights,HERE,read
from joint_test import grid
from collections import Counter


def losses(A,B):
    for h in grid():
        if h not in heights:continue
        for i,p in enumerate(primes[2:],2):
            q=primes[i-1]
            assert B[p,h]>=A[p,h]
            if B[q,h]>A[q,h] and B[p,h]==A[p,h]:
                yield p,h,A[q,h],B[q,h],B[p,h//p],B[p,h]


def report(a,b):
    rows=list(losses(extract(a),extract(b)))
    print(len(rows),Counter(p for p,*_ in rows))
    for j in (11,27):
        R=[r for r in rows if r[1]//256==j]
        print(j,len(R),Counter(p for p,h,x,y,z,v in R if y+z==v))
    return rows


def optimistic(upper,old,path):
    from block_transfer import propagate
    W={p:[0]*8192 for p in primes}
    for p,h,v,_ in read(upper):
        if p in W:W[p][h]=v
    for p in primes:
        for h in heights:W[p][h]=max(W[p][h],W[p][h-1])
    U={p:[0]*8192 for p in primes}
    for p,h,x,y,z,v in read(HERE/'lost.tsv'):
        assert W[p][h]>=v
        U[p][h]=W[p][h]
    propagate(old,U,path,False)


def families():
    from itertools import combinations
    from joint_test import layers
    E=layers(8191)
    stage={t:q for q in primes for t in E[q]}
    loss={(p,h):(y,z,v) for p,h,x,y,z,v in read(HERE/'lost.tsv')}
    data=iter(read(HERE/'lost_weights.tsv'))
    seen=set()
    for p,h,r,a,b,n in data:
        assert (p,h) not in seen and 0<=a and 0<=b and n>0
        seen.add((p,h))
        y,z,v=loss[p,h]
        loads=Counter()
        total=a*y+b*z
        for q in primes:
            if q>p:continue
            for t in E[q]:
                if t[-1]<=h and (all(x%p for x in t) or all(x%p==0 for x in t)):
                    for x in t:loads[x]=b if x%p==0 else a
        rows=[]
        for _ in range(n):
            w,*D=next(data)
            assert w>0 and D==sorted(set(D)) and 1<=D[0] and D[-1]<=h
            edges=[set(t) for t in combinations(D,3) if stage.get(t,999)<=p]
            assert edges
            total+=w*(1+int(not set.intersection(*edges)))
            for x in D:loads[x]+=w
            rows.append((w,*D))
        cap=max(loads.values())
        assert (total+cap-1)//cap==r>v
        yield p,h,r,a,b,rows


def repaired(old,path,wide):
    from block_transfer import propagate
    from p127 import transport
    F=list(families())
    U={p:[0]*8192 for p in primes}
    if wide:
        U=transport(True,1782,[(p,h,r,rows) for p,h,r,a,b,rows in F if not a+b])
    for p,h,r,a,b,rows in F:U[p][h]=max(U[p][h],r)
    propagate(old,U,path,False)
    prev=Counter()
    for p,h,r,_ in read(path):prev[p,h]=r
    checks=Counter()
    for p in primes:
        m=0
        for h in heights:
            m=max(m,prev[p,h])
            prev[p,h]=m
    for p,h,x,y,z,v in read(HERE/'lost.tsv'):
        if prev[p,h]>v:checks[h//256]+=1
    print('repairs',sum(checks.values()),sorted(checks.items()))


def example():
    """Check all intersecting triples of edges needed for the fractional barrier."""
    from joint_test import layers
    from collections import defaultdict
    E=layers(2906)
    F=dict(read(HERE/'lost_fraction.tsv'))
    assert all(1<=x<=2906 and y>=0 for x,y in F.items())
    assert 276000000<=sum(F.values())<=281000000
    edges=[set(t) for q in primes if q<=37 for t in E[q]]
    near=defaultdict(set)
    for i,t in enumerate(edges):
        assert sum(F.get(x,0) for x in t)>=10**6
        for x in t:near[x].add(i)
    adj=[set.union(*(near[x] for x in t)) for t in edges]
    for i,t in enumerate(edges):
        for j in adj[i]:
            if j<=i:continue
            for k in adj[i]&adj[j]:
                if k<=j or t&edges[j]&edges[k]:continue
                assert sum(F.get(x,0) for x in t|edges[j]|edges[k])>=2*10**6
    S={12,6,20,10,24,18,21,66,7}
    assert F.keys()<=near.keys()
    assert S<=set().union(*(t for q in primes if q<=41 for t in E[q] if t[2]<=70))
    assert all(S.intersection(t) for q in primes if q<=41 for t in E[q] if t[2]<=70)
    assert (41,2906,272,276,9,285) in read(HERE/'lost.tsv')
    assert any((p,h,r,a,b)==(41,2906,297,0,0) for p,h,r,a,b,_ in families())
    print('fractional mass in millionths',sum(F.values()))
