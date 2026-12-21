"""Cross-check count.cpp output on stdin by independent direct tests."""
from math import comb, log2
import sys


def brute(n,k):
    masks = [sum(1 << (i+j*d) for j in range(k))
             for i in range(n) for d in range(1,(n-i-1)//(k-1)+1)]
    values = [0]*(n+1)
    for a in range(1<<n):
        if all(a & m != m for m in masks):
            values[bin(a).count("1")] += 1
    return values


def check(n,k,h):
    assert len(h)<=n+1 and min(h)>0
    values = h + [0]*(n+1-len(h))
    if n<=16:
        assert values == brute(n,k), (k,n,values,brute(n,k))
    if n>=k:
        ap = sum(n-(k-1)*d for d in range(1,(n-1)//(k-1)+1))
        assert values[k] == comb(n,k)-ap, (k,n)
    # Reflection pairs up all non-symmetric subsets.
    # A symmetric AP-free set of odd size >1 is impossible.
    if k==3:
        assert all(v%2==0 for v in values[3::2]), (k,n)


if __name__ == '__main__':
    for line in sys.stdin:
        k,n,*h = map(int,line.split())
        check(n,k,h)
        if n%10==0 or n==69:
            print(k,n,len(h)-1,sum(h),round(log2(sum(h))/(len(h)-1),6))
