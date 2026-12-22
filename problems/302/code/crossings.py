"""Reproduce the split estimates and optionally the full forward sweep."""
from fractions import Fraction as Q
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys
import joint_test as jt
import joint_prices as jp
import star

ROWS=Path(__file__).with_name('bands.tsv')
TABLE=Path(__file__).with_suffix('.tsv')


def checked(w, exe, name, *args):
    with ROWS.open('rb') as src, (w/name).open('wb') as dst:
        run([exe,*args],stdin=src,stdout=dst,check=True)
    return w/name


def mass(exe, path, expected):
    out=run([exe,path],capture_output=True,check=True)
    lines=out.stdout.splitlines()
    primes=[p for p in jt.PS if 5<=p<727]
    assert len(lines)==len(primes)
    for upper in (False,True):
        rho=Q(1,3)
        score=last=0
        for line,q in zip(lines,primes):
            p,n,m,count,peak=map(int,line.split())
            assert p==q and n>=0
            m+=upper*n
            score+=rho*(m-last)
            rho*=Q(p-1,p)
            last=m
        assert score//10**9==expected
    print(path.name,count,peak,expected,out.stderr.decode().strip())


def verify_full(w, generator, check, integrate):
    plain=checked(w,check,'plain_rows')
    for name,args in [('plain_rows',[]),('expanded',[w/'exact'])]:
        if args:
            assert checked(w,check,name,*args).read_bytes()==ROWS.read_bytes()
        assert run([generator,*args],capture_output=True,check=True).stdout==(w/name).read_bytes()
    mass(integrate,ROWS,3557638476493)
    return plain,ROWS


def small(check,integrate):
    star.check()
    with TemporaryDirectory() as tmp:
        w=Path(tmp)
        edges=jt.layers(64)
        with (w/'64').open('w') as f:
            for h in range(1,65):
                t=jt.rank(tuple(t for p in jt.PS for t in edges[p] if t[2]<=h))
                print(h,h-t,file=f)
        plain=checked(w,check,'isolated')
        small=checked(w,check,'small',w/'64')
        mass(integrate,plain,3242973333367)
        mass(integrate,small,3541997130131)
        active=[(p,{x,y,z}) for a,p,l,r,x,y,z in jp.records(plain) if l<=45000<r]
        assert sum(241<=p<=281 for p,e in active)==24
        assert not any(241<=p<=281 and a==p and l<=45000<r
                       for a,p,l,r,*_ in jp.records(plain))
        # Count neighbours independently. A component of two edges costs one.
        degrees=[sum(bool(e&f) for _,f in active)-1 for _,e in active]
        assert sorted(degrees)==[0]*80+[1]*18


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    check,integrate,*args=sys.argv[1:]
    small(check,integrate)
    rows=jp.records(TABLE)
    if args:
        assert len(args)==13
        assert rows==jp.replay(*args[1:],bands=(args[0],check,integrate))
    old=jp.records(TABLE.with_name("rotation.tsv"))
    assert len(old)==len(rows)==670
    gain=0
    rho=Q(1)
    for (p,a,b,c),(q,z,_,d) in zip(rows,old):
        assert (p,a)==(q,z)
        gain+=rho*(c-d)/jp.G
        rho*=Q(p-1,p)
    assert (gain-Q(670*63000000,jp.G))*10**15//1==4379611446
    jp.integrate(rows,('baseline','isolated','plateau'))
