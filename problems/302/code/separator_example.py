"""Audit the actual separator used by boundary.py, with deterministic tie breaks."""
from collections import Counter
from math import gcd, isqrt
from boundary import components, separator
from check import triples


def example(n=10000, k=100):
    vertices = set(range(1,n+1))
    edges = list(triples(n,isqrt(n)))
    m = k.bit_length()-1
    r = max(i for i in range(1,m+1) if i**250 <= m**249)
    tail = [e for e in edges if e[2]//gcd(*e[1:]) > 2**r]
    # Use a pair list instead of the hyperedge tests in boundary.separator.
    pairs = [(x,y) for a,b,c in tail for x,y in ((a,b),(a,c),(b,c))]
    adj = {v:set() for v in vertices}
    for a,b,c in edges:
        for x,y in ((a,b),(a,c),(b,c)):
            adj[x].add(y)
            adj[y].add(x)
    s = set()
    neighbors = {v:set() for v in vertices}
    for x,y in pairs:
        neighbors[x].add(y)
        neighbors[y].add(x)
        if x not in s and y not in s:
            s.update([x,y])
    matched = len(s)//2
    for x in sorted(s):
        if neighbors[x] <= s:
            s.remove(x)
    assert all(x in s or y in s for x,y in pairs)
    pruned = len(s)
    def parts(block):
        unseen = set(block)
        while unseen:
            stack = [unseen.pop()]
            part = set(stack)
            while stack:
                fresh = adj[stack.pop()] & unseen
                unseen.difference_update(fresh)
                part.update(fresh)
                stack.extend(fresh)
            yield part
    pending = list(parts(vertices-s))
    big = sorted([len(block) for block in pending if len(block)>k],reverse=True)
    while pending:
        block = pending.pop()
        if len(block)>k:
            x = max(block,key=lambda v:(len(adj[v]&block),-v))
            s.add(x)
            pending.extend(parts(block-{x}))
    hist = Counter(map(len,parts(vertices-s)))
    assert max(hist)<=k and sum(i*b for i,b in hist.items())==n-len(s)
    assert hist==Counter(map(len,components(vertices-s,edges)))
    print("N K m r R",n,k,m,r,2**r)
    print("edges tail distinct_pairs matched pruned",len(edges),len(tail),
          len(set(pairs)),matched,pruned)
    print("oversized",big)
    print("cuts total remaining components max isolates",len(s)-pruned,len(s),
          n-len(s),sum(hist.values()),max(hist),hist[1],flush=True)
    return s


if __name__ == '__main__':
    s = example()
    assert s == separator(set(range(1,10001)),list(triples(10000,100)),100)
    print("Original separator matches vertex for vertex.")
