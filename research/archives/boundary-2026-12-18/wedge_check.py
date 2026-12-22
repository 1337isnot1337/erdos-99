"""Rational unit circle tests for the wedge cut between two tangents."""

from fractions import Fraction as F
from math import sqrt
from random import Random


def circle(t):
    return 2*t/(1+t*t), (1-t*t)/(1+t*t)


def test():
    # For v > q-1/2 the strict failure of separation reduces to comparing
    # a=sqrt(3)/2 with a rational after squaring the distance.
    n = 0
    for i in range(-26,27):
        u,g = circle(F(i,100))
        q=u+F(1,2)
        for j in range(i,101):
            v,h=circle(F(j,100))
            x=(q-v)**2+(g-h)**2-F(1,4)
            y=g-h
            # |(v,h)-(q,g-a)|^2-1 = x - sqrt(3)*y
            if i==j:
                assert x==0 and y==0
            elif y<0:
                assert x<0 and x*x>3*y*y
            else:
                assert x<0 or x*x<3*y*y
            n+=1
    rng=Random(99)
    good=0
    a=sqrt(.75)
    for i in range(120000):
        l,r=sorted((rng.uniform(-.5,.5),rng.uniform(-.5,.5)))
        v=rng.uniform(-1,1)
        rho=rng.random()
        x,y=rho*v,rho*sqrt(1-v*v)
        h1,h2=sqrt(1-l*l)-a,sqrt(1-r*r)-a
        if min((x+.5-l)**2+(y-h1)**2,(x-.5-r)**2+(y-h2)**2)<1:
            continue
        assert l<v<r
        assert y>=sqrt(1-((1+r-l)/2)**2)+min(h1,h2)-1e-14
        assert a-y<=a*(r-l)+1e-14
        good+=1
    return n,good


if __name__=="__main__":
    print(test(),"rational angular and sampled admissible wedge cases")
