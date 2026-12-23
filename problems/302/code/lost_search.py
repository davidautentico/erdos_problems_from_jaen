"""Optional joint fractional packing search with both child bounds."""
from p127_search import layers, matrix, linprog, np, sys, PS,defaultdict
from lost import read,HERE
E=layers(8191)

def solve(p,h,x,y,z,v):
    edges=[set(t) for q in E if q<=p for t in E[q] if t[2]<=h]
    near=defaultdict(set)
    for i,t in enumerate(edges):
        for a in t:near[a].add(i)
    adj=[set.union(*(near[a] for a in t)) for t in edges]
    tri=sorted({tuple(sorted(t|edges[j]|edges[k]))
                for i,t in enumerate(edges) for j in adj[i] if j>i
                for k in adj[i]&adj[j] if k>j and not t&edges[j]&edges[k]})
    children=[sorted(set().union(*(t for t in edges if all(a%p for a in t)))),
              sorted(set().union(*(t for t in edges if all(a%p==0 for a in t))))]
    sets=children+[tuple(sorted(t)) for t in edges]+tri
    M=matrix(sets,h)
    b=np.array([-y,-z]+[-1]*len(edges)+[-2]*len(tri))
    active=np.arange(len(edges)+2)
    for step in range(5):
        a=linprog(np.ones(h),M[active],b[active],method='highs-ipm')
        assert a.success
        violated=np.flatnonzero(M@a.x>b+1.e-6)
        if not len(violated) or step==4:break
        active=np.union1d(active,violated)
    d=np.floor(-a.ineqlin.marginals*10**7).astype('int64')
    cap=int(max(-M[active].T@d))
    total=int(-b[active]@d)
    r=(total+cap-1)//cap
    print(p,h,v,r,round(a.fun-v,4),*d[:2],file=sys.stderr,flush=True)
    if r>v:
        rows=[(int(w),*sets[i]) for i,w in zip(active,d) if w and i>=2]
        print(p,h,r,*d[:2],len(rows))
        for row in rows:print(*row)
        sys.stdout.flush()

if __name__=='__main__':
    rows=list(read(HERE/'lost.tsv'))
    jobs={}
    for row in rows:
        p,h,x,y,z,v=row
        if h//256 in (11,27) and v==y+z:jobs[p,h]=row
        jobs[p,h//256]=row
    for row in sorted(set(jobs.values()))[int(sys.argv[1])::4]:solve(*row)
