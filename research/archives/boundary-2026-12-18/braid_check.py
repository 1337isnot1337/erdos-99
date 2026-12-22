"""Finite checks of the disk inequalities and directed-path formulae."""
from math import cos, sin, pi, sqrt
from cmath import rect

def check():
    angular = horizontal = crossing = drift = 0
    a = sqrt(3)/2
    v = complex(0.5, a)
    w = complex(-0.5, a)
    for i in range(1, 151):
        alpha = (1+i/151)*pi/3
        D = 2*cos(alpha-pi/3)
        for j in range(1, i+1):
            beta = (1+j/151)*pi/3
            B = 2*cos(2*pi/3-beta)
            for s in [0, 0.25, 0.6, 1]:
                for t in [0, 0.1, 0.9, 1]:
                    d = rect(1+s*(D-1),alpha)
                    b = rect(1+t*(B-1),beta)
                    assert abs(d-b) < 1
                    if s == t == 1:
                        assert abs(d-b-(1+2j*rect(sin(alpha-beta+pi/6),alpha+beta-pi/2))) < 4.e-15
                    angular += 1
    for i in range(1, 111):
        x = i/111 - 0.5
        for j in range(i, 111):
            y = j/111 - 0.5
            for s in (0.,0.3,0.8,0.99999):
                for t in (0.,0.1,0.7,0.99999):
                    d = complex(x,a+s*sqrt(1-(x-0.5)**2))
                    b = complex(y,a+t*sqrt(1-(y+0.5)**2))
                    assert abs(d-v)<1 and abs(b-w)<1 and abs(d-b)<1
                    horizontal += 1
    for i in range(60):
        d = v+rect(0.99,pi*i/30)
        if abs(d)<1: continue
        assert d.imag>0 and abs(d.real-1) <= 2*a*d.imag+1.e-14
        drift += 1
        for j in range(60):
            b = v+rect(0.89,pi*j/30)
            if abs(b)<1: continue
            for k in range(1,11):
                for l in range(1,k+1):
                    t, u = k/11, l/11
                    C = (1-t)*d + u*b
                    # p=0, q=d, r=td-ub, s=r+b
                    r = t*d-u*b
                    assert min(abs(d-r),abs(r),abs(d-r-b))<1
                    assert abs(C-(d-r)) < 2.e-15
                    crossing += 1
    print("OK", angular, "angular,", horizontal, "horizontal,", crossing, "crossing,", drift, "drift")

if __name__ == "__main__":
    check()
