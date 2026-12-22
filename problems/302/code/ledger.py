"""Compare reciprocal heights and losses restricted to actual dilations."""
import sys
import subprocess
from paths import primes

G=10**24
L=160000
K=3568286544754718762
F=(250000,500000,1000000)


def test(binary):
    ps=[p for p in primes(900) if p>101]
    used=set()
    rows=[]
    for v in ps:
        n=s=w=0
        for u in reversed(ps):
            if not u<v<3*u or (u+v)//2 not in ps:
                continue
            m=(u+v)//2
            pairs={(u,m),(m,v),(u,v)}
            if pairs.isdisjoint(used):
                used.update(pairs)
                n+=1
                s+=G//(2*m*v)
                w+=G//(2*m*v)+(-G)//(6*m*u)
        if n:
            rows.append([v,n,n,s,w,w])
    assert rows==read([binary,'101','900'])


def read(args):
    return [list(map(int,l.split())) for l in subprocess.check_output(args).splitlines()]


def run(binary):
    test(binary)
    ps=primes(F[-1])
    rough={}
    a=b=G
    simple=G
    power=0
    for p in ps:
        a=a*(p-1)//p
        b=(b*(p-1)+p-1)//p
        if 5003<p<=L:
            simple+=G//p
            power+=G//(p*(p-1))
        if p>L:
            rough[p]=a,b
    cap={f:rough[max(p for p in ps if p<=f)][1] for f in F}
    n=local=heights=full=extra=slab=0
    last=L
    for v,count,same,s,w,t in read([binary]):
        assert last<v and 0<=same<=count and 0<=t<=w<=s
        last=v
        n+=count
        local+=same
        heights+=s
        f=next(x for x in F if x>=v)
        density=rough[v][0]
        full+=density*(simple+power)*w
        extra+=density*power*w
        slab+=max(0,density-cap[f])*simple*t
    print('rows, same tier',n,local)
    print('reciprocal sum and uniform charge floors / 1e24',heights,
          heights*214855151340//10**12)
    print('full, power, slab floors / 1e24',full//G**2,extra//G**2,slab//G**2)
    safe=(extra+slab)//G**2
    print('safe, max debit, remaining / 1e24',safe,K-safe,4354616974*10**9-K+safe)
    assert (n,local)==(69490200,33758603)
    assert safe==35718269919384439 and full//G**2>=K
    assert heights*214855151340//10**12>4354616974*10**9


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    run(sys.argv[1])
