"""Exact arithmetic diagnostics for the circular arc argument."""
from fractions import Fraction as Q
from itertools import combinations, product

# A point is (physical horizontal, physical vertical divided by sqrt(3)).
def add(p, q):
    return p[0] + q[0], p[1] + q[1]


def sub(p, q):
    return p[0] - q[0], p[1] - q[1]


def d2(p, q):
    x, y = sub(p, q)
    return x*x + 3*y*y


def arc(t, start):
    # t = tan(angle / 2) / sqrt(3), turn clockwise by angle
    x, y = start
    c = (1-3*t*t)/(1+3*t*t)
    s = 2*t/(1+3*t*t)
    return x*c + 3*y*s, y*c - x*s


a = Q(1, 2)
c0 = (-a, a)
cl = (a, a)
def coeffs(x):
    return ((2*x+2*x*x, -2-8*x-6*x*x, 2+6*x+36*x*x),
            (-2*x+2*x*x, 2-4*x-6*x*x, 6-18*x+36*x*x),
            (-2*x+2*x*x, 4*x-12*x*x, 8-18*x+18*x*x))


def poly(p, y):
    return p[0] + y*(p[1]+p[2]*y)


def values(x, y):
    # Direct substitution of the positions in section 5.
    X = add((a, 0), arc(-x, cl))
    C = add(X, arc(y, cl))
    Z = add(X, arc(y, c0))
    L = add(X, arc(y, (-1, 0)))
    return tuple((d2(p,q)-1)*(1+3*x*x)*(1+3*y*y)/3
                 for p,q in ((C,(2,a)), (Z,(-a,1)), (L,(-1,a))))


def resultant(p, q):
    c,b,u = p
    f,e,d = q
    return (u*f-c*d)**2 - (u*e-b*d)*(b*f-c*e)


# Multiply each rational substitution by the other factor (1+3x²)(1+3y²).
# Equality is now polynomial of degree at most four in each variable.
for i,j in product(range(-3,4), repeat=2):
    x,y = Q(i,7),Q(j,9)
    assert values(x,y) == tuple(poly(p,y) for p in coeffs(x))
# Both sides have degree at most eight, so the evaluations are conclusive.
for i in range(-6,7):
    x = Q(i,13)
    f,g,k = coeffs(x)
    assert resultant(f,g) == -1024*x**3*(1-3*x)*(1+3*x*x)
    assert resultant(f,k) == -64*x*(1-3*x)*(1+3*x*x)**3
    assert poly(f,x) == -4*x*x*(1-9*x*x)

cuts = feasible = 0
for i in range(1,100):
    x = Q(i,300)
    f,g,k = coeffs(x)
    for j in range(101):
        y = Q(j,300)
        cuts += 1
        if poly(f,y) >= 0:
            feasible += 1
            assert y < x
            assert poly(g,y) < 0 and poly(k,y) < 0

# Tests of nested chords, angle intervals, and the two prescribed sites.
cs = [arc(Q(i,108), c0) for i in range(37)]
assert cs[0] == c0 and cs[-1] == cl
pairs = {(i,j):add(cs[i],cs[j]) for i,j in product(range(37),repeat=2)}
chords = intervals = swaps = 0
for i,j,k,r in combinations(range(37),4):
    outer = d2(cs[i],cs[r])
    assert d2(pairs[i,k],pairs[j,r]) <= outer <= 1
    chords += 1
    delta = sub(add((1,0),pairs[i,k]),pairs[j,r])
    assert 0 < d2(delta,(0,0)) < 1
    swaps += 1
for (i,j),p in pairs.items():
    if i > j:
        continue
    for k,c in enumerate(cs):
        assert (d2(p,c)<=1) == (i<=k<=j)
        intervals += 1
print('49 polynomial grid points, 13 resultant arguments')
print(f'{cuts} cuts ({feasible} feasible), {chords} nested chords, '
      f'{intervals} angle memberships, {swaps} swap restrictions')
