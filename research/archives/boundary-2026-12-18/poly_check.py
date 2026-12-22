"""Exact checks of the exponent comparisons and finite path arguments in POLY.md."""
from fractions import Fraction
from random import Random

# Use units of 1/1000 for the powers. Keep products exact.
def mul(i,j):
    return Fraction(i*j,1000)
powers = [
    998 < 1000, 910+50 < 970, 3*810 > 2006, 10 > 6,
    910-5 > 890+5, 890+2*810 > 2006, 810+25 < 880,
    810+25-60 < 780, 810+2*780 > 2006,
    mul(1050,950) < 1000, 1000+Fraction(2000000,1050) > 2006,
    1000-mul(990,50) < 990, 1994-1000 > mul(1040,950), 1040>1003,
    1003+505 < 2000, 1009 < 2*505, mul(997,1003) < 1000,
    Fraction(1009000,997) < 2000,
    1000+Fraction(2000000,997)-mul(10,997) < 3000-3,
    1009-2*550 < -15, 15+550 < 990, 1003-15 < 990,
    990-15 == 975, 1000-930-95 == -25, 1003+95-228 == 870,
    max(2000-55,1000+930,1003+870+55) < 2*975,
    870-3==867, 2*867-228-1200==306, 1003<1200
]
assert all(powers)
rng = Random(149911)
def caps(z,steps):
    for s,p in reversed(steps):
        z = [min(v, z[(k+s)%len(z)]+p) for k,v in enumerate(z)]
    return z
def advance(z,steps):
    for s,p in steps:
        z = [max(v, z[(k-s)%len(z)]-p) for k,v in enumerate(z)]
    return z

def steps(n):
    return [(rng.choice((-1,1)),rng.randint(0,9)) for _ in range(n)]

# Arbitrary zero-price prefix, witness at x. Require many affordable turns
# of a single sign after the witness. Independently propagate by maxima,
# then compute the full dynamic-programming cap at every tested start.
counts = [0,0,0]
for _ in range(600):
    r = rng.randint(2,9)
    suffix = steps(15*r)
    sign = rng.choice((-1,1))
    cost = rng.randint(1,6)
    for j in rng.sample(range(len(suffix)),6*r):
        suffix[j]=(sign,rng.randint(1,cost))
    M = rng.randrange(1,r+1)
    size = 48*r+1
    x = 18*r
    z = [0]*size
    z[x] = 2*M+4*r*cost
    top = advance(z,suffix)
    prefix = steps(r)
    c = caps(top,prefix+suffix)
    for shift in range(2*r,3*r+1):
        assert c[x+sign*shift]>=M
        counts[0]+=1

    # Two high entries and many very cheap turns of one sign.
    d = rng.randint(4*r,6*r)
    z[x] = z[x+d] = 2*M+d*cost
    suffix = steps(3*d)
    for j in rng.sample(range(len(suffix)),2*d):
        suffix[j]=(sign,rng.randint(0,cost))
    c = caps(advance(z,suffix),prefix+suffix)
    for k in range(x+r,x+d-r+1):
        assert c[k]>=M
        counts[1]+=1

    # Verify the deterministic estimate on a nonfree cut in a sign run.
    z = [rng.randrange(50) for k in range(30)]
    rows = [z]
    hit = set()
    for j in range(r):
        price = rng.randint(4,14)
        z = [u+rng.randrange(4) for u in advance(z,[(sign,price)])]
        rows.append(z)
        for v in range(29):
            if z[v+(sign==1)]-rows[-2][v+(sign==-1)]+price<2:
                hit.add(v)
    for v in hit:
        growth = sum(rows[-1][k]-rows[0][k] for k in (v,v+1))
        for row in rows:
            assert sign*(row[v+1]-row[v]) <= -2+growth
            counts[2]+=1
assert min(counts)>1000
print(len(powers),'exponent checks')
print(*counts,'one-site caps, two-site caps, block differences')
