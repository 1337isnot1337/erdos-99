"""Deterministic checks for THRESHOLD. Uses exact arithmetic for constants."""
from fractions import Fraction as F
from itertools import product
from random import Random

def check():
    m = 100000
    assert F("0.99895")**2*F("1.002") < F(m-1,m)**2
    assert F("0.99895")**2 > F("0.9979")
    assert F("1.001")-F("0.89")*F("0.99895") < F("0.113")
    gain = F("0.99895")/(F("0.99895")+F("0.113"))*(
        F("0.998")*F("0.89")**2-4*F("1.001")*F("0.113"))
    assert gain>F("0.30")
    first = F("1.0001")*(1+F(3,m))/F("1.002")
    second = F("1.0001")*((1+F(3,m))/F("0.9979")-F("0.11")**2*(
        1/F("0.9979")-1/F("1.28")))
    assert first<1 and second<1
    for t in range(m,m+100):
        n = 11*t//100
        assert n*(n+3)*10000>=121*t*t
    scalar = count = pattern = 0
    for V in range(1,36):
        for B in range(V+1):
            for x in range(100):
                lhs = (V+max(0,x-2*B))**2 - V**2
                rhs = x*x+2*(V-B)*x-4*B*V
                assert (V+B)*lhs>=V*rhs
                scalar += 1
    for n in range(1,10):
        for flags in product([0,1],repeat=n+1):
            if any(a and b for a,b in zip(flags,flags[1:])):
                continue
            for signs in product([-1,1],repeat=n):
                for s in (-1,1):
                    missed = [True]*(signs.count(s)+1)
                    pos = 0
                    for j,bad in enumerate(flags):
                        if j and signs[j-1]==s: pos+=1
                        if not bad: missed[pos]=False
                    assert not any(a and b for a,b in zip(missed,missed[1:]))
                    count += 1
    rng = Random(57)
    for t in range(1,34):
        for _ in range(16):
            rows = [rng.randrange(t) for _ in range(15)]
            N = sum(t-s+1 for s in rows)
            top = [rng.randint(1,1000) for i in range(N)]
            z = [[0]*N for _ in range(t)] + [top]
            ix = 0
            expected = [0]*t
            for s in rows:
                i = ix+t-1-s
                H = min(top[(i-d)%N] for d in range(t+1-s))
                for j in range(s,t):
                    expected[j]+=H*H
                    for d in range(j-s+1):
                        z[j][i-d]=H
                ix = i+2
            for j in range(t):
                assert all(z[j][i]<=min(z[j+1][i],z[j+1][i-1]) for i in range(N))
                assert sum((z[j][i]-z[j][i-1])**2 for i in range(N))==2*expected[j]
                pattern+=1
    print("OK",scalar,"cap,",count,"time/column,",pattern,"pattern rows")
    print("gain",float(gain),"width bounds",float(first),float(second))

if __name__=="__main__":
    check()
