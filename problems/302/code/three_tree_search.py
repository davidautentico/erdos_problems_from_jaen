"""Optional recursive disjunction, branching on nearly tight edges."""
from three_search import edges,tri,H,matrix,linprog,sys,np
from collections import Counter
cuts=[tuple(map(int,l.split())) for l in open(sys.argv[1]+'.cuts')]
sets=edges+tri+cuts
rhs=[1]*len(edges)+[2]*len(tri)+[3]*len(cuts)
x=np.load(sys.argv[1]+'.npy')
M=matrix(sets,H)
b=-np.array(rhs)
tight=np.flatnonzero(M@x>b-.01)
target=int(sys.argv[2])

def walk(fix,active):
    bounds=[(0,None)]*H
    for v,z in fix:bounds[v-1]=(z,z)
    for step in range(10):
        a=linprog(np.ones(H),M[active],b[active],bounds=bounds,method='highs-ipm')
        assert a.success
        violated=np.flatnonzero(M@a.x>b+1.e-7)
        if not len(violated) or step==9 or a.fun>target-1+.00001:break
        active=np.union1d(active,violated)
    print(fix,round(a.fun,6),file=sys.stderr,flush=True)
    if a.fun>target-1+.00001:
        d=np.floor(-a.ineqlin.marginals*10**9).astype('int64')
        rows=[(int(w),rhs[i],*sets[i]) for i,w in zip(active,d) if w>0]
        print(0,len(rows))
        for row in rows:print(*row)
        sys.stdout.flush()
        return
    assert len(fix)<18
    degree=Counter(v for t in edges for v in t if sum(a.x[i-1] for i in t)<1.001)
    v=max(degree,key=lambda v:degree[v]*min(a.x[v-1],1-a.x[v-1]))
    assert 0.00001<a.x[v-1]<.99999 and v not in dict(fix)
    print(v,0)
    for z in [0,1]:walk(fix+[(v,z)],active)

walk([],tight)
