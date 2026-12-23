"""Optional sparse search with two-hit constraints. Run one shard per process."""
from backward_search import layers, matrix, linprog, np, sys, PS,grid
from collections import defaultdict


def solve(E,p,h):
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
    # Add violated local constraints in batches.
    active=np.arange(len(edges))
    for step in range(5):
        a=linprog(np.ones(h),M[active],b[active],method='highs-ipm')
        assert a.success
        violated=np.flatnonzero(M@a.x>b+1.e-6)
        if not len(violated) or step==4:break
        active=np.union1d(active,violated)
    d=np.floor(-a.ineqlin.marginals*10**7).astype('int64')
    cap=int(max(-M[active].T@d))
    total=int(-b[active]@d)
    return (total+cap-1)//cap,[(int(w),*sets[i]) for i,w in zip(active,d) if w]


if __name__=='__main__':
    E=layers(8191)
    g=grid()
    U=np.memmap(sys.argv[1],'i',mode='r').reshape(len(PS),len(g))
    for t in range(8191,4095,-512):
        h=max(x for x in g if x<=t)
        p=[43,61,83,97][int(sys.argv[2])]
        value,rows=solve(E,p,h)
        old=U[PS.index(p),g[h]]
        print(p,h,value,old,file=sys.stderr,flush=True)
        if value>old:
            print(p,h,value,len(rows))
            for row in rows:print(*row)
            sys.stdout.flush()
