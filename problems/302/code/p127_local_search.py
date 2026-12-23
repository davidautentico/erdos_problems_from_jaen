"""Optional search for a standalone dual certificate at height 8191."""
import numpy as np
from collections import defaultdict
from backward_search import layers,matrix,linprog

E=layers(8191)
edges=[set(t) for p in E if p<=127 for t in E[p]]
near=defaultdict(set)
for i,t in enumerate(edges):
    for x in t:
        near[x].add(i)
adj=[set.union(*(near[x] for x in t)) for t in edges]
tri=sorted({tuple(sorted(t|edges[j]|edges[k]))
            for i,t in enumerate(edges) for j in adj[i] if j>i
            for k in adj[i]&adj[j] if k>j and not t&edges[j]&edges[k]})
sets=[tuple(sorted(t)) for t in edges]+tri
M=matrix(sets,8191)
b=np.array([-1]*len(edges)+[-2]*len(tri))
r=linprog(np.ones(8191),M,b,method='highs-ipm')
assert r.success
for t,w in zip(sets,np.floor(-r.ineqlin.marginals*10**7).astype('int64')):
    if w: print(w,*t)
