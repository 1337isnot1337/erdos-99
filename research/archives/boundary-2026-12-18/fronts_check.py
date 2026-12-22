"""Exhaustive scalar checks and randomized finite cone tests for FRONTS."""
from itertools import product
from random import Random

def check():
    rng = Random(94587)
    variation = advance = erosion = crossing = 0
    for a,b,p in product(range(16),range(16),range(12)):
        for t in range(max(b,a-p),20):
            for M in (1,4,10,22):
                assert min(M,t)-min(M,b)+p >= max(0,min(M,a)-min(M,b))
                variation += 1
            assert max(0,a*a-t*t) <= 2*p*a
            for S in (0,4,9):
                for K in (4,9,15):
                    ca = int(0<a and a+S<=K)
                    cb = int(0<b and b+S<=K)
                    cc = int(0<t and t+S+p<=K)
                    assert 2*(t-b)+cb-cc >= 0
                    assert 2*(t-a+p)+ca-cc >= 0
                    erosion += 1
    for x in product(range(5),repeat=5):
        for r,s in product([-1,1],repeat=2):
            y = [max(x[i],x[(i-r)%len(x)]) for i in range(5)]
            k = 2+s*(s==r)
            assert max(0,y[k]-y[k+s]) == max(0,x[2]-max(x[2+s],x[2+2*s]))
            assert max(0,y[k]-y[k+s]) <= max(0,x[2]-x[2+s])
            advance += 1
    for L in range(1,7):
        for signs in product([-1,1],repeat=2*L):
            s = 1 if sum(signs)>=0 else -1
            labels = [s*(signs[:k].count(s)+1) for k in range(2*L+1)]
            for r in range(L):
                assert any(x%L==r for x in labels)
                crossing += 1
    boxes = 0
    for m in range(2,40):
        N = 10*m
        for _ in range(25):
            z = [[0]*N]
            S = [0]
            K = 12*m
            for j in range(1,m+2):
                p, sign = rng.randrange(5),rng.choice((-1,1))
                new = [max(z[-1][i],z[-1][(i-sign)%N]-p,
                           rng.choice([0,0,0,rng.randrange(50*m)]) if rng.random()<0.08 else 0)
                       for i in range(N)]
                z.append(new)
                S.append(S[-1]+p)
                def B(t,i):
                    return int(4*m+t<=i<7*m-t and 0<z[t][i] and z[t][i]+S[t]<=K and t<=m)
                for i in range(N):
                    for h,cost in [(i,0),((i-sign)%N,p)]:
                        assert 2*(z[j][i]-z[j-1][h]+cost)-B(j,i)+B(j-1,h)>=0
                boxes += 1
            total = sum(abs(min(K,row[i])-min(K,row[i-1])) for row in z[1:-1] for i in range(N))
            assert total <= 2*N*(K+S[-1])
    print("OK",variation,"variation,",erosion,"lowerings,",advance,"advance,",crossing,"syndetic,",boxes,"cone rows")

if __name__=="__main__":
    check()
