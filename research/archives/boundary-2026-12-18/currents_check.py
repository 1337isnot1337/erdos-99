"""Integer tests of the cut and variation estimates for strip pressures."""
from random import Random
from itertools import product

def steps(h,e,K):
    # h includes two collars, e_j is the local error at the j-th cut
    n=len(h)-2
    assert len(e)==n+1
    assert all(abs(z)<=K*(h[i]+h[i+1]) for i,z in enumerate(e))
    phi=[sum(h[1:1+i])-e[i] for i in range(n+1)]
    mu=[abs(u-v) for u,v in zip(phi,phi[1:])]
    assert sum(mu)<=(1+4*K)*sum(h)
    count=0
    for j in range(n):
        m=min(j,n-1-j)
        b=lambda r:sum(h[j-r+1:j+r+2])
        f=sum(h)
        for l in reversed(range(1,m+1,2)):
            u=sum(mu[j-l:j+l+1])
            assert (1+K)*b(l-1)<=u+K*b(l+1)
            assert b(l-1)<=b(l)<=u+K*(b(l+1)-b(l-1))
            f=(u+K*f)//(1+K)
            assert b(l-1)<=f
            count+=1
        assert h[j+1]<=f
    return count

if __name__=='__main__':
    checks=0
    for h in product(range(3),repeat=5):
        for signs in product([-1,0,1],repeat=4):
            checks+=steps(h,[s*(a+b) for a,b,s in zip(h,h[1:],signs)],1)
    rng=Random(99)
    for j in range(240):
        n=rng.randrange(5,90)
        K=rng.randrange(1,12)
        h=[rng.randrange(0,100)**3 if rng.randrange(4) else 0 for i in range(n+2)]
        e=[rng.randint(-m,m) for m in [K*(a+b) for a,b in zip(h,h[1:])]]
        checks+=steps(h,e,K)
    # A chain on a zigzag path with loads parallel to the edges.
    # Interior residuals are paired with arbitrary infinitesimal velocities.
    cuts=0
    for _ in range(150):
        sites=[(i,rng.randrange(-10,11)) for i in range(25)]
        forces=[(0,0) for i in sites]
        v=[(rng.randrange(-8,9),rng.randrange(-8,9))]
        cur=[0]
        for i,(p,q) in enumerate(zip(sites,sites[1:])):
            s,w=q[1]-p[1],rng.randrange(1,10)
            t=rng.randrange(-5,6)
            x,y=v[-1]
            v.append((x-s*t,y+t))
            cur.append(w*(x+s*y))
            assert cur[-1]==w*(v[-1][0]+s*v[-1][1])
            for k,sg in ((i,1),(i+1,-1)):
                a,b=forces[k]
                forces[k]=(a+sg*w,b+sg*w*s)
        cur.append(0)
        scores=[a*x+b*y for (a,b),(x,y) in zip(forces,v)]
        for k in range(len(cur)):
            for i in range(k):
                assert sum(scores[i:k])==cur[k]-cur[i]
                cuts+=1
    print(checks,'interior bounds;',cuts,'cut identities')
