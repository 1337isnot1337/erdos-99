"""Exact signed closed polygons in cyclic unit directions."""
from fractions import Fraction as F
from itertools import product, combinations

def tangent(t):
    return ((1-t*t)/(1+t*t), 2*t/(1+t*t))
dirs=[tangent(F(i,3)) for i in range(-3,4)]+[(-1,0)]
dirs += [(-x,-y) for x,y in dirs[1:6]]
dirs=dirs[7:8]+dirs[11:13]+dirs[:7]+dirs[8:10]
assert len(set(dirs))==len(dirs)==12

# Use a common integer scale, so an integer factor measures the same
# length at every direction.
from math import lcm
scale=lcm(*(v.denominator for d in dirs for v in d))
dirs=[tuple(int(scale*v) for v in d) for d in dirs]
def det(u,v):
    return u[0]*v[1]-u[1]*v[0]
assert all(det(dirs[j-1],dirs[j])>0 for j in range(len(dirs)))

def area2(steps):
    x=y=s=0
    for u,v in steps:
        s+=x*v-y*u
        x+=u
        y+=v
    assert x==y==0
    return s

counts=[0,0,0]
for ids in combinations(range(12),6):
    vs=[dirs[i] for i in ids]
    a,b=vs[-2:]
    delta=det(a,b)
    if not delta:
        continue
    for prefix in product((-1,0,1),repeat=4):
        start=[(t*x,t*y) for t,(x,y) in zip(prefix,vs)]
        w=[-sum(row) for row in zip(*start)]
        c=[delta*t for t in prefix]+[det(w,b),det(a,w)]
        if not any(c):
            continue
        steps=[(x*t,y*t) for t,(x,y) in zip(c,vs)]
        value=area2(steps)
        counts[(value>0)-(value<0)+1]+=1
        if sum(c)==0:
            assert value<0
        # For a nonzero area the original active directions can have
        # a gap of pi or more only when that area is negative.
        active=[d for d,t in zip(vs,c) if t]
        if any(det(active[i-1],d)<=0 for i,d in enumerate(active)):
            assert value<=0
            assert (value==0)==(len(active)==2)
        if all(t>=0 for t in c) or all(t<=0 for t in c):
            assert value>=0
assert all(counts)
print("negative / zero / positive signed areas",counts)
