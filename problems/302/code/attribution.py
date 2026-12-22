"""Isolate the contribution of the old-edge matching discounts."""
from fractions import Fraction as Q
from pathlib import Path
import sys
import joint_prices as jp


TABLE = Path(__file__).with_suffix('.tsv')
COMBINED = TABLE.with_name('rotation.tsv')


def differences(without):
    enabled = jp.records(COMBINED)
    assert len(enabled) == len(without) == len(jp.rebuild.PS)
    result = []
    for (p,u,s,a),(q,v,t,b) in zip(enabled,without):
        assert (p,u,s) == (q,v,t)
        if a != b:
            result.append((p,a-b))
    return result


def report(rows):
    by_prime = dict(rows)
    rho = Q(1)
    delta = error = Q(0)
    for p in jp.rebuild.PS:
        delta += rho*by_prime.get(p,0)/jp.G
        # The error of a difference of two downwards roundings
        # has magnitude bounded by the larger rounding allowance.
        error += rho*63000000/jp.G
        rho *= Q(p-1,p)
    assert rows == [(p,by_prime[p]) for p in jp.rebuild.PS if by_prime.get(p)]
    print('changed correction sums',len(rows))
    print('gain interval / 1e15', (delta-error)*10**15//1, -((-(delta+error)*10**15)//1))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    rows = jp.records(TABLE)
    if sys.argv[1:] != ['--table']:
        assert rows == differences(jp.records(sys.argv[1]))
    report(rows)
