"""Test the last-coordinate replacement in Section 5 of step-obstruction.md."""
from math import gcd, lcm

from step_obstruction import cycle, widths, triples


def check(dimension, s, step, prime):
    assert prime > 8 and gcd(step, prime) == 1
    vs = cycle(dimension)
    widths_u = widths(dimension, s)
    length = (4*s-1).bit_length()
    base = 16*dimension
    encoded = {}
    intended = set()

    def add(key, vec):
        code = 0
        for v in vec[:-1]:
            code = base*code + v+3*dimension
        encoded[key] = (vec, 1+prime*code+step*(vec[-1]+2))

    blank = (0,)*length

    def label(j):
        return tuple(j >> i & 1 for i in range(length))

    for i, v in enumerate(vs):
        for j in range(s):
            block = []
            for h in range(3):
                key = ('T', i, j, h)
                add(key, (-1,)+tuple(-x for x in v)+label(j)+blank+(h,))
                block.append(encoded[key][1])
            assert block[1]-block[0] == block[2]-block[1] == step
            intended.add(tuple(block))
        for l in range(widths_u[i]):
            add(('U', i, l), (0,)+v+blank+label(l)+(0,))

    for i, p in enumerate(widths_u):
        for l in range(p):
            u, zu = encoded['U', i, l]
            for tindex in (i, (i+1) % len(vs)):
                for j in range(s):
                    for h in range(3):
                        if h != l % 3:
                            t, zt = encoded['T', tindex, j, h]
                            key = ('V', i, l, tindex, j, h)
                            add(key, tuple(2*x-y for x, y in zip(u, t)))
                            zv = encoded[key][1]
                            assert zt+zv == 2*zu
                            intended.add(tuple(sorted((zt, zu, zv))))
    values = {z for _, z in encoded.values()}
    assert len(values) == len(encoded)
    assert triples(values) == intended
    print('step', step, 'prime', prime, 'sites', len(values), 'triples', len(intended))


if __name__ == '__main__':
    check(3, 2, 1, 11)
    check(3, 2, 123, 13)
    check(3, 2, lcm(*range(1, 42)), 43)
    check(3, 2, 10**60, 11)
