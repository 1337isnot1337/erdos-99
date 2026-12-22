"""Exact tests of the differentiated-contact and segment crossing identities."""
from fractions import Fraction as F
from itertools import product


def dot(x,y):
    return x[0]*y[0]+x[1]*y[1]


def subtract(x,y):
    return x[0]-y[0],x[1]-y[1]


def contact_tests():
    count=0
    for z in range(-8,9):
        x=F(1-z*z,1+z*z),F(2*z,1+z*z)
        assert dot(x,x)==1
        for h,r,j in product(range(-4,5),repeat=3):
            # angular rate h, acceleration r, arbitrary added multiple j of first derivative
            y=-h*x[1],h*x[0]
            neg=h*h*x[0]+r*x[1],h*h*x[1]-r*x[0]
            v=neg[0]+j*y[0],neg[1]+j*y[1]
            assert dot(x,y)==0 and dot(x,v)==dot(y,y)
            count+=1
    return count


def segment_tests():
    count=0
    for r in range(-3,4):
        e=F(1-r*r,1+r*r),F(2*r,1+r*r)
        for ix,iy,iz in product(range(1,10),range(1,17),range(1,17)):
            if (iy+iz)**2>=300:
                continue
            x,y,z=F(ix,10),F(iy,10),F(iz,10)
            mean=0
            for X,m in [((-x,0),1-x),((1-x,0),x)]:
                for t,n in [(-y,z/(y+z)),(z,y/(y+z))]:
                    d=subtract(X,(t*e[0],t*e[1]))
                    mean+=m*n*dot(d,d)
            assert mean==x*(1-x)+y*z<1
            count+=1
    return count


if __name__=='__main__':
    print(contact_tests(),'differentiated contacts and',segment_tests(),'crossing identities')
