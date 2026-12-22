"""Reconstruct the full step counts for exactly one triple. Python 3.9+."""
from pathlib import Path
from check_one import verify
from tree import edges


def direct_steps(n):
    aps = [(e, (e.bit_length()-(e & -e).bit_length())//2) for e in edges(n, 3)]
    result = [0]*((n-1)//2)
    for mask in range(1 << n):
        steps = [d for e, d in aps if mask & e == e]
        if len(steps) == 1:
            result[steps[0]-1] += 1
    return result


if __name__ == '__main__':
    rows = [list(map(int, line.split())) for line in
            Path(__file__).with_name('triples.txt').read_text().splitlines()]
    verify(rows)
    print('n max_step_count maximizing_step max_count_over_F')
    for n, f, g, *_ in rows[2:]:
        counts = [0]*((n-1)//2)
        for width, _, _, *hist in rows[:n]:
            for j, value in enumerate(hist):
                counts[j] += (n+1-width)*value
        assert sum(counts) == g
        if n <= 16:
            assert counts == direct_steps(n)
        if n % 10 == 0 or n == len(rows):
            top = max(counts)
            print(n, top, counts.index(top)+1, round(top/f, 8))
