"""Finite checks of the oriented line identity with several independent branchings."""
from math import cos,sin,pi,hypot
from random import Random

rng = Random(147)
cuts = 0
for i in range(50):
    theta = rng.uniform(.24,pi/3-.24)
    d = [(cos(theta+j*pi/3),sin(theta+j*pi/3)) for j in range(3)]
    # The middle ray can split equally onto the two oblique rays at any vertex.
    finite, rays, bottom = [], [], []
    for j in range(6):
        p = (3*j,0)
        w = rng.randrange(1,14)
        bottom.append((p,d[1],w))
        for k in range(rng.randrange(12)):
            finite.append((p,d[1],w))
            p = (p[0]+d[1][0],p[1]+d[1][1])
            part = rng.random()*w
            rays.extend((p,d[r],part) for r in [0,2])
            w -= part
        rays.append((p,d[1],w))
    assert hypot(*(sum(v[k]*w for p,v,w in bottom)-sum(v[k]*w for p,v,w in rays) for k in [0,1]))<1e-10
    for _ in range(200):
        a = rng.random()*2*pi
        b = rng.uniform(-14,24)
        def dot(v):
            return cos(a)*v[0]+sin(a)*v[1]
        crossing = sum(w*abs(dot(v)) for p,v,w in finite
                       if (dot(p)-b)*(dot(p)+dot(v)-b)<0)
        crossing += sum(w*abs(dot(v)) for p,v,w in rays if (dot(p)-b)*dot(v)<0)
        diff = sum(w*max(0,dot(v)) for p,v,w in rays)
        diff -= sum(w*dot(v) for p,v,w in bottom if dot(p)>b)
        assert abs(diff-crossing)<1e-9
        cuts += 1
print(cuts,"cuts on branched loads")
