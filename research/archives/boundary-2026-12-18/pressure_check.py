"""Finite arithmetic for the strip-pressure note. No asymptotic/stationary claim is tested."""
from fractions import Fraction as F
from random import Random
r = Random(391704)


def vec():
    return r.randrange(-8, 9), r.randrange(-8, 9)


def sub(p, q):
    return tuple(a-b for a, b in zip(p, q))


def dot(p, q):
    return sum(a*b for a, b in zip(p, q))


def check_flux():
    # Superpose finite trusses (random star centers with weighted barycentric
    # forces). Endpoints designated as anchors have zero acceleration. Test
    # pure cut cancellation including repeated abscissas and vertical edges.
    total = 0
    for _ in range(600):
        a, E, W = {}, [], {}
        for j in range(8):
            p = vec()
            arms = [vec() for _ in range(3)]
            arms.append(tuple(-sum(c) for c in zip(*arms)))
            a[j] = vec()
            for d in arms:
                q = sub(p, d)
                e = (p, q, j, 100+j)
                if p[0] > q[0]:
                    e = (q, p, 100+j, j)
                a[100+j] = (0, 0)
                E.append(e)
            W[j] = r.randrange(-6, 10)
        charges = [W[u%100]*dot(sub(q,p), sub(a[v],a[u])) for p,q,u,v in E]
        for i in range(-9, 10):
            lhs = sum(W[u%100]*dot(sub(q,p), a[u])
                      for p,q,u,v in E if p[0] < i <= q[0])
            assert lhs == sum(b for b, (_,q,_,_) in zip(charges, E) if q[0]<i)
            total += 1
    return total


def det(m):
    a,b,c = m
    return a*c-b*b


def inertia(m):
    tr = m[0]+m[2]
    return (1,1) if det(m)<0 else ((2,0) if tr>0 else (0,2))


def diff(p,q):
    return tuple(i-j for i,j in zip(p,q))


def inv(m):
    return tuple(F(x,det(m)) for x in (m[2],-m[1],m[0]))


def check_matrix():
    equal = strict = 0
    for _ in range(50000):
        m = tuple(r.randrange(-18,19) for _ in range(3))
        u,v = vec()
        w,z = vec() if r.random()<.5 else (0,0)
        d = (u*u+w*w, u*v+w*z, v*v+z*z)
        b = tuple(x+y for x,y in zip(m,d))
        if not det(m)*det(b) or inertia(m)!=inertia(b):
            continue
        q = diff(inv(m),inv(b))
        assert det(q)>=0 and min(q[0],q[2])>=0
        assert (det(q)>0)==(det(d)>0)
        if det(d):
            strict+=1
        else:
            equal+=1
    return equal, strict


def check_jets():
    # Rational unit circles. Evaluate d=(1-t^2,2t)/(1+t^2)
    # and its exact first and second derivatives.
    count=0
    for i in range(-150,151):
        t = F(i,37)
        a = 1+t*t
        d = ((1-t*t)/a, 2*t/a)
        dotd = (-4*t/a**2, 2*(1-t*t)/a**2)
        ddotd = ((12*t*t-4)/a**3,4*t*(t*t-3)/a**3)
        for slope,acc in [vec() for _ in range(12)]:
            p = tuple(slope*x for x in dotd)
            q = tuple(-acc*x-slope*slope*y for x,y in zip(dotd,ddotd))
            assert dot(d,d)==1 and dot(d,p)==0 and dot(d,q)==dot(p,p)
            count+=1
    return count


print('signed flux cuts:',check_flux())
print('inverse comparisons singular / definite increment:', *check_matrix())
print('circle jets:',check_jets())
