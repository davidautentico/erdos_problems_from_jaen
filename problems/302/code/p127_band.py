"""Uniform finite bounds using only the explicitly supplied integer witnesses."""
from tempfile import TemporaryDirectory
from pathlib import Path
from p127 import HEIGHTS,primes,transport,read,HERE
from p127_upper import envelope
from joint_test import layers
from removal_small import minimum


def finite(upper,output):
    jumps={h:v for p,h,v,_ in read(upper) if p==5003}
    L=transport(True)
    E=layers(90)
    t=[minimum(tuple(e for group in E.values() for e in group if e[2]<=m))
       for m in range(91)]
    for i,p in enumerate(primes):
        if not i:continue
        for h in HEIGHTS:
            scaled=t[h//p] if h<p*p else 0
            L[p][h]=max(L[p][h],L[p][h-1],L[primes[i-1]][h]+scaled)
    from joint_test import PS
    widths=[]
    with Path(output).open('w') as f:
        for h in HEIGHTS:
            if h in jumps:cap=jumps[h]
            low=L[127][h]+sum(t[h//p] for p in PS if p>127)
            assert cap>=low
            widths.append((cap-low,h))
            print(h,h-cap,h-low,file=f)
    print('maximum and minimum widths with last attaining height',max(widths),min(widths,key=lambda x:(x[0],-x[1])))


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    with TemporaryDirectory() as tmp:
        path=Path(tmp)/'stages'
        envelope(path)
        out=Path(tmp)/'bounds'
        finite(path,out)
        assert out.read_bytes()==(HERE/'p127_finite.tsv').read_bytes()
