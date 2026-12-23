"""Optional two-hit searches within long runs, sorted by available room."""
from runs import HERE,read,band
from p127_search import layers,solve,sys
C={(p,h):v for p,h,v in read(HERE/'runs_inputs.tsv')}
R=list(read(HERE/'runs.tsv'))
jobs=set()
for j in range(6,32):
    best=max((r for r in R if r[0]//256==j),key=lambda r:r[-1])
    h,a,b,n,d=best
    stages=[p for p in band if a<=p<=b]
    for p in stages[:3]+stages[3::4]+[b]:jobs.add((p,h))
    for p in (59,61,67,71,79,97):
        candidates=[(d,h) for h,a,b,n,d in R if h//256==j and a<=p<=b]
        if candidates:jobs.add((p,max(candidates)[1]))
E=layers(8191)
for p,h in sorted(jobs,key=lambda t:(-t[1],t[0]))[int(sys.argv[1])::4]:
    r,rows=solve(E,p,h)
    print(p,h,C[p,h],r,file=sys.stderr,flush=True)
    if r>C[p,h]:
        print(p,h,r,len(rows))
        for row in rows:print(*row)
        sys.stdout.flush()
