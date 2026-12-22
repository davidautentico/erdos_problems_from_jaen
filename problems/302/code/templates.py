"""Loss per exceptional primitive shape, via a necessary condition on its dilation."""
from fractions import Fraction as Q
from exterior import GRID, small, mid, safe, patterns, L
from paths import labels, primes
from band import account


def multiplier_cap():
    # Key is a possible smooth divisor. True permits one extra medium prime.
    divisors={}
    for t in labels():
        least=next((p for p in small if t%p==0),5004)
        light=not any(t%p==0 for p in mid)
        for k,a in patterns():
            h=a<<k
            if a>least or not safe(h*t,3):
                continue
            # Odd part of ht has at most three prime factors, with repetitions.
            odd=[1]
            m=a*t
            for p in small:
                if p>m:
                    break
                while m%p==0:
                    m//=p
                    odd += [p*x for x in odd]
            assert m==1
            for x in set(odd):
                for i in range(k+1):
                    y=x<<i
                    divisors[y]=divisors.get(y,False) or light
    rho=GRID
    extra=0
    for p in primes(L):
        rho=(rho*(p-1)+p-1)//p
        if p>5003:
            extra+=(GRID+p-1)//p
    # Uniformly rounded up. Odd or even d requires d> N/(6c) or N/(3c).
    total=0
    for y,light in divisors.items():
        factor=GRID+extra if light else GRID
        total+=(5 if y%2 else 4)*((factor+y-1)//y)
    return Q(total*rho,6*GRID**2)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    cap=multiplier_cap()
    print('cap rounded up at 1e-12',-((-cap*10**12)//1))
    assert cap<=Q(214855151340,10**12)
    for i,credit in enumerate(account(True)):
        y=L+i*5000
        c=y*(y+1)//2+1
        spare=int(credit*10**15)-53207889519
        limit=Q(spare*c,10**15)//cap if spare>=0 else 'insufficient'
        if y in (160000,200000,215000):
            required={160000:259428,200000:101428,215000:19281}[y]
            assert required*Q(214855151340,10**12)/c<=Q(spare,10**15)
        print(y,c-1,int(credit*10**15),spare,limit)
