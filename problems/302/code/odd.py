"""Finite odd-interval experiment for Erdős 302."""
from collections import Counter, defaultdict
from math import isqrt, gcd
from check import triples


def odd_test(n):
    base = set(range(1,n//4+1,2)) | set(range(n//2+1,n+1))
    added = set(range(1,n//3+1,2))-base
    conflicts = defaultdict(list)
    for a,b,c in triples(n,isqrt(n)):
        if a in added and b > n//2:
            assert b%2 == c%2 == 0
            conflicts[a].append((b,c))
    baseline = base | (added-set(conflicts))
    # Buy all endpoints that each free at least three single-conflict candidates.
    # Each such candidate is counted at most twice across the batch.
    bought = set()
    live = {a:set(edges) for a,edges in conflicts.items()}
    while True:
        gain = Counter(t for pairs in live.values() if len(pairs)==1
                       for pair in pairs for t in pair)
        batch = {t for t in gain if gain[t]>=3}
        if not batch:
            break
        bought.update(batch)
        live = {a:{e for e in pairs if batch.isdisjoint(e)} for a,pairs in live.items()}
        live = {a:es for a,es in live.items() if es}
    kept = (base-bought) | (added-set(live))
    assert len(kept)>=len(baseline)
    assert all(not kept.issuperset(e) for e in triples(n,isqrt(n)))
    return (len(added),len(conflicts),sum(map(len,conflicts.values())),
            len(baseline),len(bought),len(kept))


if __name__ == '__main__':
    print("N candidates conflicting triples no_swaps upper_removed retained")
    for n in (1000,10000,100000,1000000):
        print(n,*odd_test(n))
