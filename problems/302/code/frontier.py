"""Recompute the gain over the v0.4 terminal profile. See proofs/frontier.md."""
from bisect import bisect_right
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import lzma
import subprocess
import sys
import zipfile
from paths import primes

PINS = {
    'paid23.xz': '570ce83515f51d146c19e7c02ee8e84bd816fb3c3c3e9462cdaca5ed83ccafc5',
    'previous-thr.xz': '0ebc86c1560aeef0e37124feae401e4603f996f5d34b438c50827e277d0c9d0f',
    'terminal.xz': '834e37385cff4ea7407863611c0d16a42959cf40a7e9c3f8299321566d74889d',
    'upper/base-profile.tsv': '1505e2b4db7065f3e647dff09586331840b5b6bca095f9592d1080160a6107aa',
    'finite/b390395.txt': 'b127c80e2bad3eb09a3cbd0fd665402b94e91b308c7e0a58161449fd5a131163',
}


def run(binary, data, archive):
    def read(name):
        if name.endswith('.xz'):
            raw = (Path(data)/name).read_bytes()
        else:
            with zipfile.ZipFile(archive) as z:
                raw = z.read('Erdos302-Supplement/'+name)
        assert sha256(raw).hexdigest() == PINS[name]
        return lzma.decompress(raw) if name.endswith('.xz') else raw

    old = list(map(int,read('paid23.xz').split()))
    threshold = list(map(int,read('previous-thr.xz').split()))
    assert threshold == sorted(threshold) and len(old)==115001
    local = {h:r for p,h,r in (map(int,line.split()) for line in
             read('terminal.xz').splitlines()) if p==5003}
    koch = list(map(int,read('upper/base-profile.tsv').split()))
    exact = read('finite/b390395.txt')
    assert len(koch)==100000 and len(exact.splitlines())==1781
    H = 17800000
    end = 285000
    base = []
    anchors = []
    rank = prev = 0
    units = 0
    for h in range(1,end+2):
        rank = max(rank,local.get(h,0))
        prior = old[h] if h<len(old) else bisect_right(threshold,h)
        d = max(0,rank-prior) if h<=end else 0
        if d!=prev:
            if prev:
                units += 5*10**18*prev*(h-a)//(76*a*h)
            a,prev = h,d
        if h>end:
            break
        base.append(prior+d)
        if h<=len(koch) and koch[h-1]>base[-1]:
            anchors.append(f'{h} {koch[h-1]}')
    assert units==26187716648192
    assert all(x<=y for x,y in zip([0]+base,base))
    assert base[-1]==bisect_right(threshold,end)
    births = [h for h,r in enumerate(base,1) for _ in range(r-base[h-2] if h>1 else r)]
    births += threshold[bisect_right(threshold,end):]
    payload = (exact.rstrip()+b'\n0 0\n'+('\n'.join(map(str,births))+'\n0\n'+
               '\n'.join(anchors)+'\n0 0\n').encode())
    lines = subprocess.check_output([binary,str(H),'1'],input=payload).splitlines()
    rows = [tuple(map(int,line.split())) for line in lines]
    assert rows[-1]==(H+1,0)
    rho = Q(1)
    for p in primes(5003):
        rho *= Q(p-1,p)
    gain = [0,0]
    for (a,d),(b,_) in zip(rows,rows[1:]):
        assert 1<=a<b and d>=0
        for i,(l,r) in enumerate([(a,min(b,end+1)),(max(a,end+1),b)]):
            if l<r:
                gain[i] += 10**24*d*(r-l)//(l*r)
    # Multiply the v0.4 booked increment by the density ratio only on its own cells.
    correction = Q(units,10**18)*(rho*76/5-1)
    credit = [correction]+[rho*g/10**24 for g in gain]
    bound = Q('0.827558217636098')-sum(credit)
    assert bound <= Q('0.827549195312679')
    assert [int(x*10**15) for x in credit] == [5210871,6863429484,2153683063]
    assert Q('0.827498141106223')-credit[2] <= Q('0.827495987423160')
    print('Koch anchors, changes',len(anchors),len(rows)-1)
    print('gains floored in 1e-15',*[int(x*10**15) for x in credit])
    print('upper ceiling in 1e-15',-((-bound*10**15)//1))
    return births,rows


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    run(*sys.argv[1:])
