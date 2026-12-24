"""Optional split on a vertex. Verify each branch by integer loads."""
from three_search import edges,tri,H,matrix,linprog,sys,np
from collections import Counter
cuts=[tuple(map(int,l.split())) for l in open(sys.argv[1]+'.cuts')]
sets=edges+tri+cuts
rhs=[1]*len(edges)+[2]*len(tri)+[3]*len(cuts)
x=np.load(sys.argv[1]+'.npy')
degree=Counter(v for t in edges for v in t if sum(x[i-1] for i in t)<1.001)
choices=sorted(degree,key=lambda v:degree[v]*min(x[v-1],1-x[v-1]),reverse=True)
M=matrix(sets,H)
b=-np.array(rhs)
tight=np.flatnonzero(M@x>b-.01)
for v in choices[int(sys.argv[2])::3][:12]:
    vals=[]
    rows=[]
    for bit in (0,1):
        bounds=[(0,None)]*H
        bounds[v-1]=(bit,bit)
        active=tight
        for step in range(5):
            a=linprog(np.ones(H),M[active],b[active],bounds=bounds,method='highs-ipm')
            assert a.success
            violated=np.flatnonzero(M@a.x>b+1.e-7)
            if not len(violated) or step==4:break
            active=np.union1d(active,violated)
        vals.append(a.fun)
        d=np.floor(-a.ineqlin.marginals*10**9).astype('int64')
        rows.append([(int(w),rhs[i],*sets[i]) for i,w in zip(active,d) if w>0])
    print(v,x[v-1],*vals,flush=True)
    if min(vals)>769.00001:
        with open(sys.argv[1]+'.'+str(v),'w') as f:
            print(v,file=f)
            for block in rows:
                print(len(block),file=f)
                for row in block:print(*row,file=f)
        break
