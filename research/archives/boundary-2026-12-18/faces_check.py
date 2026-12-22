"""Local finite checks for the unit-direction and incidence calculations."""
from collections import Counter
from itertools import combinations
from math import gcd

def add(a, b):
    return a[0] + b[0], a[1] + b[1]

def turn(a):
    # zeta**2 = zeta - 1
    x, y = a
    return -y, x + y

def orbit(a):
    for _ in range(6):
        yield a
        a = turn(a)

def norm(a):
    x, y = a
    return x*x+x*y+y*y

roots = list(orbit((1, 0)))
sums = Counter()
seen = {}
for k in range(7):
    for subset in combinations(roots, k):
        a = (sum(x for x, y in subset), sum(y for x, y in subset))
        n = norm(a)
        sums[n] += 1
        assert a in seen.setdefault(n, set(orbit(a)))
assert sums == {0:10, 1:36, 3:12, 4:6}
print("exact subset sums by squared norm", dict(sums))

# For a finite graph with one vector in the two rows of one face
# and its opposite in the two rows of another, check actual ranks by
# integer elimination. Include dependent columns and disconnected graphs.
def rank(columns):
    pivots = {}
    for column in columns:
        for i in range(len(column)):
            a = column[i]
            if a == 0:
                continue
            if i not in pivots:
                pivots[i] = column
                break
            p = pivots[i]
            column = [p[i]*x-a*y for x,y in zip(column,p)]
            divisor = gcd(*column) or 1
            column = [x//divisor for x in column]
    return len(pivots)

edges = list(combinations(range(5),2))
def build(i,j,d):
    return [int(k==i)*x-int(k==j)*x for k in range(5) for x in d]

counts = [0,0,0]
for mask in range(1,1<<len(edges)):
    blocks = [{k} for k in range(5)]
    indices = [i for i in range(len(edges)) if mask >> i & 1]
    for i in indices:
        a,b = edges[i]
        joined = blocks[a] | blocks[b]
        for x in joined:
            blocks[x] = joined
    bound = 2*(5-len(set(map(frozenset,blocks))))
    for case in range(3):
        cols = [build(*edges[i], roots[int((edges[i][1]-edges[i][0]) in (1,4)) if case==1 else i*case % 6]) for i in indices]
        r = rank(cols)
        assert r <= bound
        counts[0] += 1
        counts[1] += int(r == bound)
        counts[2] += int(r < len(cols))
assert all(counts)
print("incidence rank checks, tight, dependent", counts)
