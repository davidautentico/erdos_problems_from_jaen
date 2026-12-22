"""Small independent checks using divisor pairs and exact minimum covers."""
from functools import lru_cache
import subprocess
import sys


def check(binary):
    edges = []
    for a in range(1,51):
        for d in range(1,a):
            if a*a%d==0 and a+a*a//d<=50:
                edges.append((a,a+d,a+a*a//d))

    @lru_cache(None)
    def cover(es):
        if not es:
            return 0
        return 1+min(cover(tuple(e for e in es if x not in e)) for x in es[0])

    opt = [cover(tuple(e for e in edges if e[2]<=h)) for h in range(51)]
    first = {x:min(e[2] for e in edges if x in e) for x in set().union(*edges)}
    for use_jumps in [False,True]:
        prefix = ''.join(f'{n} {n-opt[n]}\n' for n in range(1,51)) if use_jumps else ''
        for seeds in [[6],[6,12,24],[6,30,40]]:
            payload = prefix+'0 0\n'+'\n'.join(map(str,seeds))+'\n0\n24 3\n0 0\n'
            rows = subprocess.check_output([binary,'50','1'], input=payload,text=True)
            changes = dict(tuple(map(int,line.split())) for line in rows.splitlines())
            z = [0]
            delta = 0
            for h in range(1,51):
                base = sum(s<=h for s in seeds)
                jump = use_jumps and any(h%q==0 and 2*h<q*(q+1) and
                    opt[h//q]>opt[h//q-1] for q in (3,5,7,11,13,17,19,23,29,31,37,41,43,47))
                z.append(max([base,z[-1]+jump,3 if h==24 else 0]+[
                    1+z[min(first[x] for x in e)-1] for e in edges if e[2]==h]))
                delta = changes.get(h,delta)
                assert base+delta==z[h]<=opt[h]
    print('Six profiles through height 50 agree and satisfy the exact cover bounds.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    check(sys.argv[1])
