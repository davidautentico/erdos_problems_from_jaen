"""Optional search with SciPy HiGHS. Pass the binary removal profile."""
import sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from joint_test import grid,PS,layers


def matrix(sets,size):
    ii=[]
    jj=[]
    for i,e in enumerate(sets):
        ii.extend([i]*len(e))
        jj.extend(x-1 for x in e)
    return coo_matrix((np.full(len(ii),-1.),(ii,jj)),shape=(len(sets),size)).tocsr()


def certificate(i,j,h,U,g,E):
    A=sum([E[q] for q in PS[:i+1]],[])
    V=set().union(*A)
    B=sum([E[q] for q in PS[i+1:j+1]],[])
    old=U[i,g[h]]
    rhs=[1]*len(A)
    support=list(A)
    meta=[('t',*e) for e in A]
    def add(key,vertices,r):
        if r>0:
            meta.append(key)
            support.append(vertices)
            rhs.append(int(r))
    W=set()
    for k in range(i+1):
        W.update(set().union(*E[PS[k]]))
        if k>=1 and k<i:
            add(('p',PS[k]),W.copy(),U[k,g[h]])
    for p in PS[:i+1]:
        add(('d',p),{v for v in V if v%p==0},U[i,g[h//p]])
    for t in range(h//2,h,max(1,h//22)):
        add(('h',t),{v for v in V if v<=t},U[i,g[t]])
    for r in range(4):
        a=linprog(np.ones(h),matrix(support,h),-np.array(rhs))
        assert a.success
        if not r:base=a.fun
        if r==3 or not B:break
        D=sorted(set().union(*B))
        idx={v:k+1 for k,v in enumerate(D)}
        M=matrix([[idx[v] for v in e] for e in B],len(D))
        b=linprog([max(0,1-a.x[v-1]) for v in D],M,[-1]*len(B),integrality=1,
                  options={'time_limit':.25})
        if b.x is None:break
        S=tuple(v for v,y in zip(D,b.x) if y>.5)
        assert all(set(S).intersection(e) for e in B)
        if b.fun+a.fun>=U[j,g[h]]-1e-6:break
        add(('s',PS[j],*S),V.difference(S),U[j,g[h]]-len(S))
    scale=10**7
    dual=np.floor(-a.ineqlin.marginals*scale+1e-5).astype('int64')
    cap=int(max(-matrix(support,h).T@dual))
    value=(sum(int(x)*y for x,y in zip(dual,rhs))+cap-1)//cap
    if value>old:
        print(PS[i],h,value,old,round(base,3),flush=True,file=sys.stderr)
        entries=[(key,int(w)) for key,w in zip(meta,dual) if w]
        print(PS[i],h,value,len(entries),cap)
        for key,w in entries:
            print(w,*key)
        sys.stdout.flush()


if __name__=='__main__':
    g=grid()
    U=np.memmap(sys.argv[1],'i',mode='r').reshape(len(PS),len(g))
    for h in range(*map(int,sys.argv[2:])):
        E=layers(h)
        j=max(i for i,p in enumerate(PS) if p*(p+1)//2<=h)
        for i in range(j-4,j):
            certificate(i,j,h,U,g,E)
