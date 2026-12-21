"""Compare the depth-two test with exact elimination at both first cutoffs."""
from boundary import internal
from check import maximum, triples
from local import decide, key


def compare(limit=48):
    counts = {2: [0]*4, 3: [0]*4}
    for n in range(6, limit+1):
        vertices = set(range(1, n+1))
        old = []
        previous = 0
        for e in sorted(triples(n, 3), key=key):
            kind = key(e)[0]
            answer = decide(old, e, 2)
            old.append(e)
            cost = internal(vertices, old)
            loss = cost - previous
            assert cost == n-maximum(vertices, old)
            assert loss in (0, 1)
            assert answer is None or answer == bool(loss)
            previous = cost
            row = counts[kind]
            row[0] += 1
            row[1] += loss
            if answer is None:
                row[2] += 1
                row[3] += loss
    return counts


if __name__ == '__main__':
    print("v insertions losses undecided_at_depth_two losses_among_undecided")
    for v, row in compare().items():
        print(v, *row)
