"""Optional generation of fractional vectors at stage 127."""
from p127_search import layers,matrix,np,linprog,defaultdict,sys
E=layers(8191)
for h in list(range(1791,8192,64))[int(sys.argv[1])::4]:
    p=127
    edges=[set(t) for q in E if q<=p for t in E[q] if t[2]<=h]
    near=defaultdict(set)
    for i,t in enumerate(edges):
        for x in t:near[x].add(i)
    adj=[set.union(*(near[x] for x in t)) for t in edges]
    tri=sorted({tuple(sorted(t|edges[j]|edges[k]))
                for i,t in enumerate(edges) for j in adj[i] if j>i
                for k in adj[i]&adj[j] if k>j and not t&edges[j]&edges[k]})
    sets=[tuple(sorted(t)) for t in edges]+tri
    M=matrix(sets,h)
    b=np.array([-1]*len(edges)+[-2]*len(tri))
    active=np.arange(len(edges))
    for step in range(20):
        a=linprog(np.ones(h),M[active],b[active],method='highs-ipm')
        assert a.success
        violated=np.flatnonzero(M@a.x>b+1.e-7)
        if not len(violated):break
        active=np.union1d(active,violated)
    else:raise AssertionError
    F=[(x,int(np.ceil(y*10**6))+1) for x,y in enumerate(a.x,1) if y>0]
    print(h,len(F))
    for row in F:print(*row)
    sys.stdout.flush()
