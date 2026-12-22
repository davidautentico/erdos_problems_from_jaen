"""Regenerate the two prime sweeps or integrate the saved certificate."""
from array import array
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
import zipfile
import tempfile
import frontier
import rebuild

TABLE=Path(__file__).with_suffix('.tsv')
G=rebuild.GRID


def integrate(rows):
    assert [r[0] for r in rows]==rebuild.PS
    rho=Q(1)
    first=last=bonus=limit=0
    count=edges=0
    for p,x,y,m,n,w,u in rows:
        assert min(x,y,m,n,w)>=0
        first+=rho*x/G
        last+=rho*y/G
        bonus+=rho*w/G
        limit+=rho*u/G
        count+=n
        edges+=m
        rho*=Q(p-1,p)
    assert (count,edges)==(6811,174752680)
    assert int(bonus*10**15)==int((bonus+Q(2*count,G))*10**15)==7630529745
    assert -((-limit*10**15)//1)==43815400952
    print("persistent ceiling / 1e15",-((-limit*10**15)//1))
    exterior=(Q('0.0001743788090915927106')+Q('0.0000069278581574980589')
              +Q('0.000058721198407')+Q('0.000000035718269919384439'))
    print('internal floors / 1e15',int(first*10**15),int(last*10**15))
    print('difference of lower estimates / 1e15',int((last-first)*10**15))
    result=1-last-exterior
    print('upper ceiling / 1e15',-((-result*10**15)//1))
    print('remaining / 1e15',-((Q('0.827495987423160')-result)*10**15//1))


def collect(one,two,events,log):
    def records(path):
        return [list(map(int,l.split())) for l in Path(path).read_bytes().splitlines()]
    a,b,c,d=map(records,(one,two,events,log))
    assert len(a)==len(b)==len(c)==len(d)==len(rebuild.PS)
    rows=[]
    for (p,x),(q,y),(r,n,*ends),(s,m,cost,k,delays) in zip(a,b,c,d):
        assert p==q==r==s and delays==0 and len(ends)==n==2*k
        assert sum(t>0 for t in ends)==k
        rows.append((p,x,y,m,k,sum(G//t for t in ends),sum(-(-G//t) for t in ends if t>0)))
    return rows


def check_feedback(samples,next_rows):
    grid={}
    h=1
    while h<=63000000:
        grid[h]=len(grid)
        h+=max(1,min(1024,h//1024))
    a=array('i')
    assert a.itemsize==4
    idx={p:i for i,p in enumerate(rebuild.PS)}
    with Path(samples).open('rb') as f:
        a.fromfile(f,len(idx)*len(grid))
    peaks={}
    rows=Path(next_rows).read_bytes().splitlines()
    assert len(rows)==60758
    for line in rows:
        p,h,r=map(int,line.split())
        assert p>=317
        diff=r-a[idx[p]*len(grid)+grid[h]]
        assert diff>0
        peaks[h]=max(peaks.get(h,0),diff)
    rho=Q(1)
    for p in rebuild.PS[:idx[317]]:
        rho*=Q(p-1,p)
    changes=[]
    top=0
    charge=Q(0)
    for h,v in sorted(peaks.items()):
        if v>top:
            charge+=rho*(v-top)/h
            top=v
            changes.append((h,v))
    assert changes==[(50471,1),(101788,2),(2416524,4),(2977676,6),
                     (2978700,12),(3986316,13)]
    assert -((-charge*10**15)//1)==3223955862
    print('one more forward pass, ceiling / 1e15',-((-charge*10**15)//1))


def replay(prices,sweep,project,front,data,archive,cells):
    with tempfile.TemporaryDirectory() as work:
        w=Path(work)
        exact='finite/b390395.txt'
        with zipfile.ZipFile(archive) as z:
            raw=z.read('Erdos302-Supplement/'+exact)
        assert sha256(raw).hexdigest()==frontier.PINS[exact]
        (w/'exact').write_bytes(raw)
        with (w/'inputs').open('wb') as out:
            rebuild.generate(out,front,data,archive,cells)
        def run(name,args,source='inputs'):
            with (w/name).open('wb') as output,(w/source).open('rb') as inp:
                subprocess.run(args,check=True,stdin=inp,stdout=output)
        (w/'empty').touch()
        run('log',[prices,w/'costs',w/'events'])
        run('first',[sweep,w/'empty',w/'samples'])
        run('extra',[project,w/'samples',w/'costs',w/'exact'])
        run('second',[sweep,w/'extra',w/'end',w/'events',w/'exact'])
        run('next',[project,w/'end',w/'costs',w/'exact'])
        check_feedback(w/'end',w/'next')
        return collect(w/'first',w/'second',w/'events',w/'log')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    rows=[tuple(map(int,l.split())) for l in TABLE.read_bytes().splitlines()]
    if sys.argv[1:]!=['--table']:
        assert rows==replay(*sys.argv[1:])
    integrate(rows)
