"""Deterministic tests for vertical order and the three-step exclusion."""
from math import sqrt

def g(z):
    return sqrt(max(0,1-z*z))

def check():
    overlap = order = triples = strip = 0
    for i in range(1,100):
        t = i/100
        for j in range(i+1):
            y = j/100
            assert g(y)+g(t-y) >= 1+g(t)-1.e-14
            overlap += 1
    for i in range(1,80):
        h = 0.5+i/160
        for j in range(1,80):
            t = j/80
            if (1-h)**2+t*t>=1 or h*h+t*t<1: continue
            for k in range(1,60):
                x = h+(1-h)*k/60
                # q=(x,-y) must clear p and (h,-t), above a graph
                # of Lipschitz constant sqrt(3) from (h,-t).
                y = g(x)
                assert t+sqrt(3)*(x-h) < t+g(x-h)
                assert y>t-g(x-h)
                order += 1
    for i in range(51,100):
        x1 = i/100
        for j in range(51,100):
            x2 = j/100
            for k in range(51,201-i-j):
                x3 = k/100
                z = 1.5-x1-x2
                lo = g(x1)+g(x2)
                assert lo >= sqrt(3)/2+g(1-z)-1.e-14
                assert lo - g(1-x3) > (2-x1-x2-x3)/sqrt(3)
                triples += 1
    # Directly search for two intervening vertices in vertical grids.
    for i in range(21):
        for j in range(i,21):
            u,v = i/20-0.5,j/20-0.5
            for k in range(1,21):
                for l in range(1,21):
                    # Span of any triple with these vertical changes.
                    d = [k/20,g(v)+l/20-g(u)-k/20,-l/20]
                    if max(map(abs,d))>=1: continue
                    dx = [max(g(t),1-g(t),0.5) for t in d]
                    assert sum(dx)>1+v-u-1.e-13
                    strip += 1
    print("OK",overlap,"overlap,",order,"order,",triples,"three-step,",strip,"strip samples")

if __name__=="__main__":
    check()
