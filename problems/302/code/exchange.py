"""Reproduce the two runs with redundant vertices removed."""
from array import array
from fractions import Fraction as Q
from pathlib import Path
import sys
import joint_test as jt
import joint_prices as jp


def validate(files, stats, anchors):
    primes = [p for p in jt.PS if 5 <= p < 773]
    assert [r[0] for r in stats] == primes
    assert (len(stats), sum(r[1] for r in stats), sum(r[2] for r in stats)) == (
        134, 118056697, 2526)
    edges = jt.layers(96)
    grid = jt.grid()
    for path in files:
        with open(path, 'rb') as f:
            old = tuple(edges[3])
            for p in primes:
                vals = array('i')
                vals.fromfile(f, len(grid))
                assert vals[0] >= 0 and all(x <= y for x,y in zip(vals, vals[1:]))
                full = old + tuple(edges[p])
                if full != old:
                    for h in range(1,97):
                        delta = (jt.rank(tuple(t for t in full if t[2] <= h))
                                 - jt.rank(tuple(t for t in old if t[2] <= h)))
                        assert delta <= vals[grid[h]]
                old = full
            assert not f.read(1)
    top = {}
    count = wins = total = 0
    with open(anchors) as f:
        for line in f:
            p,h,a,b = map(int,line.split())
            count += 1
            if a > b:
                assert p >= 43
                wins += 1
                total += a-b
                top[h] = max(top.get(h,0), a-b)
    rho = Q(1)
    for p in jt.PS:
        if p == 43:
            break
        rho *= Q(p-1,p)
    value = charge = 0
    for h,d in sorted(top.items()):
        if d > value:
            charge += rho*(d-value)/h
            value = d
    assert (count,wins,total,value) == (3483506,11475,55153,42)
    assert -((-charge*10**15)//1) == 144393745205
    print('exchange envelope / 1e15', -((-charge*10**15)//1))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    rows = jp.records(Path(__file__).with_suffix('.tsv'))
    if sys.argv[1:] != ['--table']:
        assert len(sys.argv) == 11
        assert rows == jp.replay(*sys.argv[1:])
    jp.integrate(rows, ('baseline','trim','exchange'))
