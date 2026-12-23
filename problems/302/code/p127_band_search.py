"""Optional additional dual witnesses for the uniform finite estimate."""
from p127_search import layers,solve,sys

E=layers(8191)
for h in list(range(4096,8192,256))[int(sys.argv[1])::4]:
    value,rows=solve(E,127,h)
    print(127,h,value,len(rows))
    for row in rows:print(*row)
    sys.stdout.flush()
