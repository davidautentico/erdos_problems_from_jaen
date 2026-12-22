"""Variable elimination on the joint boundary of a reciprocal-triple instance."""
from itertools import product
from math import isqrt
from boundary import assignments, components, evaluate, internal, separator
from check import maximum, triples


def eliminate(s, factors):
    remaining = set(s)
    width = 0
    while remaining:
        adj = {x:set() for x in remaining}
        for scope, table in factors:
            for x in scope:
                adj[x].update(scope)
        x = min(remaining, key=lambda a: (len(adj[a]), a))
        active = [(scope,t) for scope,t in factors if x in scope]
        rest = [(scope,t) for scope,t in factors if x not in scope]
        names = tuple(sorted(adj[x]-{x}))
        width = max(width, len(names))
        tab = {}
        for v in assignments(names):
            tab[tuple(v[a] for a in names)] = min(
                z + evaluate(active, {**v, x:z}) for z in (0,1))
        factors = rest+[(names,tab)]
        remaining.remove(x)
    return evaluate(factors,{}), width


def joint(n, k):
    vertices = set(range(1,n+1))
    edges = list(triples(n,isqrt(n)))
    s = separator(vertices, edges, k)
    blocks = list(components(vertices-s, edges))
    factors = []
    for edge in edges:
        if s.issuperset(edge):
            factors.append((edge,{a:0 if any(a) else n+1
                                  for a in product((0,1), repeat=3)}))
    arity = 0
    for part in blocks:
        local = [e for e in edges if not part.isdisjoint(e)]
        scope = tuple(sorted(s.intersection(x for e in local for x in e)))
        arity = max(arity, len(scope))
        table = {tuple(pins[x] for x in scope):internal(part,local,pins)
                 for pins in assignments(scope)}
        factors.append((scope,table))
    optimum, width = eliminate(s, factors)
    return n-optimum, len(s), arity, width


if __name__ == '__main__':
    print("N K f(N) boundary max_block_arity induced_width")
    for n in range(2,49):
        exact = maximum(range(1,n+1), list(triples(n,isqrt(n))))
        for k in (6,12):
            row = joint(n,k)
            assert row[0] == exact
            if n%12 == 0:
                print(n,k,*row)
