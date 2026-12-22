"""Finite algebraic diagnostics for the connected-component test."""
from itertools import combinations, product
from fractions import Fraction as F

def det(x,y):
    return x[0]*y[1]-x[1]*y[0]

def unit(t):
    d = 1+t*t
    return (1-t*t)/d, 2*t/d

# Mixed lengths need no root arithmetic for the rank test.
vectors = []
for t,l in product([F(i,5) for i in range(-7,9)],(1,2,3)):
    u = unit(t)
    assert sum(x*x for x in u)==1
    vectors.append(tuple(l*x for x in u))

counts=[0,0,0]
for a,b,c in combinations(vectors,3):
    w=det(b,c),det(c,a),det(a,b)
    assert all(sum(s*x[k] for s,x in zip(w,(a,b,c)))==0 for k in (0,1))
    if not any(w):
        counts[0]+=1
    elif 0 in w:
        # Exactly one vector has the independent direction.
        assert w.count(0)==1
        counts[1]+=1
    else:
        counts[2]+=1
assert all(counts)
print("three-group vector equations, collinear / forced zero / proportional",counts)

def row(x,y,b):
    return [x**i*y**(k-i) for k in range(b+1) for i in range(k+1)]

def rank(rows):
    base={}
    for v in rows:
        for i in range(len(v)):
            if v[i]:
                if i not in base:
                    base[i]=[F(z,v[i]) for z in v]
                    break
                v=[x-v[i]*c for x,c in zip(v,base[i])]
    return len(base)

tests=0
for q in range(1,8):
    dim=(q+1)*(q+2)//2
    for a,b in product(range(-2,3),repeat=2):
        data=[row(x+a,y+b,q) for x in range(q+1) for y in range(q+1-x)]
        assert rank(data)==dim
        # The q-th degree graph gives a codimension-one span.
        sample=[row(t+a,t**q+b,q) for t in range(1,dim+2)]
        assert rank(sample)==dim-1
        tests+=1
print("translated planar and algebraic-curve samples",tests)
