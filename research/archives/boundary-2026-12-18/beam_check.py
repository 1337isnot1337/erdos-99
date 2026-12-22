"""Check the moment and lateral loss formulas on finite assemblies of straight beams."""
from fractions import Fraction as Q
from random import Random
rng=Random(11)
identities=losses=0
for _ in range(200):
    # Balanced vertex at X=c, t=0. Incoming beams have independent slopes,
    # outgoing directions are the barycentric direction or a balanced split.
    c=Q(rng.randint(-10,10),5)
    incoming=[(rng.randint(1,7),Q(rng.randint(-9,9),5)) for j in range(4)]
    m=sum(w for w,s in incoming)
    p=sum(w*s for w,s in incoming)
    outgoing=[(Q(m,2),p/m+d) for d in [-1,1]]
    def moment(edges,t):
        return (sum(w*(c+s*t)**2 for w,s in edges),
                2*sum(w*s*(c+s*t) for w,s in edges))
    assert moment(incoming,0)==moment(outgoing,0)
    for edges,sign in [(incoming,-1),(outgoing,1)]:
        f0,g0=moment(edges,0)
        for t in range(1,6):
            h=t*sign
            a,b=moment(edges,h)
            assert a==f0+h*g0+h*h*sum(w*s*s for w,s in edges)
            assert b==g0+2*h*sum(w*s*s for w,s in edges)
            identities+=2
        for j in range(-10,11):
            u=Q(j,3)+Q(1,97)
            def left(h):
                return sum(w*s for w,s in edges if c+s*h<u)
            t0,t1=sorted([0,5*sign])
            assert left(t0)-left(t1)==sum(w*abs(s) for w,s in edges
                                         if (c+s*t0-u)*(c+s*t1-u)<0)
            losses+=1
print(identities,"moment identities,",losses,"transverse loss tests")
