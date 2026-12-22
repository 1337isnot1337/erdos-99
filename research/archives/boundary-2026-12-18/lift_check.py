"""Exact finite tests of admissibility and energy-loss estimates in the lift."""

from random import Random
from itertools import product


def test():
    rng = Random(9918)
    cases=0
    for _ in range(200):
        m=rng.randrange(2,15)
        n=rng.randrange(3,21)
        b=[0]+[rng.choice([0,1,3,10,100]) for _ in range(m)]
        sign=[rng.randrange(2) for _ in b]
        cost=[(u if s else 0,0 if s else u) for u,s in zip(b, sign)]
        z=[[0]*n]
        shift=[0]
        for j in range(1,m+1):
            shift.append(shift[-1]+b[j])
            z.append([max(z[-1][(i+k)%n]-cost[j][k] for k in (0,1))
                      +rng.randrange(9) for i in range(n)])
        C=z.copy()
        for j in range(m-1,0,-1):
            C[j]=[min(C[j+1][(i-k)%n]+cost[j+1][k] for k in (0,1))
                  for i in range(n)]
            assert all(C[j][i]>=z[j][i] for i in range(n))

        def check(Z):
            count=0
            assert Z[m]==z[m] and Z[0]==z[0]
            for j,i,k in product(range(1,m+1),range(n),(0,1)):
                assert Z[j][i]>=Z[j-1][(i+k)%n]-cost[j][k]
                count+=1
            return count

        M=rng.randrange(2,80)
        for s in range(1,m):
            Z=z.copy()
            for j in range(1,m):
                Z[j]=[0 if j<s else rng.randrange(2)*min(M,C[j][i]) if j==s
                      else max(z[j][i],min(M,C[j][i])) for i in range(n)]
                if j>s:
                    for i in range(n):
                        l,u=sorted((z[j][i-1],z[j][i]))
                        assert (u-l)**2-(Z[j][i]-Z[j][i-1])**2<=2*(u-l)*max(0,min(M,u)-l)
            cases+=check(Z)

        U=set()
        for j in range(1,m):
            U.update(range(shift[j],shift[j]+M))
        assert len(U)==M+sum(min(M,b[j]) for j in range(2,m))
        d0=rng.randrange(1,M+1)
        scale=3*len(U)
        Z=[[scale*x for x in row] for row in z]
        for j in range(1,m):
            for i,x in enumerate(z[j]):
                Z[j][i]-=min(x,d0)*sum(v>=x+shift[j] for v in U)
        for j,i,k in product(range(1,m+1),range(n),(0,1)):
            assert Z[j][i]>=Z[j-1][(i+k)%n]-scale*cost[j][k]
            cases+=1
    return cases


if __name__=="__main__":
    print(test(),"integer diagonal comparisons")
