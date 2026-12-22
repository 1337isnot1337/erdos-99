"""Finite checks of the projection and band estimates in RAYS.md."""
from math import pi,cos,sin,log2
from random import Random
from itertools import product
from cmath import exp

def projection():
    rng = Random(12612)
    for i in range(15000):
        k = complex(rng.uniform(-3,3),rng.uniform(-3,3))
        B = exp(1j*rng.uniform(-pi,pi))
        theta = rng.uniform(-pi/18,pi/18)
        Q = B*exp(1j*theta)
        v = B.conjugate()*k
        w = 1j*v/abs(v)
        j = (k.conjugate()*(B-Q)*w).real
        d = (k.conjugate()*(B-Q)*v/abs(v)).real
        assert abs(j-abs(k)*sin(theta)) < 2.e-14
        assert abs(d-abs(k)*(1-cos(theta))) < 2.e-14
        assert abs(d) <= abs(k)*theta*theta/2+1.e-14
    return i+1

def psi(a,t):
    return max(0,min(1,4*(a/t-0.5),(4-a/t)/1.5))
def f(a,t):
    return max(0,min(1,4*(a/t-0.75),(2.5-a/t)/0.5))
def bands():
    ts = [2**(-i) for i in range(5,32)]
    values = [q*t for t in ts for q in (-3,-1,0,.5,.75,1,1.6,2,2.5,3,4)]
    vals = {a:[(f(a,t),psi(a,t)) for t in ts] for a in values}
    count = 0
    for a,b in product(vals,repeat=2):
        diff = 0
        overlap = 0
        for (x,y),(v,w),t in zip(vals[a],vals[b],ts):
            assert x==0 or y==1
            assert v==0 or w==1
            if y+w>0:
                overlap += 1
            diff += t*(abs(x-v)+abs(y-w))
        assert overlap <= 6
        assert diff <= 48*abs(a-b)+1.e-14
        count += 1
    return count

def selectors():
    n=0
    for i in range(90):
        for l in range(90):
            y = exp(1j*pi*i/90)
            x = exp(1j*pi*l/90)
            b = [y*exp(1j*pi*j/3) for j in range(3)]
            candidates = b+[b[0]+b[1],b[1]+b[2],b[2]-b[0]]
            def good(z):
                return min(abs(z.imag),abs((z*x.conjugate()).imag)) > .15*abs(z)
            assert any(good(z) and good(w) and abs(abs((z*w.conjugate()).imag)-sin(pi/3)) < 1.e-12
                       for z,w in product(candidates,repeat=2))
            n+=1
    return n

if __name__ == '__main__':
    print('projection identities', projection(), 'band changes', bands(), 'basis tests', selectors())
