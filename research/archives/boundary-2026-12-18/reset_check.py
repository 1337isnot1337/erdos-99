"""Small integer-grid and randomized audits of RESET.md."""
from random import Random
from itertools import product

def jump():
    count = 0
    for d in range(1,6):
        for r in (4*d+1,6*d,20*d):
            for b in (0,2*r):
                for x in range(350):
                    z = max(0,x-b)
                    new_b = 0 if b == 0 else b-2*d
                    assert z+d >= max(0,x-2*d) - new_b
                    count += 1
    return count

def slope():
    count = 0
    for d in (1,2,4):
        for U,M in product(range(0,10,2), range(5,25)):
            H = U+M+3
            def numerator(z):
                return 2*H*z-min(z,d)*max(0,H-U-z)
            for l in range(d,39):
                for u in range(l,40):
                    a = numerator(u)-numerator(l)
                    overlap = min(M,u)-min(M,l)
                    assert a*a-(2*H*(u-l))**2 >= 4*H*d*(u-l)*overlap
                    count += 1
    return count

def clipped():
    rng = Random(121)
    count = 0
    for n in range(2,32):
        for rep in range(12):
            m = rng.randrange(3,100)
            T = rng.randrange(3,200)
            z = [0]*m
            energy,price = 0,0
            for j in range(n):
                b,s = rng.randrange(13),rng.choice((1,-1))
                new = [max(z[i],z[(i-s)%m]-b,rng.randrange(2*n)) for i in range(m)]
                z = new
                price += b
                v = [min(x,T) for x in z]
                energy += sum((x-y)**2 for x,y in zip(v,v[1:]+v[:1]))
                assert energy <= 2*sum(x*x+price*x for x in v)
                count += 1
    return count

def suffix():
    rng = Random(300)
    count = 0
    for t in range(20,180):
        for case in range(50):
            # scaled version with first fixed indices at any cost
            prefix = rng.randint(-4*t,4*t)
            H = 2000*t
            gamma = 1/1000
            cost = rng.randrange(int(gamma*H))
            prefix = rng.randint(-3-cost,3+cost)
            delta = rng.randint(8*t,12*t)+prefix
            assert 0 <= delta <= 16*t
            turns = rng.sample(range(20*t),cost)
            assert 20*t-len(turns) >= delta
            assert H-cost-10*delta >= gamma*H
            count += 1
    return count

if __name__ == '__main__':
    print('jump',jump(),'edges',slope(),'clipping',clipped(),'paths',suffix())
