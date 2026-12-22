"""Finite tests of the interpolation theorem and the union statistic. Python 3.9+."""
from itertools import combinations
from math import log, log2
from pathlib import Path
from tree import edges

TOL = 1e-10


def ratio(hist, k, p):
    t = p/(1-p)
    z = sum(a*t**j for j, a in enumerate(hist))
    return (log(z)+(len(hist)-1)*log(1-p))/log(sum(p**j for j in range(k)))


def test_hist(hist, k):
    r = len(hist)-1
    f = sum(hist)
    z = sum(a*3**j for j,a in enumerate(hist))
    h = log2(f)
    c = 2-log(4*(1-0.75**k))/log(2*(1-0.5**k))
    loss = 2*h-log2(z)
    assert c*(h-r)-TOL <= loss <= 2*(h-r)+TOL
    values = [ratio(hist,k,p) for p in (0.1,0.25,0.5,0.75,0.9)]
    assert all(a+TOL >= b for a,b in zip(values,values[1:]))
    assert log(hist[-1])/log(k) <= values[-1]+TOL
    return h,loss,abs(loss-c*(h-r))<TOL


def check_all(n):
    # Enumerate all antichains of nonempty subsets, including the empty
    # antichain, by recursion on sorted masks. Forbidden singleton points
    # and supersets containing them are immaterial to the equality test.
    count = 0

    def visit(family, first, allowed):
        nonlocal count
        effective = [e for e in family if e & (e-1)]
        k = max([2]+[bin(e).count('1') for e in effective])
        hist = [0]*(n+1)
        for mask in allowed:
            hist[bin(mask).count('1')] += 1
        while not hist[-1]:
            hist.pop()
        _,_,sharp = test_hist(hist,k)
        expected = all(bin(e).count('1')==k for e in effective) and all(
            not a & b for a,b in combinations(effective,2))
        assert sharp==expected, (family,hist)
        count += 1
        for e in range(first,1<<n):
            if e in allowed:
                visit(family+[e],e+1,{x for x in allowed if x&e!=e})

    visit([],1,set(range(1<<n)))
    return count


def pair_counts(n,k):
    # Independent check of P_0. Compute the maximum packing for every
    # union, then count ordered pairs via subset convolution by OR.
    size=1<<n
    aps=edges(n,k)
    packing=[0]*size
    for u in range(size):
        packing[u]=max((1+packing[u^e] for e in aps if e&u==e),default=0)
    pairs=[int(not a) for a in packing]
    for i in range(n):
        bit=1<<i
        for u in range(size):
            if u&bit:
                pairs[u]+=pairs[u^bit]
    pairs=[x*x for x in pairs]
    for i in range(n):
        bit=1<<i
        for u in range(size):
            if u&bit:
                pairs[u]-=pairs[u^bit]
    result=[0]*(n//k+1)
    for u,num in enumerate(pairs):
        assert num>=0
        if not packing[u]:
            assert num==3**bin(u).count('1')
        result[packing[u]]+=num
    if n<=11:
        allowed=[u for u in range(size) if not packing[u]]
        direct=[0]*len(result)
        for x in allowed:
            for y in allowed:
                direct[packing[x|y]]+=1
        assert result==direct
    return result


def check_blocks():
    for k in range(3,8):
        for copies in range(1,4):
            # Powers of three have no nonconstant arithmetic triples.
            b=2*k-1
            base=[3**i for i in range(copies)]
            blocks=[{b*a+i for i in range(k)} for a in base]
            universe=set().union(*blocks)
            found={frozenset(x+i*(y-x) for i in range(k))
                   for x in universe for y in universe if x<y
                   if all(x+i*(y-x) in universe for i in range(k))}
            assert found==set(map(frozenset,blocks))
            proper=range((1<<k)-1)
            good=sum((x|y)!=(1<<k)-1 for x in proper for y in proper)
            assert good==4**k-3**k


if __name__=='__main__':
    check_blocks()
    total=check_all(5)
    assert total==7580
    print('Antichains on five labelled points excluding the empty edge:',total)
    print('n k r H H-r -log2(P0) P0 P1')
    for line in Path(__file__).with_name('counts3.txt').read_text().splitlines():
        k,n,*hist=map(int,line.split())
        h,loss,_=test_hist(hist,k)
        if n<=16:
            pairs=pair_counts(n,k)
            assert sum(pairs)==sum(hist)**2
            assert pairs[0]==sum(a*3**j for j,a in enumerate(hist))
        if n in (3,6,9,12,16,30,50,69):
            print(n,k,len(hist)-1,round(h,6),round(h-len(hist)+1,6),
                  round(loss,6),format(2**(-loss),'.7g'),
                  round(sum(pairs[:2])/sum(pairs),6) if n<=16 else '-')
