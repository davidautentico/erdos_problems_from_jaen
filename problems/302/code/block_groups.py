"""Combine certified anchors with selected comparison inputs."""
from p127 import read


def build(base,optimistic,out,omit):
    fixed={(p,h):r for p,h,r,_ in read(base)}
    for p,h,r,_ in read(optimistic):
        if h//256%4!=omit:
            fixed[p,h]=max(fixed.get((p,h),0),r)
    with open(out,'w') as f:
        for p,h in sorted(fixed):
            print(p,h,fixed[p,h],0,file=f)
