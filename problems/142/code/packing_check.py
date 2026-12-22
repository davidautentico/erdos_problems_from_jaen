"""Check both doubling packings by enumerating triples. Python 3.9+."""


def test_packing(blocks):
    owner = {}
    for index, (first, last) in enumerate(blocks):
        for x in range(first, last+1):
            assert x not in owner
            owner[x] = index
    for x in owner:
        for y in owner:
            if x < y and 2*y-x in owner:
                assert owner[x] == owner[y] == owner[2*y-x]


if __name__ == '__main__':
    for l in range(1, 101):
        test_packing([(1, 2*l), (4*l+1, 6*l)])
        test_packing([(1, l), (2*l+1, 2*l+l//2), (5*l+1, 6*l)])
    print('Checked 200 packings')
