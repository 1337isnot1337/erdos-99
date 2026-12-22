"""Check the linear interpolation, sign, trace comparison, and collar estimates."""
from math import sin, cos, sqrt, pi
from fractions import Fraction as F
from cmath import exp
from random import Random
from pathlib import Path
import re
src = Path(__file__).with_name('verify_bound.cpp').read_text()
coef = list(map(int, re.findall(r'\{(-?\d+),', src.split('constexpr Z coeff')[1].split('};')[0])))
assert coef == [0, 0, 6352914, 4235276, 0, 370689, 303291, 0, 599104, 524216]
assert [coef[i-1]+coef[i] for i in (3,6,9)] == [10588190, 673980, 1123320]
assert F(2*(10588190+1123320),101100000) > F(231,1000)
assert (4*F(184,1000)+1)**2 > 3
cf = [(2*i+1,c/1e8) for i,c in enumerate(coef) if c]
def edge(t):
    return sum(w*cos(m*t) for m,w in cf)

def f(z,b):
    return sum(w*(cos(m*z)-cos(m*z+6*round(m/6)*b)) for m,w in cf)

rng = Random(11899)
for i in range(10000):
    b = rng.uniform(-pi, pi)
    z = rng.uniform(-pi, pi)
    v, w = exp(1j*b), exp(1j*(b+pi/3))
    x = w.imag / (sqrt(3)/2)
    y = -v.imag / (sqrt(3)/2)
    assert abs(x*v+y*w-1)<2e-15
    assert abs(f(z,b)-(edge(z)-x*edge(z+b)-y*edge(z+b+pi/3)))<1e-14
    s = .0001/(1+i)
    assert .5-s/4 > 0 and (.5-s/4)**2+(2*s)**2 < (.5-s/5)**2
    assert .5-2*s > 0 and (2*s)**2+(2*s)**2 < (3*s)**2
assert f(.01,pi/12) > f(0,pi/12)
print("10000 trace comparisons and collar tests passed, vertical exclusion constants verified")
