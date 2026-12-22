"""Projected separation and comparison identities from the strip argument."""
from math import sin,cos,pi,sqrt,hypot
from random import Random
rng=Random(25)
a=sqrt(3)/2
diagonal=edges=0
for _ in range(6000):
    e=10**rng.uniform(-5,-1)
    k=rng.randrange(2,21)
    s=rng.choice([1,-1])
    v=(a*s,.5)
    f=lambda p:v[0]*p[0]+v[1]*p[1]
    # A chain of distorted unit segments, starting with zero deviation.
    X=t=0.
    values=[0.]
    for i in range(k):
        angle=e*rng.uniform(-1,1)/k
        u,b=v
        dx,dt=(u*(cos(angle)-1)-b*sin(angle),u*sin(angle)+b*(cos(angle)-1))
        assert abs(f((dx,dt))+.5*(dx*dx+dt*dt))<1e-14
        X+=dx
        t+=dt
        values.append(f((X,t)))
        diagonal+=1
    assert max(map(abs,values))<=2*k*e**2
    # Star made of two unit chains. Both loads are in vertical equilibrium
    # after choosing positive weights to cancel the horizontal components.
    def realize(theta,phi):
        directions=[(sin(theta),cos(theta)),(-sin(phi),cos(phi))]
        weights=[sin(phi)/sin(theta+phi),sin(theta)/sin(theta+phi)]
        return directions,weights
    theta,phi=rng.uniform(.1,.8),rng.uniform(.1,.8)
    l,w=realize(theta,phi)
    r,z=realize(theta+e*rng.uniform(-1,1),phi+e*rng.uniform(-1,1))
    diff=[(y[0]-x[0],y[1]-x[1]) for x,y in zip(l,r)]
    t=[.5*k*sum(q[i] for q in diff) for i in range(2)]
    eps=max(hypot(k*x-t[0],k*y-t[1]) for x,y in diff)
    for dirs,weight,sign in [(l,w,1),(r,z,-1)]:
        E=k*sum(g*(x*x+y*y) for (x,y),g in zip(diff,weight))
        F=-sign*k*sum(g*(x*u+y*v) for (x,y),g,(u,v) in zip(diff,weight,dirs))
        assert abs(F-E/2)<1e-11 and F<=-sign*t[1]+5*eps+1e-12
        assert hypot(*t)<=5*eps+sqrt(k*sum(weight)*E)+1e-12
        edges+=2*k
print(diagonal,"diagonal tests,",edges,"weighted edge comparisons")
