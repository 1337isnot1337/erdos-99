"""Finite perturbation tests of the geometry of long columns and their right cuts."""
from math import cos,sin,pi,sqrt
from random import Random

rng=Random(797)
checks=0
for _ in range(200):
    t=rng.uniform(.18,pi/3-.18)
    angles=[t+j*pi/3 for j in range(3)]
    for a in angles:
        m=cos(a)/sin(a)
        for k in range(14):
            e=a+rng.uniform(-.003,.003)
            x,y=cos(e),sin(e)
            length=1+rng.random()*.003
            assert abs(length*(x*cos(a)+y*sin(a))-1)<=(length-1)+(a-e)**2+1e-13
            v=length*x/y/length
            for b in angles:
                if b==a: continue
                d=b+rng.uniform(-.003,.003)
                p=cos(d)/sin(d)
                assert (p-v)*(p-m)>0 and abs(p-v)>.6
                # Move cut .01 horizontally right of an axial vertex.
                # A diagonal to the right crosses on its first segment.
                h=.01/(p-v)
                assert abs(h)<min(y,sin(d))
                assert abs(h*p-(v*h+.01))<1e-12
                checks+=1
# The transport count on a periodic section with many sloping paths.
for k in range(16,80):
    a=[[] for j in range(k)]
    total=0
    for y in range(200):
        for i in range(k):
            n=rng.randrange(100)
            total+=n
            a[(i-2*y)%k].append(n)
    assert sum(map(sum,a))==total
print(checks,"separating slope checks and 64 periodic transports")
