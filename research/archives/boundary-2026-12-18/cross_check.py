"""Small exact checks of the horizontal barrier and Fourier period argument."""
from math import gcd
from itertools import product


def main():
    n=0
    for x,h in product(range(61),range(61)):
        # horizontal displacement x/60 and vertical height a*h/60 above a tip
        if 4*x*x+3*h*h>=4*60*60:
            assert x>=30
            if x==30:
                assert h==60
            n+=1
    print(n,'strip tests')
    m=0
    for d in range(2,20):
        for i,j in product(range(d),repeat=2):
            if gcd(i,j,d)!=1:
                continue
            dual=[(x,y) for x,y in product(range(-4,5),repeat=2) if (x*i+y*j)%d==0]
            for (x,y),(a,b) in product(dual,repeat=2):
                D=x*b-y*a
                if D:
                    assert D%d==0
                    m+=1
    print(m,'nonparallel resonance tests')


if __name__=='__main__':
    main()
