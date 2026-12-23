"""Generate primal and dual witnesses at the run of largest summed gaps."""
from p127_search import layers,matrix,np,linprog,defaultdict,sys
from runs import band
E=layers(5922)
for p in band[1:]:
    edges=[set(t) for q in E if q<=p for t in E[q]]
    near=defaultdict(set)
    for i,t in enumerate(edges):
        for x in t:near[x].add(i)
    adj=[set.union(*(near[x] for x in t)) for t in edges]
    tri=sorted({tuple(sorted(t|edges[j]|edges[k]))
                for i,t in enumerate(edges) for j in adj[i] if j>i
                for k in adj[i]&adj[j] if k>j and not t&edges[j]&edges[k]})
    sets=[tuple(sorted(t)) for t in edges]+tri
    M=matrix(sets,5922)
    b=np.array([-1]*len(edges)+[-2]*len(tri))
    active=np.arange(len(edges))
    for step in range(20):
        a=linprog(np.ones(5922),M[active],b[active],method='highs-ipm')
        assert a.success
        violated=np.flatnonzero(M@a.x>b+1.e-7)
        if not len(violated):break
        active=np.union1d(active,violated)
    else:raise AssertionError
    d=np.floor(-a.ineqlin.marginals*10**9).astype('int64')
    cap=int(max(-M[active].T@d))
    total=int(-b[active]@d)
    r=(total+cap-1)//cap
    F=[(x,int(np.ceil(y*10**8))+20) for x,y in enumerate(a.x,1) if y>0]
    rows=[(int(w),*sets[i]) for i,w in zip(active,d) if w>0]
    print(p,r,len(rows),len(F))
    for row in rows+F:print(*row)
    print(p,r,sum(y for x,y in F)/10**8,file=sys.stderr,flush=True)
    sys.stdout.flush()
