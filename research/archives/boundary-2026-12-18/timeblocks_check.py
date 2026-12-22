"""Integer bounds for the time block comparison and finite examples."""
from fractions import Fraction as F
from random import Random

def scalar():
    count = 0
    for M in range(1,21):
        for S in range(M+1):
            B=M-S
            for T in range(B,S+1):
                for z in range(2*M+10):
                    lhs=(M+max(0,z-2*B))**2
                    rhs=M*M+z*z+2*(S-T)*z-4*B*(M-T)
                    assert lhs>=rhs
                    count+=1
    return count

def width():
    N=5000
    b=F(143,125)
    scale=10**10
    total=extra=0
    for i in range(N):
        s=F(i,N)
        t=F(7,4)*(1-s)
        d=F(1)
        if s>=F(7,10):
            assert 1-s<t<s
            assert 1-4*(1-s)*(1-t)>0
            d=max(d, 1-4*(1-s)*(1-t)+b*(s*s-t*t))
        if d>1: extra+=1
        total+=-((-scale*2*b*(i+1))//(N*N*d))
    assert total*10000<scale*9997
    print(f"{N} intervals, {extra} improved, upper bound {total}/{scale} < 0.9997")

def blocks():
    rng=Random(803)
    count=0
    for depth in range(2,23):
        for trial in range(25):
            first=rng.randrange(depth)
            k=rng.randint(1,depth-first)
            length=5*(k+1)
            H=[rng.randint(1,100) for _ in range(length)]
            cap=[min(H[(i-j)%length] for j in range(depth-first+1)) for i in range(length)]
            sums=[0]*k
            for phase in range(k+1):
                y=[0]*length
                for j in range(first,depth):
                    prev=y
                    if j==first:
                        y=[c if i%(k+1)==phase else 0 for i,c in enumerate(cap)]
                    else:
                        y=[max(prev[i],prev[(i+1)%length]) for i in range(length)]
                    assert all(y[i]>=max(prev[i],prev[(i+1)%length]) for i in range(length))
                    if j<first+k:
                        sums[j-first]+=sum((v-y[i-1])**2 for i,v in enumerate(y))
                    count+=1
                assert all(H[i]>=max(y[i],y[(i+1)%length]) for i in range(length))
            assert all(s==2*sum(c*c for c in cap) for s in sums)
    return count

if __name__=='__main__':
    width()
    print("OK",scalar(),"scalar constraints,",blocks(),"propagated rows")
