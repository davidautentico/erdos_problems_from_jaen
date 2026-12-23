"""Generate starting covers for searches on individual stages."""
from runs import read,HERE
import sys
p=int(sys.argv[1])
for h in range(1791,8192,32):
    m,name=(61,'backward') if h<2048 else (89,'p89') if h<4096 else (127,'p127')
    if p>m:continue
    S=next(row for end,n,*row in read(HERE/(name+'_covers.tsv')) if end>=h)
    S=[x for x in S if x<=h]
    print(h,len(S),*S)
