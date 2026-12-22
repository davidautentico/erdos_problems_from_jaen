"""Upper certificate on the rank mass attainable with stages below 727 fixed."""
from array import array
from fractions import Fraction as Q
from pathlib import Path
import sys
import joint_test
import joint_prices as jp

P = 727
X = 63000000
G = 10**24
TABLE = Path(__file__).with_suffix('.tsv')
PS = joint_test.PS


def compute(samples,anchors):
    grid = list(joint_test.grid())
    n = len(grid)
    lower = [0]*n
    upper = [0]*n
    middle = [0]*n
    projection = [0]*n
    index = joint_test.grid()
    with open(anchors) as rows:
        for line in rows:
            p,h,r,_ = map(int,line.split())
            if p == P:
                projection[index[h]] = r
    mid = [(l+r)//2 for l,r in zip(grid,grid[1:]+[X+1])]
    with open(samples,'rb') as f:
        for j in range(len(PS)-1,PS.index(P)-1,-1):
            p = PS[j]
            f.seek(4*j*n)
            v = array('i')
            assert v.itemsize == 4
            v.fromfile(f,n)
            if p == 5003:
                z = list(v)
            if p == P:
                break
            pos = middle_pos = 0
            limit = min(p//2,1781)
            for i,l in enumerate(grid):
                h = l//p
                if not h:
                    continue
                while grid[pos+1] <= h:
                    pos += 1
                m = mid[i]//p
                while grid[middle_pos+1] <= m:
                    middle_pos += 1
                middle[i] += (min(v[middle_pos+1], v[middle_pos]+m-grid[middle_pos])
                              - v[min(limit,m)-1])
                fixed = v[min(limit,h)-1]
                z[i] -= fixed
                lower[i] += v[pos] - fixed
                upper[i] += min(v[pos+1], v[pos] + h-grid[pos]) - fixed
    return list(zip(grid, z, lower, upper, v, middle, projection))


def report(rows,profiles):
    assert [r[0] for r in rows] == list(joint_test.grid())
    assert all(all(x<=y for x,y in zip(a[:6],b[:6])) for a,b in zip(rows,rows[1:]))
    top = peak = drift = repeat = 0
    anchor = overlap = 0
    for i,(l,z,c,d,v,mid,proj) in enumerate(rows):
        if i+1 < len(rows):
            r,u,_,a,y,_,_ = rows[i+1]
        else:
            r = X+1
            u,a,y = z+r-l,d+r-l,v+r-l
        assert 0 <= c <= d and 0 <= v <= z-c and 0 <= u-z <= r-l
        split = (l+r)//2
        anchor = max(anchor,proj)
        overlap += max(0,anchor-y)*G*(r-l)//(l*r)
        assert d <= mid <= a
        error = a + max(top-z,-c)
        assert error >= 0
        drift += -(-(error*G*(r-l))//(l*r))
        drift -= (a-mid)*G*(split-l)//(l*split)
        top = max(top, min(u,z+r-l-1)-c)
        assert anchor <= top
        if l*P <= X and top-v > peak:
            repeat += -(-(G*(top-v-peak))//(l*(P-1)))
            peak = top-v
    rho = Q(1)
    early = corrections = combined = 0
    baseline = jp.records(jp.sweep.TABLE)
    assert [r[0] for r in baseline] == PS
    assert len(profiles) == len(baseline)
    for (p,_,mass,*_),(q,base,_,paid) in zip(baseline,profiles):
        assert q == p and base == mass
        if p <= P:
            early += rho*(mass+X)/G
            combined += rho*(paid+X)/G
        else:
            corrections += Q(mass+X,G)
        rho *= Q(p-1,p)
        if p == P:
            scale = rho
    cap = early + scale*Q(P,P-1)*(corrections+Q(drift+repeat,G))
    final = 1-cap-jp.EXTERIOR
    print('drift, repeat (units 1e-24)',drift,repeat)
    print('internal cap / 1e15',-((-cap*10**15)//1))
    print('ceiling lower endpoint / 1e15',int(final*10**15))
    assert final > Q('0.827495987423160')
    stronger = combined + scale*Q(P,P-1)*(corrections+Q(drift+repeat-overlap,G))
    endpoint = 1-stronger-jp.EXTERIOR
    print('overlap',overlap,'cap',-((-stronger*10**15)//1),'endpoint',int(endpoint*10**15))
    assert endpoint > Q('0.827495987423160')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    rows = jp.records(TABLE)
    if sys.argv[1:] != ['--table']:
        assert rows == compute(*sys.argv[1:])
    report(rows,jp.records(TABLE.with_name("rotation.tsv")))
