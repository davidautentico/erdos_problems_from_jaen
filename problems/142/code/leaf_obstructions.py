"""Measure the weight of independent choices in residual AP constraints.

Run from the code directory. The isolated edges are the nontrivial components
that consist of exactly one inclusion-minimal edge after removing duplicates.
"""
from argparse import ArgumentParser
from collections import Counter
from math import log2
from pathlib import Path
from leaf_pairs import compatible_counts, size
from tree import bits, edges, leaves


def isolate(free, residual):
    # For triples the only strict containments are a pair in a triple.
    unique = set(residual)
    minimal = [e for e in unique if not any((e^v) in unique for v in bits(e))]
    counts = Counter(v for e in minimal for v in bits(e))
    rest = []
    m2 = m3 = 0
    for e in minimal:
        if all(counts[v]==1 for v in bits(e)):
            free ^= e
            if size(e)==2:
                m2 += 1
            else:
                assert size(e)==3
                m3 += 1
        else:
            rest.append(e)
    return free, set(rest), m2, m3


def analyze(n, limit, hist):
    f = z = same = same_free = relaxed = intensity = present = 0
    r = 0
    for pins,free,residual in leaves(n,3,limit,edges(n,3)):
        mask,rest,pairs,triples = isolate(free,residual)
        a,b,rank = compatible_counts(mask,rest)
        choices = 3**pairs * 7**triples
        compatible = 7**pairs * 37**triples
        if n<=16:
            assert (a*choices,b*compatible,rank+pairs+2*triples)==compatible_counts(free,set(residual))
        f += a*choices
        z += 3**size(pins)*b*compatible
        same += (a*choices)**2
        same_free += b*compatible
        relaxed += b*choices**2
        intensity += (a*choices)**2 * (pairs+triples)
        if pairs+triples:
            present += (a*choices)**2
        r = max(r,rank+pairs+2*triples+size(pins))
    assert f==sum(hist) and r==len(hist)-1
    assert z==sum(c*3**i for i,c in enumerate(hist))
    assert same_free<=relaxed<=same
    return (present/same, intensity/same, log2(same/same_free),
            log2(same/relaxed), log2(relaxed/same_free))


if __name__=='__main__':
    arg=ArgumentParser(description=__doc__)
    arg.add_argument('sizes',type=int,nargs='+')
    args=arg.parse_args()
    lines=Path(__file__).with_name('counts3.txt').read_text().splitlines()
    print('n L prob_any mean_count within_loss nonisolated_loss difference')
    for n in args.sizes:
        k,m,*hist=map(int,lines[n-1].split())
        assert k==3 and n==m
        for limit in (2,3,4):
            print(n,limit,*(round(x,7) for x in analyze(n,limit,hist)),flush=True)
