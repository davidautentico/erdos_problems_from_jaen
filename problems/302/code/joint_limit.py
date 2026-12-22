"""Upper certificate on all internal payments reachable with frozen early stages."""
from array import array
from fractions import Fraction as Q
from pathlib import Path
import sys
import rebuild
import sweep
import joint_test

X=63000000
G=rebuild.GRID
CUT=773
FILE=Path(__file__).with_suffix('.tsv')
SCALE=10**15


def compute(samples):
    grid=list(joint_test.grid())
    child=[0]*len(grid)
    with open(samples,'rb') as f:
        for j in range(len(rebuild.PS)-1,rebuild.PS.index(CUT)-1,-1):
            a=array('i')
            assert a.itemsize==4
            f.seek(4*j*len(grid))
            a.fromfile(f,len(grid))
            p=rebuild.PS[j]
            if p==5003:
                terminal=a
            if p==CUT:
                break
            pos=-1
            for i,h in enumerate(grid):
                while grid[pos+1]<=h//p:
                    pos+=1
                if pos>=0:
                    child[i]+=a[pos]
    # Certify a triangular correction at each end of the grid cell.
    rows=[]
    top=0
    for i,(l,r) in enumerate(zip(grid,grid[1:]+[X+1])):
        u=terminal[i] if r==l+1 else (terminal[i+1] if r<=X else terminal[i]+r-l)
        upper=max(top,u-child[i])
        left=upper-max(top,terminal[i]-child[i])
        right=a[i+1]-a[i] if r<=X else 0
        assert 0<=left<=r-l and 0<=right<=r-l
        top=upper
        rows.append((l,r,top,a[i],left,right))
    return rows


def report(rows):
    end=1
    extra=peak=0
    repeat=Q(0)
    for l,r,top,rank,left,right in rows:
        assert l==end and l<r<=X+1 and 0<=rank<=top<=X
        extra+=-(-(G*(top-rank)*(r-l))//(l*r))
        assert 0<=left<=r-l and 0<=right<=r-l
        extra-=G*(left*(left+1)+right*(right-1))//(2*r*r)
        if l*CUT<=X and top-rank>peak:
            repeat+=Q(top-rank-peak,l*(CUT-1))
            peak=top-rank
        end=r
    assert end==X+1
    rho=Q(1)
    early=base=Q(0)
    for expected,line in zip(rebuild.PS,sweep.TABLE.read_bytes().splitlines()):
        p,_,mass,*_=map(int,line.split())
        assert p==expected
        base+=rho*mass/G
        if p<=CUT:
            early+=rho*(mass+X)/G
        rho*=Q(p-1,p)
        if p==CUT:
            bound=early+rho*(Q(extra,G)+repeat)*Q(CUT,CUT-1)
    ext=(Q('0.0001743788090915927106')+Q('0.0000069278581574980589')
         +Q('0.000058721198407')+Q('0.000000035718269919384439'))
    print('internal cap / 1e15',-((-bound*SCALE)//1))
    print('increase cap / 1e15',-((-(bound-base)*SCALE)//1))
    print('best possible ceiling, lower endpoint / 1e15',int((1-bound-ext)*SCALE))
    assert 1-bound-ext>Q('0.827495987423160')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    rows=[tuple(map(int,l.split())) for l in FILE.read_bytes().splitlines()]
    if sys.argv[1:]!=['--table']:
        assert rows==compute(sys.argv[1])
    report(rows)
