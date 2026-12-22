"""Independent checks of the diameter-order movement and path load formula."""
from itertools import product
from math import sin, cos, pi, sqrt
from random import Random

def test_path(n):
    ind=[]
    for A in product((0,1), repeat=n-2):
        B=(0,)+A+(0,)
        if not any(a*b for a,b in zip(B,B[1:])):
            ind.append(tuple(-1 if x else max(B[(j-1)%n],B[(j+1)%n]) for j,x in enumerate(B)))
    count=0
    for h in product(range(3),repeat=n):
        v=min(sum(x*y for x,y in zip(h,z)) for z in ind)
        d={0:0}
        for j,a in enumerate(h):
            d={u:a*u+min(w for t,w in d.items() if u+t>=0) for u in range(0 if j in (0,n-1) else -2,3)}
        assert min(d.values())==2*v
        count+=1
    return count

def test_motion(n,r,k):
    # Evaluate the exact squared chord change by rotation between the two frames.
    d=2*pi/k
    R=1/(2*sin(d/2))
    v={}
    for l in range(2):
        path=list(range(l,n,2))
        cur=0
        m=len(path)+1
        for i in path+[path[-1]+2]:
            cur+=2-m if r<=i<=r+1 or r<=i-2<=r+1 else 2
            if i<n:
                v[i]=cur/10
        assert cur==0
    def mov(i,s):
        return ((d*(4*sqrt(n)*(r<=i<=r+1)+1/n+s/10),d*d*v[i]) if i in v else (0,0))
    count=0
    for step in (1,2,3,5,7):
        for i in range(-step,n):
            j=i+step
            for s,t in product((-1,0,1),repeat=2):
                if (i not in v and s) or (j not in v and t):
                    continue
                if step==1 and s+t<0:
                    continue
                x,f=mov(i,s)
                y,g=mov(j,t)
                c=(-1)**step*cos(d*step/2)
                b=(-1)**step*sin(d*step/2)
                dx=R*(c-1)
                dy=R*b
                ex=x-c*y-b*g
                ey=-y*b+g*c-f
                gain=2*(ex*dx+ey*dy)+ex*ex+ey*ey
                if step==2:
                    assert gain>0
                else:
                    gap=4*R*R*sin((step-1)*d/4)*sin((step+1)*d/4)
                    assert gain<gap
                count+=1
    return count

if __name__=='__main__':
    print(sum(test_path(n) for n in range(3,9)),'path load vectors')
    rng=Random(99)
    print(sum(test_motion(n,r,1000001) for n in (100,141,289) for r in [0,1,n-2]+[rng.randrange(n-1) for _ in range(3)]),'chord checks')
