"""Projection signs for two crossing paths and the range allowed at the wall."""
from math import sin,cos,pi,sqrt
count=0
a=sqrt(3)/2
for k in range(1,240):
    angle=k*pi/720
    directions=[angle+i*pi/3 for i in [2,1,0]]
    slopes=[cos(t)/sin(t) for t in directions]
    assert slopes[0]<-1/sqrt(3)<slopes[1]<1/sqrt(3)<slopes[2]
    for i in range(3):
        for j in range(i+1,3):
            d,f=directions[i],directions[j]
            assert abs(sin(d-f)-a)<1e-12
            for t in range(101):
                # Transverse deviation -1 and longitudinal deviation in [0,.1].
                u=-sin(d)+t*cos(d)/1000
                v=cos(d)+t*sin(d)/1000
                assert cos(f)*u+sin(f)*v<-.8
                count+=1
print(239,"slope intervals and",count,"meeting projections")
