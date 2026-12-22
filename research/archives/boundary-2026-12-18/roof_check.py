"""Discrete drift estimate, two-ray intersection and second derivative signs."""
from math import sin,cos,pi
from random import Random
rng=Random(42)
blocks=meetings=0
for _ in range(140):
    # Period one, start at the upper quarter. Decreasing step lengths.
    x=.25
    v=1/rng.randrange(34,90)
    for j in range(14):
        lengths=[]
        for target in [-j-.25,-j-.75]:
            n=0
            while x>target+1e-14:
                v*=1-rng.random()*.00018
                if len(lengths)==1:
                    assert abs(x-round(x))>=.125
                x-=v
                n+=1
            lengths.append(n)
        assert lengths[1]*17>=lengths[0]*15
        blocks+=1
for j in range(120):
    u=j*pi/60
    for m in (1,2):
        for k in range(60):
            z=k*pi/30
            assert cos(z-u)**2+cos(z-u-m*pi/3)**2>=.5-1.e-12
            # Unit vector under varying angular speed. Second derivative
            # projected back onto itself has a negative sign.
            x,y=cos(u),sin(u)
            t,r=cos(z),sin(z)
            v=(-y*t,x*t)
            acc=(-x*t*t-y*r,-y*t*t+x*r)
            assert abs(x*acc[0]+y*acc[1]+sum(d*d for d in v))<1.e-12
            meetings+=1
print(blocks,"period comparisons,",meetings,"angle and second variation tests")
