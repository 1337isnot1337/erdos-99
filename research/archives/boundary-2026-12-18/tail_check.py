"""Finite checks for the phase sign, the integer shift and the divergence formula."""

from cmath import exp
from math import cos, pi, sin, sqrt
from random import Random


def dot(k,z):
    return (k.conjugate()*z).real


def char(k,z):
    return exp(2j*pi*dot(k,z))


def test():
    rng = Random(60099)
    a = sqrt(.75)
    e = .5+1j*a
    checks = 0
    for i in range(5000):
        angle = rng.random()*pi/3
        rot = complex(cos(angle),sin(angle))
        u = rng.random()+rng.random()*e
        z = (u+rng.randint(-30,30)+rng.randint(-30,30)*e)/rot
        k = rng.randint(-4,4)*(1-.5j/a)+rng.randint(-4,4)*1j/a
        v = k/rot
        j = rng.randint(-24,24)
        assert abs(char(k,rot*z)-char(k,u))<2e-12
        assert abs(char(k,rot*(z-j))*char(k,rot*j)-char(k,u))<3e-12
        assert abs(char(k,rot*j)-exp(2j*pi*j*v.real))<1e-12
        at_k = complex(rng.uniform(-3,3),rng.uniform(-3,3))
        assert abs(dot(v-at_k,v+at_k)-abs(k)**2+abs(at_k)**2)<1e-12
        q = k+1j/a
        assert abs(char(q,u)-char(k,u)*char(1j/a,u))<5e-14
        checks+=1
    return checks


if __name__=="__main__":
    print(test(),"lattice phase and field samples")
