"""Optional search for the fractional comparison on the old layer."""
from lost_search import E,PS,defaultdict,linprog,matrix,np
from itertools import combinations
edges=[set(t) for q in PS if q<=37 for t in E[q] if t[2]<=2906]
near=defaultdict(set)
for i,t in enumerate(edges):
    for x in t:near[x].add(i)
adj=[set.union(*(near[x] for x in t)) for t in edges]
tri=sorted({tuple(sorted(t|edges[j]|edges[k]))
            for i,t in enumerate(edges) for j in adj[i] if j>i
            for k in adj[i]&adj[j] if k>j and not t&edges[j]&edges[k]})
M=matrix(edges+tri,2906)
a=linprog(np.ones(2906),M,[-1]*len(edges)+[-2]*len(tri),method='highs-ipm')
assert a.success
for x,y in enumerate(a.x,1):
    if y>0:print(x,int(np.ceil(y*10**6))+1)
