"""Split the conditional parent and the independent reconstruction at H."""
import json
import sys
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
from tempfile import TemporaryFile
import subprocess
import rebuild
import frontier

G=rebuild.GRID
H=17800000
PIN='109d539995fbd314497f902c354185a4c4b2a30a42024d75be2801f101afe27c'


def balance(data,inside):
    data=Path(data)
    parent=(data/'parent.json').read_bytes()
    assert sha256(parent).hexdigest()==PIN
    c=Q(json.loads(parent)['upper_exact'])
    def load(name):
        return list(map(int,rebuild.checked(data/name,frontier.PINS[name]).split()))
    paid=load('paid23.xz')
    births=load('previous-thr.xz')
    assert len(paid)==115001 and births==sorted(births) and births[-1]==H
    assert births[paid[-1]-1]<len(paid)<=births[paid[-1]]
    # Sum through 115000 directly. Then telescope each rank to H.
    mass=sum(G*r//(i*(i+1)) for i,r in enumerate(paid) if i)
    mass+=G*paid[-1]//len(paid)
    mass+=sum(G//h for h in births[paid[-1]:])
    mass-=G*len(births)//(H+1)
    rho=Q(1)
    merged=0
    rows=Path(rebuild.__file__).with_suffix('.tsv').read_text().splitlines()
    for row,p in zip(rows,rebuild.PS):
        q,_,x=map(int,row.split())
        assert p==q
        merged+=rho*x/G
        rho*=Q(p-1,p)
    assert len(rows)==len(rebuild.PS)
    def report(name,x,upper=False):
        y=x*10**15
        print(name,'ceiling / 1e15' if upper else 'floor / 1e15',
              -((-y)//1) if upper else y//1)
    # Subtract one grid unit for the negative terminal endpoint.
    target=1-c-rho*Q(mass-1,G)
    report('outside required',target,True)
    # For paying the outside count we instead need a lower estimate.
    lower=1-c-rho*Q(mass+len(paid)+len(births),G)
    assert lower<=target
    ceiling=1-lower-rho*Q(inside,G)
    report('with inherited outside assumption',ceiling,True)
    report('with isolation and zero loss',ceiling-Q('0.000057562506493'),True)
    tail=merged-rho*Q(inside+H,G)
    report('recovered internal tail',tail)
    old=Q('0.0001743788090915927106')+Q('0.0000069278581574980589')
    recovered=tail+old
    report('tail plus v0.3 exterior',recovered)
    report('shortfall',target-recovered,True)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    binary,front,data,archive,cells=sys.argv[1:]
    with TemporaryFile() as output:
        with subprocess.Popen([binary,'--inside'],stdin=subprocess.PIPE,stdout=output) as proc:
            rebuild.generate(proc.stdin,front,data,archive,cells)
            proc.stdin.close()
            assert proc.wait()==0
        output.seek(0)
        lines=output.read().splitlines()
    assert lines[:-1]==Path(rebuild.__file__).with_suffix('.tsv').read_bytes().splitlines()
    tag,inside,excess,rank=lines[-1].split()
    assert tag==b'inside'
    print('inside units, excess heights, terminal rank',int(inside),int(excess),int(rank))
    balance(data,int(inside))
