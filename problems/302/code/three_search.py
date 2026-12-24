"""Optional sparse LP search with short odd cycles of triples."""
from p127_search import layers,matrix,np,linprog,sys
from runs_fraction import constraints
from collections import defaultdict
from itertools import combinations

def instance(h,p):
    return constraints({q:t if q<=p else [] for q,t in layers(h).items()})


H=5922
edges,tri=instance(H,127)


def cycles(x):
    adj=defaultdict(list)
    for t in edges:
        for i,c in enumerate(t):
            a,b=t[i-2],t[i-1]
            w=x[a]+x[b]+2*x[c]-1
            if w<.999999 and max(x[a],x[b])<.999999:
                adj[a].append((b,c,w))
                adj[b].append((a,c,w))
    for v in adj:adj[v].sort(key=lambda row:row[2])
    cuts=set()
    def walk(v,path,extra,budget):
        for b,c,w in adj.get(v,()):
            if w>=budget:break
            if c in path or c in extra or b in extra:continue
            if len(path)==5:
                if b==path[0] and v>path[1]:
                    cuts.add(tuple(sorted(path+extra+[c])))
            elif b>path[0] and b not in path:
                walk(b,path+[b],extra+[c],budget-w)
    for v in adj:walk(v,[v],[],.999999)
    return cuts


def extend(x):
    import subprocess
    data=[' '.join(map(str,x)),str(len(edges))]
    data+=[' '.join(map(str,t)) for t in edges]
    data+=[' '.join(map(str,(len(t),*t))) for t in tri]
    raw=subprocess.check_output([sys.argv[2],'3',str(H)],input='\n'.join(data),text=True)
    return {tuple(map(int,row.split())) for row in raw.splitlines()}


def search(stop=769.0001):
    sets=edges+tri
    rhs=[1]*len(edges)+[2]*len(tri)
    active=np.arange(len(edges))
    for step in range(40):
        M=matrix(sets,H)
        b=-np.array(rhs)
        a=linprog(np.ones(H),M[active],b[active],method='highs-ipm')
        assert a.success
        violated=np.flatnonzero(M@a.x>b+1.e-7)
        print(step,a.fun,len(violated),file=sys.stderr,flush=True)
        if not len(violated):
            d=np.floor(-a.ineqlin.marginals*10**9).astype('int64')
            with open(sys.argv[1],'w') as f:
                for i,w in zip(active,d):
                    if w>0:print(w,rhs[i],*sets[i],file=f)
            np.save(sys.argv[1],a.x)
            cuts=(cycles(np.r_[0,a.x])|extend(a.x))-set(sets)
            print('cycles',len(cuts),file=sys.stderr,flush=True)
            with open(sys.argv[1]+'.cuts','w') as f:
                for t in sorted(set(sets[len(edges)+len(tri):])|cuts):print(*t,file=f)
            if not cuts or a.fun>stop:break
            violated=np.arange(len(sets),len(sets)+len(cuts))
            sets.extend(sorted(cuts))
            rhs.extend([3]*len(cuts))
        active=np.union1d(active,violated)


if __name__=='__main__':search()
