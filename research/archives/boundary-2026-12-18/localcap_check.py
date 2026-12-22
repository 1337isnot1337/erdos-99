"""Numerical tests of the reciprocal ramps and exact squared-distance checks."""

from fractions import Fraction as F
from random import Random
from math import sqrt, sin, cos, hypot


def test():
    rng=Random(99)
    a=sqrt(.75)
    rate=1e-9
    n=0
    for _ in range(100):
        r=10**rng.uniform(-5,-2)
        L=int(40/(r*rate))
        inds=[0,L]+[rng.randrange(L) for i in range(30)]
        B={i:max(r/8,rng.uniform(-.01,.01)) for i in inds}
        s=max(inds,key=lambda i:1/(r+B[i])-rate*i/2)
        assert s<=2/(r*rate)

        def amp(i):
            return 1.02*max(1/(1/(r+B[s])+rate*(i-s-1))-r,0)

        assert amp(s+1)>B[s]
        for i in inds:
            if i>s:
                assert amp(i)<=1.1*B[i]
        # Include interior, start and clipping, even on very long ramps.
        end=int((1/r-1/(r+B[s]))/rate)+s+1
        for i in [s+1,end-1,end,end+1]+[rng.randrange(s+1,end) for _ in range(100)]:
            x,y=amp(i),amp(i+1)
            assert 0<=x-y<=2*rate*(r+y)**2+1e-16
            h0=(1+(i%2))*.001*(r+x)
            h1=(1+((i+1)%2))*.001*(r+y)
            assert 4*a*(y-x)+(h1-h0)**2>0
            n+=1
    for j in range(1,1501):
        s,c=sin(j/100000),cos(j/100000)
        delta=1-c+sqrt(3)*s
        assert abs(hypot(.5*c-a*s,a*c-1.5*s)-(1-delta))<1e-14
        assert abs((c-.5)**2+(s+a)**2-(2-c+2*a*s))<1e-14
        # Squared distance to the reflected vertex after perpendicular motion
        # with displacement (sqrt(3)/2,-1/2)*t, and to the only equality.
        t=F(j,100000)
        for d in (1,-1):
            # The two cross terms d*a*t and -d*a*t cancel.
            assert F(d*d,4)+F(3*d*d,4)+F(3,4)*t*t+t*t/4==1+t*t
    return n


if __name__=="__main__":
    print(test(),"ramp tests and 1500 reflected geometries")
