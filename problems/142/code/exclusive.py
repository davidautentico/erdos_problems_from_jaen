"""Small exact distributions of the two exclusive cover numbers."""
from collections import Counter
from itertools import product
from math import comb, exp, log2
from tree import edges, bits


def size(x):
    return bin(x).count('1')


def hit(choices,active):
    if not active:
        return 0
    return 1+min(hit(choices^v,tuple(e for e in active if not v & e))
                 for v in bits(active[0]&choices))


def inspect(family,allowed,k,arithmetic=False):
    f=len(allowed)
    h=log2(f)
    delta=h-max(map(size,allowed))
    a=(k-1)/(2**(k-1)-1)
    b=(1-(1-k/(2**k-1))/log2(2*(1-2**(-k))))/4
    stats=Counter()
    lhs,rhs=Counter(),Counter()
    # Check the marked-projection identity at each exact overlap, in each
    # fiber with X and the exterior of Y fixed.
    for x,y in product(allowed,repeat=2):
        u=x|y
        active=[e for e in family if e & u == e]
        proj={e & ~y for e in active}
        d=size(x&y)
        for mask in proj:
            if any(other!=mask and mask & other==other for other in proj):
                continue
            j=size(mask)
            lhs[x,u,d,j]+=j
            if j==1:
                common=x&y
                for e in active:
                    if e & ~y==mask:
                        common &= e
                for i in range(size(common)+1):
                    rhs[x,u,d-i,i+1]+=comb(size(common),i)
    assert lhs==rhs
    for x,y in product(allowed,repeat=2):
        u=x|y
        active=tuple(e for e in family if e & u == e)
        s=hit(x & ~y,active)
        t=hit(y & ~x,active)
        if arithmetic:
            # Check the component bound directly, keeping the isolates out.
            parts=[]
            for e in active:
                keep=[]
                for p in parts:
                    if e & p:
                        e |= p
                    else:
                        keep.append(p)
                parts=keep+[e]
            assert sum((size(c)/(k*k*(k-1)/2))**0.5 for c in parts)<=(s+t)/2+1e-12
        stats[size(x&y),s,t]+=1
    assert all(stats[d,t,s]==u for (d,s,t),u in stats.items())
    ground=0
    for u in allowed:
        ground |= u
    for e in family:
        ground |= e
    covers=Counter((size(u),hit(ground & ~u,tuple(family))) for u in allowed)
    for theta in (0.01,0.2,0.7,1,2,4,8):
        z=(1+exp(theta))/2
        p=exp(theta)/(1+exp(theta))
        factor=(1-2**(-k))/(1-p**k)
        moment=sum(c*exp(theta*i)*factor**j for (i,j),c in covers.items())
        assert moment<=f*z**size(ground)*(1+1e-10)
        limit=f*f*((3+exp(theta))/4)**h
        for weight in (lambda s,t:s,lambda s,t:(s+t)/2):
            moment=sum(c*exp(theta*(d+a*weight(s,t)/2+b*delta))
                       for (d,s,t),c in stats.items())
            assert moment<=limit*(1+1e-10)
    return sum(c*s for (d,s,t),c in stats.items())/(f*f)


def antichains(family,start,allowed,n):
    inspect(family,allowed,max([2]+list(map(size,family))))
    count=1
    for e in range(start,1<<n):
        if e in allowed:
            count+=antichains(family+[e],e+1,[u for u in allowed if u & e != e],n)
    return count


if __name__=='__main__':
    count=antichains([],1,list(range(32)),5)
    assert count==7580
    print(count,'families on five sites')
    for k,n in ((3,11),(4,9),(5,8)):
        family=edges(n,k)
        allowed=[x for x in range(1<<n) if all(x & e != e for e in family)]
        print(k,n,inspect(family,allowed,k,True))
