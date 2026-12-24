"""Sharp cover prices of the new edges at the last seven stages."""
from functools import lru_cache
from collections import Counter
from joint_test import layers
from stages import thresholds


@lru_cache(None)
def cost(E):
    if not E:return 0
    d=Counter(v for t in E for v in t)
    if max(d.values())==1:return len(E)
    # A vertex of degree one may be replaced by any other member of its edge.
    t=min(E,key=lambda t:(sum(d[x]>1 for x in t),-sum(d[x] for x in t)))
    candidates=[x for x in t if d[x]>1] or [t[0]]
    return 1+min(cost(tuple(e for e in E if x not in e)) for x in candidates)


def prices():
    E=layers(8191)
    result={}
    for p in thresholds:
        cross=[t for t in E[p] if any(v%p for v in t)]
        assert len({v for t in cross for v in t if v%p})==len(cross)
        for m in range(8191//p+1):
            R=tuple(sorted(tuple(x//p for x in t if not x%p)
                           for t in E[p] if t[-1]<=m*p))
            assert all(t[-1]%p==0 for t in E[p])
            result[p,m]=cost(tuple(t for t in R if len(t)==3)),cost(R)
    return result


if __name__=='__main__':
    P=prices()
    for p in thresholds:
        print(p,[(m,b-a) for (q,m),(a,b) in P.items() if q==p and a<b])


def joint(h,primes,graph=None):
    """Minimum cover of the union of the specified new layers."""
    if graph is None:graph=layers(8191)
    E={p:[t for t in graph[p] if t[-1]<=h] for p in primes}
    external=Counter(v for p in primes for t in E[p] for v in t if v%p)
    assert all(all(v%p for p in primes) for v in external)
    shared=sorted(v for v in external if external[v]>1)
    groups=[]
    for p in primes:
        part=[(tuple(v//p for v in t if v%p==0),sum(1<<shared.index(v) for v in t if v in shared))
              for t in E[p]]
        mask=0
        for t,m in part:mask|=m
        groups.append((mask,part,{}))
    best=10**9
    for s in range(1<<len(shared)):
        value=s.bit_count()
        for mask,part,known in groups:
            key=s&mask
            if key not in known:
                known[key]=cost(tuple(sorted(t for t,m in part if not m&key)))
            value+=known[key]
        if value<best:
            best=value
            selected=[v for i,v in enumerate(shared) if s>>i&1]
    return best,selected,len(shared)


def transfers():
    from runs import heights
    E=layers(8191)
    out={}
    for i,top in enumerate(thresholds):
        out[top]={}
        for j in range(i,len(thresholds)):
            sub=thresholds[i:j+1]
            q=thresholds[j+1] if j+1<len(thresholds) else 89
            values=[0]*8192
            group_events=sorted({1782}|{t[-1] for p in sub for t in E[p] if t[-1]>=1782})
            for h in group_events:
                values[h]=joint(h,sub,E)[0]
            for h in heights:values[h]=max(values[h-1],values[h])
            out[top][q]=values
    return out
