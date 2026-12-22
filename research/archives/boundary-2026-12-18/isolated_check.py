"""Exact finite checks for the isolated-vacancy disk and the outside horizontal gaps."""
from fractions import Fraction as F


def test():
    positions=[]
    for i in range(-25,26):
        for j in range(-50,51):
            x,y=F(i,50),F(j,50)
            r=x*x+y*y
            if not r or r>1 or 2*abs(x)>r:
                continue
            if y<0 and 3*y*y>x*x:
                continue
            assert y>0
            positions.append((x,y,r))
    count=0
    for x,y,r in positions:
        for X,Y,R in positions:
            if r<1 or R<1:
                assert (X-x)**2+(Y-y)**2<1
                count+=1
    print(count,'disk checks')
    count=0
    for i in range(500):
        u=F(i,1000)
        b=F(1,2)-u
        left=-100
        for row in [-1,0,1]:
            start=left-F(row,2)
            last=min(0,row)-F(row,2)
            for x in [start,start+b,last,last-1+b]:
                assert left-2+F(1,2)<x-1 or (x==left-F(1,2))
                assert 2-u-F(1,2)>x+1
                count+=1
    print(count,'outside position checks')


if __name__=='__main__':
    test()
