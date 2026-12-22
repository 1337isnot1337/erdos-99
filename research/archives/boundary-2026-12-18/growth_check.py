"""Finite checks for minimum propagation, signs and the simultaneous-row estimate."""
from random import Random
from math import sqrt
rng = Random(201899)
cases = triples = steps = 0
for m in range(2,35):
    for rep in range(42):
        z = [[0]*(m+1)]
        minimum = [0]
        for j in range(1,m+1):
            r = rng.randint(-j, j)
            v = [max(x-r, y+r)+rng.randrange(j+1) for x,y in zip(z[-1],z[-1][1:])]
            z.append(v)
            minimum.append(min(v))
            assert minimum[-1]-minimum[-2] >= abs(r)
        for length in range(1,m//2+1):
            count = 0
            for j in range((m+1)//2,m-length+1):
                v = z[j+length]
                k = v.index(min(v))
                w = z[j][k:k+length+1]
                assert len(w)==length+1 and min(w)>=minimum[j] and max(w)<=2*minimum[j+length]-minimum[j]
                triples+=1
                # At scale eta*a*c = 1/2.
                short = 0
                for x,y in zip(z[j],z[j][1:]):
                    short = short+1 if (x-y)**2 < j else 0
                    steps+=1
                    if short >= length:
                        break
                if short < length:
                    assert max((x-y)**2 for x,y in zip(w,w[1:])) >= j
                    count+=1
            assert count*count*m <= 8*length*length*minimum[-1]**2
            assert sum(minimum[j+length]-minimum[j] for j in range(m-length+1))<=length*minimum[-1]
            cases+=1
print(cases,"triangular estimates,",triples,"ancestor intervals and",steps,"step tests passed")
