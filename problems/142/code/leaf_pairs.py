"""Exact pair and pin statistics for the decision tree. Python 3.9+."""
from argparse import ArgumentParser
from math import log2
from pathlib import Path
from tree import edges, leaves, bits


def size(x):
    return bin(x).count("1")


def compatible_counts(mask, constraints):
    """Return Z(1), Z(3), r by disjoint deletion/contraction."""
    if 0 in constraints:
        return 0, 0, -1
    if not constraints:
        n = size(mask)
        return 1 << n, 1 << (2*n), n
    forced = 0
    for e in constraints:
        if e & (e-1)==0:
            forced |= e
    if forced:
        return compatible_counts(mask & ~forced,
                                 {e for e in constraints if not e & forced})
    degree = {}
    for e in constraints:
        for x in bits(e):
            degree[x] = degree.get(x, 0)+1
    x = max(degree, key=degree.get)
    f0,z0,r0 = compatible_counts(mask^x, {e for e in constraints if not e&x})
    f1,z1,r1 = compatible_counts(mask^x, {e & ~x for e in constraints})
    return f0+f1,z0+3*z1,max(r0,1+r1)


def analyze(n, limit):
    aps=edges(n,3)
    result=[]
    exact={}
    for leaf,(pins,free,constraints) in enumerate(leaves(n,3,limit,aps)):
        f,z,r=compatible_counts(free,set(constraints))
        result.append((size(pins), f,z,r+size(pins)))
        if n<=11:
            x=free
            while True:
                if all(x & e != e for e in constraints):
                    exact[pins|x]=leaf
                if not x:
                    break
                x=(x-1)&free
    f=sum(a for _,a,_,_ in result)
    z=sum(3**p*b for p,_,b,_ in result)
    same=sum(a*a for _,a,_,_ in result)
    same_free=sum(b for _,_,b,_ in result)
    if n<=11:
        assert same==sum(exact[x]==exact[y] for x in exact for y in exact)
        assert same_free==sum(exact[x]==exact[y] and (x|y) in exact
                              for x in exact for y in exact)
    assert same_free<=min(z,same)
    assert z<=3**max(p for p,_,_,_ in result)*same_free
    assert same*len(result)>=f*f
    return (len(result),f,z,same,same_free,max(v for _,_,_,v in result))


if __name__=='__main__':
    arg=ArgumentParser(description=__doc__)
    arg.add_argument('n',type=int,nargs='?',default=24)
    arg.add_argument('limits',type=int,nargs='*',default=[2,3])
    args=arg.parse_args()
    if not 3<=args.n<=69 or min(args.limits)<2:
        arg.error('Require 3 <= n <= 69 and L >= 2')
    lines=Path(__file__).with_name('counts3.txt').read_text().splitlines()
    print('n L leaves loss pin_cost collision_cost conditional_loss')
    for line in lines[2:args.n]:
        k,n,*hist=map(int,line.split())
        for limit in args.limits:
            leaves_n,f,z,same,same_free,r=analyze(n,limit)
            assert k==3 and f==sum(hist) and r==len(hist)-1
            assert z==sum(3**i*a for i,a in enumerate(hist))
            loss=log2(f*f/z)
            pin=log2(z/same_free)
            collision=log2(f*f/same)
            within=log2(same/same_free)
            assert abs(loss-(collision+within-pin))<1e-10
            if n<=6 or n%4==0 or n==args.n:
                print(n,limit,leaves_n,*(round(x,5) for x in
                      (loss,pin,collision,within)),flush=True)
