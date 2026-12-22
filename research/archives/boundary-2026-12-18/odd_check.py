"""Elementary rational / square class diagnostics for ODD.md.
No stationary or algebraic-geometry assertion is proved by running these.
"""
from fractions import Fraction as Q
from itertools import combinations, product


def norm2(v):
    return sum(x*x for x in v)


def sub(p, q):
    return tuple(x-y for x, y in zip(p, q))


def point(s):
    return ((1-s*s)/(1+s*s), 2*s/(1+s*s))


slopes = sorted({Q(i, k) for k in range(1, 9) for i in range(-13, 14)})
circle = [point(s) for s in slopes] + [(-1, 0)]
velocities = distances = 0
for p, q in product(circle, repeat=2):
    v = sub(p, q)
    assert 2*sum(x*y for x, y in zip(p, v)) == norm2(v)
    velocities += 1
for i, j in product(range(-12, 21), repeat=2):
    r = (Q(i, 8), Q(j, 8))
    a, b = norm2(r), norm2(sub(r, (1, 0)))
    if min(a, b) >= 1:
        for k in range(17):
            t = Q(k, 16)
            d = norm2(sub(r, (t, 0)))
            assert d == (1-t)*a + t*b - t*(1-t) >= Q(3, 4)
            distances += 1

# Circle intersections for basepoints (0,0) and (T+c,0) use the radical
# sqrt(4-(T+c)^2).  For products of radicals the parity vectors at their
# finite roots give square classes over C(T).  Compute their ranks from
# scratch over F2. Verify degrees over the joint field, including
# intersections between the two outer cuts.
def rootset(c):
    return frozenset((2-c, -2-c))


def degree(radicals):
    sums = {frozenset()}
    for v in radicals:
        sums |= {u ^ v for u in sums}
    return len(sums)


shifts = [Q(k, 11) for k in range(-7, 8)]
families = collisions = 0
for u, v, x, y in combinations(shifts, 4):
    central = [rootset(x), rootset(y)]
    for shared in (u, x):
        left = [rootset(u), rootset(v)]
        right = [rootset(shared), rootset(v+4)]
        cuts = left + right
        joint = degree(cuts+central)
        if shared == u:
            assert joint == degree(central)*degree(cuts)
            families += 1
        else:
            assert joint < degree(central)*degree(cuts)
            collisions += 1

print("reflected velocities", velocities, "point-to-segment identities", distances)
print("disjoint radical tests", families, "intentional overlaps detected", collisions)
