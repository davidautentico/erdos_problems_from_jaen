"""Optional generation of two-hit certificates at the ends of height blocks."""
from p127_search import layers, solve
import sys

E=layers(8191)
for j in range(7,32):
    p=([37,53,71] if j<16 else [53,71,89])[int(sys.argv[1])]
    h=256*j+255
    v,rows=solve(E,p,h)
    print(p,h,v,len(rows))
    for row in rows:print(*row)
    sys.stdout.flush()
