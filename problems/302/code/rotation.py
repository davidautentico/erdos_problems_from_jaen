"""Reproduce the full exchange calculation or just integrate its table."""
from array import array
from fractions import Fraction as Q
from pathlib import Path
import filecmp
import struct
import sys
import joint_test as jt
import joint_prices as jp


def direct():
    edges = jt.layers(540)
    s = {60,120,30,90,180,40,240,100,360,20,150,45,80,6,108,144,162,192}
    old = set(edges[3])
    packing = [(81,108,324),(162,243,486)]
    removed = set().union(*packing)
    assert len(removed) == 6 and old.issuperset(packing)
    assert len(s) == 18 and all(s.intersection(t) for t in edges[5])
    assert all(s.intersection(t) for t in old if removed.intersection(t))
    assert sum(108 in t for t in edges[5]) == 4


def check_streams(files, logs, local):
    stats = jp.records(logs[0])
    rotations = jp.records(logs[1])
    assert [r[0] for r in stats] == jt.PS[2:]
    assert stats == [row[2:] for row in rotations]
    assert [sum(col) for col in list(zip(*rotations))[:2]] == [6241503,156045]
    assert sum(r[1] for r in stats) == 174752680
    assert sum(r[2] for r in stats) == 16041
    n = len(jt.grid())
    edges = jt.layers(96)
    old = tuple(edges[3])
    deltas = {}
    for p in jt.PS[2:]:
        new = old + tuple(edges[p])
        if new != old:
            deltas[p] = [jt.rank(tuple(t for t in new if t[2] <= h)) -
                         jt.rank(tuple(t for t in old if t[2] <= h))
                         for h in range(1,97)]
        old = new
    for path in files:
        with open(path,'rb') as f:
            for p in jt.PS[2:]:
                v = array('i')
                v.fromfile(f,n)
                assert v[0] >= 0 and all(x <= y for x,y in zip(v,v[1:]))
                assert all(x <= y for x,y in zip(deltas.get(p,()),v))
            assert not f.read(1)
    rows = jp.records(local)
    assert (len(rows),sum(d>0 for p,h,c,d,m in rows),sum(r[3] for r in rows),
            sum(r[4] for r in rows),max(r[3] for r in rows)) == (141269,21479,25222,3182,3)
    for p,h,c,d,m in rows:
        if h <= 96 and p in deltas:
            assert c-d >= deltas[p][h-1]


def check_anchors(samples, enabled, neutral):
    # The streams contain only strict improvements over the two-sweep samples.
    grid = jt.grid()
    stages = {p:i for i,p in enumerate(jt.PS)}
    def key(row):
        return (-stages[row[0]],row[1])
    def lines(f):
        for line in f:
            yield tuple(map(int,line.split()))
    changes = []
    count = wins = gain = 0
    with open(samples,'rb') as base, open(enabled) as left, open(neutral) as right:
        other = lines(right)
        b = next(other,None)
        for a in lines(left):
            p,h,v,s = a
            count += 1
            wins += v > s
            gain += v-s
            if b is not None and key(a) == key(b):
                assert s == b[3]
                prev = b[2]
                b = next(other,None)
            else:
                assert b is None or key(a) < key(b)
                base.seek(4*(stages[p]*len(grid)+grid[h]))
                prev, = struct.unpack('=i',base.read(4))
                assert s == prev
            if v != prev:
                assert v == prev + 1
                changes.append((p,h))
        assert b is None
    assert (count,wins,gain) == (3960383,3892528,2781096146)
    assert len(changes) == 195
    assert min(p for p,h in changes) == 241
    assert min(h for p,h in changes) == 44603
    assert max(h for p,h in changes) == 45824
    assert max(p for p,h in changes) == 281
    assert len(set(p for p,h in changes)) == 8
    rho = Q(1)
    for p in jt.PS[:stages[241]]:
        rho *= Q(p-1,p)
    assert -((-rho*10**15/44603)//1) == 2268334434
    print('projected samples, strict wins, summed differences', count,wins,gain)


def project_and_check(run,w,command,exchange,release,verifier):
    import drawdown
    ctrl = [w/'delay',w/'trim',w/'plain']
    rot = [w/'again',w/'rotated',w/'immediate']
    run('stats',[exchange,*ctrl,'full'])
    run('changed',[exchange,*rot,'rotate'])
    assert filecmp.cmp(ctrl[0],rot[0],shallow=False)
    run('local',[release,w/'witness'])
    run('verified',[verifier,w/'local',w/'witness'])
    check_streams(ctrl+rot[1:],[w/'stats',w/'changed'],w/'local')
    with (w/'neutral').open('w') as f:
        for p,h,c,d,m in jp.records(w/'local'):
            print(p,h,c,0,0,file=f)
    run('extended',command+ctrl+rot[1:]+[w/'local'])
    run('no_credit',command+ctrl+rot[1:]+[w/'neutral'])
    check_anchors(w/'b',w/'extended',w/'no_credit')
    assert drawdown.compute(w/'b',w/'extended') == jp.records(drawdown.TABLE)
    drawdown.report(jp.records(drawdown.TABLE),jp.records(Path(__file__).with_suffix('.tsv')))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    direct()
    rows = jp.records(Path(__file__).with_suffix('.tsv'))
    if sys.argv[1:] != ['--table']:
        attribute = sys.argv[1:2] == ['--attribute']
        args = sys.argv[2:] if attribute else sys.argv[1:]
        assert len(args) == 12
        assert rows == jp.replay(*args,attribute=attribute)
    jp.integrate(rows, ('baseline','control','combined'))
