"""Small independent enumeration by centering at r and generating p, q."""
from collections import Counter
import sys
from exterior import sweep, primes, UNIT, safe
from paths import isolated


def check(binary,P=43,L=101,B=3200):
    ps=set(primes(B))
    high={p for p in ps if p>L}
    types=[(k,1) for k in range(1,8)]+[(k,a) for k in (1,2) for a in ps if 4*(1<<k)<a<=P]
    types.sort()
    mult={a<<k:(k,a) for k,a in types}
    sums={h*r for h in mult for r in ps if r>P}
    counts,widths=Counter(),Counter()
    seen={}
    used_paths=set()
    for h,(k,a) in mult.items():
        for r in ps:
            if r<=P or r*h>=2*B:
                continue
            s=h*r
            for p in high:
                for d,q in [(0,s-p),(1,p+s)]:
                    if q not in high or not p<q<3*p:
                        continue
                    if d and (not 5*p<3*q or not 2*q<5*p or p+q in sums or
                              s-p in high or (h==2 and r>L and
                              (2*p-r in high or 2*q-r in high))):
                        continue
                    x,y,z=sorted([p*q,p*s,q*s])
                    assert x*(y+z)==y*z
                    # Check actual vertex collisions with several admissible multipliers.
                    for t in (1,11,17,37,41):
                        if t!=1 and t<a:
                            continue
                        for e in ([1,47] if r>L else [1]):
                            for v in (x,y,z):
                                vertex=t*e*v
                                if d==0 and h==2:
                                    used_paths.add(vertex)
                                else:
                                    assert vertex not in seen,(vertex,seen.get(vertex),(h,p,q,r,d,t,e))
                                    seen[vertex]=(h,p,q,r,d,t,e)
                    if d==0 and h==2:
                        continue
                    width=UNIT//z-((UNIT+3*s*p-1)//(3*s*p))
                    if width>0:
                        key=k,a,d,int(r>L)
                        counts[key]+=1
                        widths[key]+=width
    assert used_paths.isdisjoint(seen)
    for k,a,d,j,n,w in sweep(binary,types,(P,L,B)):
        assert n==counts[k,a,d,j] and w==widths[k,a,d,j]
    for x in range(1,1500):
        for ratio in (3,4):
            assert safe(x,ratio)==isolated(x,x*ratio)
    print('Checked rows, scaled vertices, incidence tests',sum(counts.values()),len(seen),2998)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    check(sys.argv[1])
