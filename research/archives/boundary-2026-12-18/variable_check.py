"""Finite tests of the diagonal inequalities for moving phases."""
from itertools import product
from random import Random

def clamp(v,b):
    return min(max(0,v),b)

def test(u,b,slack):
    n = len(u[0])
    a=c=[0]*n
    x=y=r=s=[0]*n
    for v,w,d in zip(u,u[1:],slack):
        n -= 1
        f=[w[i]+clamp(v[i]-w[i],b) for i in range(n)]
        g=[w[i]-clamp(w[i]-v[i+1],b) for i in range(n)]
        def up(A,B,t):
            D=[max(A[i]-2*t[i],B[i+1]) for i in range(n)]
            return [D[i]+2*t[i] for i in range(n)],D
        a,c=up(a,c,w)
        a=[z+l for z,l in zip(a,d)]
        c=[z+l for z,l in zip(c,d)]
        x,y=up(x,y,f)
        r,s=up(r,s,g)
        for i in range(n):
            assert a[i]>=max(x[i],r[i]) and c[i]>=max(y[i],s[i])
            if i+1==n:
                continue
            assert y[i+1]<=max(c[i],c[i+1]-2*b)
            assert r[i]<=max(a[i+1],a[i]-2*b)
            for t,l in ((f,0),(g,1)):
                p=w[i+1]-w[i]
                q=v[i+l+1]-v[i+l]
                assert min(p,q)<=t[i+1]-t[i]<=max(p,q)

if __name__=='__main__':
    count=0
    for z in product(range(-2,3), repeat=6):
        for b in (1,2,4):
            test([[0]*4,z[:3],z[3:5],z[5:]],b,[[0]*j for j in (3,2,1)])
            count+=1
    rng=Random(99)
    for _ in range(1500):
        n=rng.randrange(5,30)
        u=[[0]*n]+[[rng.randrange(-60,61) for _ in range(j)] for j in range(n-1,0,-1)]
        test(u,rng.randrange(1,70),[[rng.randrange(9) for _ in v] for v in u[1:]])
        count+=1
    print('passed',count,'triangular patches')
