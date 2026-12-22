"""Rebuild internal charges from rank inputs. Python 3.9+, C++17."""
from fractions import Fraction as Q
from hashlib import sha256
import lzma
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryFile
import frontier
from paths import primes

PS=[3,2]+primes(5003)[2:]
GRID=10**24


def checked(path,digest):
    raw=Path(path).read_bytes()
    assert sha256(raw).hexdigest()==digest
    return lzma.decompress(raw)


def generate(out,binary,data,archive,cells):
    births,changes=frontier.run(binary,data,archive)
    i=extra=last=0
    # Only emit heights where the terminal lower bound rises.
    for h in range(1,17800001):
        while i<len(births) and births[i]<=h:
            i+=1
        if changes[0][0]==h:
            extra=changes.pop(0)[1]
        assert i+extra>=last
        if i+extra>last:
            last=i+extra
            out.write(f'{h} {last}\n'.encode())
    out.write(b'0 0\n')
    ref=checked(Path(data)/'reference.xz','79a3af30cfe22fbf1685f7a363a94a021706fc4130022304597c9672caa8ae39')
    raw=checked(cells,'c04d23b2b97269e2e5580126182ddb8924efb14e94f23cd39eb9b9e2ac22aabb')
    cursor=pos=0
    for p in PS:
        q,n=struct.unpack_from('<II',ref,cursor)
        assert q==p
        cursor+=8
        values=struct.unpack_from(f'<{n}i',ref,cursor)
        cursor+=4*n
        out.write((f'{q} {n} '+' '.join(map(str,values))+'\n').encode())
        tag=f'{p} '.encode()
        while raw.startswith(tag,pos):
            end=raw.index(b'\n',pos)+1
            out.write(raw[pos+len(tag):end])
            pos=end
        out.write(b'0 0 0\n')
    assert pos==len(raw) and cursor==len(ref)
    out.write(b'0 0\n')


def integrate(rows):
    assert [p for p,_,_ in rows]==PS and all(x>=0 and y>=0 for _,x,y in rows)
    rho=Q(1)
    old=merged=Q(0)
    for p,x,y in rows:
        old+=rho*x/GRID
        merged+=rho*y/GRID
        rho*=Q(p-1,p)
    assert old >= 1-Q('0.830964329033428')
    print('internal floors',int(old*10**15),int(merged*10**15))
    gain=Q('0.0001743788090915927106')+Q('0.0000069278581574980589')
    upper=1-merged-gain-Q('0.000058721198407')
    assert upper<=Q('0.828333464205933')
    print('upper ceiling',-((-upper*10**15)//1))
    return upper


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    if sys.argv[1:]==['--table']:
        rows=Path(__file__).with_suffix('.tsv').read_bytes().splitlines()
    else:
        _,binary,*args=sys.argv
        with TemporaryFile() as output:
            with subprocess.Popen([binary],stdin=subprocess.PIPE,stdout=output) as proc:
                generate(proc.stdin,*args)
                proc.stdin.close()
                assert proc.wait()==0
            output.seek(0)
            rows=output.read().splitlines()
            assert rows==Path(__file__).with_suffix('.tsv').read_bytes().splitlines()
    integrate([tuple(map(int,line.split())) for line in rows])
