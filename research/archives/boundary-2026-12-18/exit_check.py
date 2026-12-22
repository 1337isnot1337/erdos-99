"""Exact tests of transverse momentum and vertical flux across moving cuts."""
from fractions import Fraction as Q
from random import Random
rng=Random(146)
tests=0
for _ in range(300):
    # Three slope classes carrying vertical flux, middle flux may be split.
    s=[-Q(rng.randrange(5,10)),Q(rng.randrange(-2,3)),Q(rng.randrange(5,10))]
    base=[(Q(rng.randrange(-12,13)),m,Q(rng.randrange(1,7)),Q(0),None) for m in s for _ in range(3)]
    rays=[]
    for x,m,w,t,_ in base:
        if m==s[1] and rng.randrange(3):
            T=Q(rng.randrange(1,8))
            rays.append((x,m,w,t,T))
            for u,v in [(s[0],s[2]),(s[2],s[0])]:
                rays.append((x+(m-u)*T,u,w*(m-v)/(u-v),T,None))
        else:
            rays.append((x,m,w,t,None))
    for m in s:
        b=Q(rng.randrange(-20,20))+Q(1,3)
        M=sum(w for x,p,w,t,r in base if x>b)
        K=sum(w*(p-m) for x,p,w,t,r in base if x>b)
        final=[(x,p,w) for x,p,w,t,r in rays if r is None]
        M1=sum(w for x,p,w in final if p>m or p==m and x>b)
        K1=sum(w*(p-m) for x,p,w in final if p>m)
        events=[]
        for x,p,w,t,r in rays:
            if p==m:continue
            y=(b-x)/(p-m)
            if y>t and (r is None or y<r):
                events.append((y,w if p>m else -w,w*abs(p-m)))
        for y,dM,dK in sorted(events):
            assert abs(M1-M)*3<=K1-K
            M+=dM
            K+=dK
            assert M>=0
            tests+=1
        assert M==M1 and K==K1
        assert K1==sum(w*max(0,p-m) for x,p,w in final)
        # The sum of all the jumps of M1 as b increases is the axial mass.
        def limit(c):
            return sum(w for x,p,w in final if p>m or p==m and x>c)
        assert limit(-200)-limit(200)==sum(w for x,p,w in final if p==m)
print(tests,"crossing updates on 900 finite cuts")
