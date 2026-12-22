"""Integer checks of the spacing budget and numerical tests in a regular polygon."""
from math import pi, sin, cos, sqrt
from random import Random


def maximum_sums(low, gain):
    # running maximum over two turns, includes local lower bound
    n=len(gain)
    assert sum(gain)<=0
    x=low[0]
    out=[None]*n
    for i in range(2*n):
        out[i%n]=x
        x=max(x+gain[i%n], low[(i+1)%n])
    assert x==out[0]
    return out


def indicators(b,k,p,m):
    assert sum((b+1-i)*x for i,x in enumerate(m))<=p
    layers=[[0]*k for _ in range(b)]
    for begin in range(0,k-p+1,p):
        pos=begin
        for s,c in enumerate(m):
            for _ in range(c):
                last=pos+b-s-1
                for j in range(s,b):
                    for h in range(last-j+s,last+1):
                        layers[j][h]=1
                pos+=b+1-s
    for prev,cur in zip(layers,layers[1:]):
        assert all(cur[i]>=max(prev[i],prev[(i+1)%k]) for i in range(k))
    return layers


def tests():
    rng=Random(990018)
    n=0
    for b in range(1,16):
        for _ in range(10):
            m=[rng.randrange(3) for _ in range(b)]
            m[0]+=1
            p=sum((b+1-i)*x for i,x in enumerate(m))+rng.randrange(20)
            k=4*p+rng.randrange(p)
            for j,line in enumerate(indicators(b,k,p,m)):
                jumps=[abs(y-x) for x,y in zip(line,line[1:]+line[:1])]
                assert sum(jumps)==2*(k//p)*sum(m[:j+1])
                budget=8*sum(m[:j+1])
                gain=[budget-5*p*d for d in jumps]
                v=maximum_sums([0]*k,gain)
                for i in range(k):
                    assert v[(i+1)%k]-v[i]>=gain[i]
                    n+=1
    for _ in range(1500):
        k=rng.randrange(2,35)
        t=[rng.randint(-12,12) for _ in range(k)]
        gain=[rng.randint(-7,5) for _ in range(k)]
        gain[-1]-=max(0,sum(gain))
        out=maximum_sums(t,gain)
        for i,y in enumerate(out):
            best=max(t[j%k]+sum(gain[u%k] for u in range(j,i)) for j in range(i-k,i+1))
            assert best==y and out[(i+1)%k]>=y+gain[i]
            n+=1
    return n


def curved(k,b):
    # G goes to zero slowly. Test both diagonal directions and horizontal lengths
    # at the seams, the one sharp positive jump and ordinary steps.
    a=sqrt(.75)
    d=2*pi/k
    m=[1]+[0]*(b-1)
    p=b+1
    layers=indicators(b,k,p,m)
    G=7*b*sqrt(d)
    H=.85*G
    v=[]
    for line in layers:
        jumps=[abs(y-x) for x,y in zip(line,line[1:]+line[:1])]
        v.append(maximum_sums([0]*k,[8-5*p*step for step in jumps]))
    def offset(j,i):
        i%=k
        f=G*(.8-1.6*i/k)
        if j==b:
            return complex(b/2+f+.03*a*G,b*a+G)
        return complex(j/2+f+H**2*v[j][i]/(10*p),j*a+.07*G*(j+1)/b+H*layers[j][i])
    indices=sorted({i%k for i in list(range(-4*p,4*p))+[k//2,k//3,2*k//3]})
    r=complex(cos(d),sin(d))
    count=0
    for i in indices:
        for j in range(b):
            x=offset(j,i)
            for y in (1+r*offset(j,i+1),offset(j+1,i),(offset(j+1,i-1)-1)/r):
                assert abs(y-x)>1, (b,k,j,i,abs(y-x)-1)
                count+=1
    return count


if __name__=='__main__':
    print(tests(),'integer tests')
    print(sum(curved(1000003,b) for b in range(2,7)),'curved tests')
