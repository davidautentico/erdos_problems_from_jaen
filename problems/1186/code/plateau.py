"""Upper witnesses from 182 through 185. Explore single flips at 182."""
from collections import deque

from rare import check, hits

WORD = (
    "1000110010000111010001011011110111100010111000010000100001110"
    "1000111101111011010001011101001000010000111010001011011110110"
    "100010111010010000100101110100011110111101101000101110000100"
)


WORD184 = (
    "00100001110100011110111101101000101110100100001001011101000111"
    "10111101101000101110100100001001011101000101101111011010001011"
    "100001000010000111010001111011110110100010111000010011000100"
)


def component():
    # Keep only steps up to 44. No five-term AP is counted twice.
    n = len(WORD)
    by_point = [[] for _ in WORD]
    for d in range(1, 45):
        for i in range(n-4*d):
            points = list(range(i, i+5*d, d))
            mask = sum(1 << j for j in points)
            for j in points:
                by_point[j].append(mask)
    start = int(WORD[::-1], 2)
    queue = deque([start])
    seen = {start}
    while queue:
        x = queue.popleft()
        for side in (0, 1):
            forbidden = set()
            for d in range(1, 45):
                colors = {(x >> (j*d-1 if side else n-j*d)) & 1 for j in range(1, 5)}
                if len(colors) == 1:
                    forbidden.update(colors)
                if len(forbidden) == 2:
                    break
            check(len(forbidden) == 2)
        for j, masks in enumerate(by_point):
            y = x ^ (1 << j)
            if y in seen:
                continue
            # A flip destroys hits through j and creates new ones only there.
            delta = 0
            for mask in masks:
                delta += ((y & mask) in (0, mask)) - ((x & mask) in (0, mask))
            if delta == 0:
                seen.add(y)
                queue.append(y)
    return len(seen)


if __name__ == "__main__":
    check(len(WORD) == 182)
    first = [(6, 9), (5, 27), (2, 44), (3, 44)]
    check(hits(WORD) == first)
    check(hits(WORD+"0") == first+[(7, 44)])
    print("Verified 4 hits at 182 and 5 at 183 including step 45")
    check(len(WORD184) == 184)
    second = [(141, 9), (70, 27), (4, 44), (5, 44), (7, 44)]
    check(hits(WORD184) == second)
    check(hits("1"+WORD184) == [(1, 9)]+[(i+1, d) for i, d in second])
    print("Verified 5 hits at 184 and 6 at 185 with unrestricted steps")
    size = component()
    check(size == 969)
    print(size, "four-hit words in the single-flip component, no free extension")
