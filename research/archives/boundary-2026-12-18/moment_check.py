"""Exact projected flux tests on finite single-slope force diagrams."""
from fractions import Fraction as F
from itertools import product

# Unit left and right arms from two wall points at 2u separation
# meet at height a. At the joint the vertical ray has weight 2a.
shapes=[]
for i in range(1,10):
    t=F(i,10)
    u=2*t/(1+t*t)
    a=(1-t*t)/(1+t*t)
    assert u*u+a*a==1
    for c in range(-2,3):
        shapes.append((F(c),u,a))

def check(c,u,a,b,y):
    def moment(h):
        z=min(h,a)
        return sum(a*max(0,c-b+sign*u*(1-z/a)) for sign in (-1,1))
    if abs(b-c)<u:
        height=a*(1-abs(b-c)/u)
        loss=u*min(y,height)
    else:
        loss=0
    assert moment(0)-moment(y)==loss
    assert 2*u*u*a==a*((c-u)**2+(c+u)**2)-2*a*c*c

n=0
for (c,u,a),i,j in product(shapes,range(-29,30), range(11)):
    b=F(i,8)
    if b in (c,c-u,c+u):
        continue
    check(c,u,a,b,F(j,9))
    n+=1
print("exact two-arm cut and second moment tests",n)

# Local inequality at a wall gap, including multiple intercepts
# with arbitrary nonnegative weights and barycentric wall masses.
n=0
for u,v,c in product(range(1,12),range(1,12),range(1,6)):
    m=[(F(u,12),c),(F(v,12),6-c)]
    for j in range(18):
        x=F(j,17)
        gap=sum(t*w for t,w in m)*(1-x)-sum(w*max(0,t-x) for t,w in m)
        assert gap==sum(w*(min(x,t)-x*t) for t,w in m)
        assert gap>=0
        n+=1
print("exact interpolation tests",n)
