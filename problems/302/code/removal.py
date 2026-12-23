"""Verify simultaneous old-edge deletions with a choice of new cover for each endpoint."""
from pathlib import Path
from functools import lru_cache
import joint_test as jt
import sys

HERE=Path(__file__).resolve().parent


@lru_cache(None)
def largest(x):
    for p in jt.PS[1:2]+jt.PS[:1]+jt.PS[2:]:
        if p*p>x:
            break
        if x%p==0:
            return max(p,largest(x//p))
    return x


@lru_cache(None)
def star(x):
    # x smallest, or one of the two larger denominators
    for_edges=[]
    divisors=[1]
    m=x
    while m>1:
        p=largest(m)
        power=1
        base=divisors[:]
        while m%p==0:
            m//=p
            divisors.extend(d*power*p for d in base)
            power*=p*p
            divisors.extend(d*power for d in base)
    for d in divisors:
        if d>=x:
            continue
        q,r=divmod(x*x,d)
        if not r:
            for_edges.extend([(x,x+d,x+q), (x-d,x,q-x), (x-d,q-x,x)])
    return [(e,max(map(largest,e))) for e in for_edges if e[0]<e[1]<e[2]<=719**2]


def verify(file,dest):
    rows=(HERE/'shared.tsv').read_text().splitlines()
    triples=[e for group in jt.layers(719).values() for e in group]
    offers=set()
    groups={}
    accepted=[]
    conflict={k:{k} for k in range(1,720)}
    for t in triples:
        for k in t:
            conflict[k].update(t)
    for line in Path(file).read_text().splitlines():
        i,end,x,a,u,b,v,c,w=map(int,line.split())
        assert 1<=i<=len(rows)
        p,q,h,n,*s=map(int,rows[i-1].split())
        assert a*b+a*c==b*c and 0<a<b<c<=end<p*p
        assert max(map(largest,(a,b,c)))<p
        primes=jt.PS[jt.PS.index(p):jt.PS.index(q)+1]
        assert all(end//l<=h//l for l in primes)
        pivot={a:u,b:v,c:w}
        cover=set(s)
        assert pivot[x]
        def valid(z,y):
            if z:
                if pivot[z] not in cover:
                    return False
                # Only check edges containing the displaced point.
                r=pivot[z]
                if z!=r:
                    if largest(r)<p:
                        return False
                    l=largest(r)
                    if l not in primes:
                        return False
                    m=end//l
                    k=r//l
                    if k<=m and max(k,l-k)<=m and l*(l-k) not in cover and k*(l-k) not in cover|{z}:
                        return False
                    if any(t[2]<=m and k in t and not any(j!=k and j*l in cover for j in t)
                           for t in triples):
                        return False
                replacement=(cover-{r})|{z}
            else:
                replacement=cover
            return y in replacement or all(replacement.intersection(e)
                for e,f in star(y) if f<p and e[2]<=end)
        choices=[]
        for y in pivot:
            for z in (0,y,x):
                if valid(z,y):
                    if z and pivot[z]!=z:
                        choices.append(pivot[z])
                    break
            else:
                break
        else:
            accepted.append(line)
            branch=({a,b,c},set(choices),end)
            groups.setdefault((i,p,q,n),[]).append(branch)
            offers.add((p,q,c,end,n-1))
    for (i,p,q,n),branches in groups.items():
        used=set()
        forbidden=set()
        left,right=1,p*p-1
        count=0
        for edge,pivots,end in sorted(branches,key=lambda t:-t[2]):
            if used & edge or forbidden & pivots:
                continue
            left=max(left,max(edge))
            right=min(right,end)
            if left>right:
                break
            count+=1
            offers.add((p,q,left,right,n-count))
            used.update(edge)
            for r in pivots:
                l=largest(r)
                forbidden.update(l*j for j in conflict[r//l])
                forbidden.add(l*(l-r//l))
    print(len(offers),'interval prices')
    with Path(dest).open('w') as f:
        for offer in sorted(offers):
            print(*offer,file=f)
    return accepted


if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions")
    found=verify(*sys.argv[1:3])
    print(len(found))
    if len(sys.argv)==4:
        Path(sys.argv[3]).write_text(''.join(line+'\n' for line in found))
