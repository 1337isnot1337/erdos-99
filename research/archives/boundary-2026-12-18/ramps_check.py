"""Integer tests for the two sloping minima and the comparison at the top."""

from random import Random


def check():
    rng=Random(60199)
    n=0
    for _ in range(600):
        m=rng.randint(1,30)
        L=rng.randint(200,1100)
        G=rng.randrange(1,100)*200
        tau=rng.randint(1,10*G)
        # Coordinates are multiplied by L, so the ramp slope is integral.
        b=[(G//2+rng.randrange(tau+1))*L for _ in range(L+1)]
        c=[(G//2+rng.randrange(tau+1))*L for _ in range(L+1)]
        slope=8*(tau+G)
        left=min(range(L+1),key=lambda i:2*b[i]+slope*i)
        right=min(range(L+1),key=lambda i:2*c[i]+slope*(L-i))
        assert 4*left<=L and 4*right>=3*L
        p=b[left]+G*L//100
        q=c[right]+G*L//100

        def f(i):
            return max(p-slope*(i-left-1),0)-max(q-slope*max(right-i,0),0)

        assert f(left+1)==p and f(right)==-q and f(right+m)==-q
        for i in range(left+1,right+1):
            assert -slope<=f(i+1)-f(i)<=0
            assert 2*b[i]-f(i)>=49*G*L//100-slope
            assert 2*c[i-1]+f(i)>=49*G*L//100-slope
            n+=2
    return n


if __name__=="__main__":
    print(check(),"integer top inequalities")
