"""Finite sampled regular arcs. Test both old and moved rows in local frames."""

from cmath import exp
from math import pi, sqrt, sin

a=sqrt(.75)


def check(u,extra,k):
    m=len(u)-2
    q=sqrt(2*sin(pi/(2*k)))
    turn=2*pi/k
    L=round(5/q)
    P=[0]
    N=[0]
    for x,y in zip(u,u[1:]):
        P.append(P[-1]+max(0,y-x))
        N.append(N[-1]+max(0,x-y))
    A=min(P[-1],N[-1])
    K=A+extra/2
    gap=max(.25,extra/2)
    left=[u[j]+(A*(P[-1]-P[j])/P[-1] if P[-1] else 0)+gap for j in range(m+1)]
    right=[u[j]-(A*(N[-1]-N[j])/N[-1] if N[-1] else 0)-gap for j in range(m+1)]
    H=.75*K
    eta=K/(8*(m+1))
    assert H**2/(m+2)>2.01*a*m+4*a*(A+gap)/(q*L)

    def indicator(j,i,B):
        return (-i)%B<=j

    def coords(j,i,new):
        if new and j<=m and 0<=i<=L-j:
            f=[x+(y-x)*i/L for x,y in zip(left,right)]
            t=f[j]
            V=sum(abs(f[l]-f[l-1]) for l in range(1,j+1))
            B=m+2
            h=V+(j+1)*eta+H*indicator(j,i,B)
            delta=H
        elif j==0:
            return 0j
        else:
            B=m+3
            delta=4*(m+3)
            h=P[j]+N[j]+j+extra*j/(m+1)+delta*indicator(j,i,B)
            t=u[j]
        v=sum(delta*delta*(1/B-.5*(indicator(j,p+1,B)-indicator(j,p,B))**2)
              for p in range(i%B))
        return j/2+2*a*q*t+q*q*v+1j*(j*a+q*h)

    def frame(j,i,s,new):
        p=sum(exp(1j*r*turn) for r in range(s)) if s>=0 else -sum(
            exp(1j*r*turn) for r in range(s,0))
        return p+exp(1j*s*turn)*coords(j,i+s,new)

    samples=set(range(-3,2*m+6)) | set(range(L-3*m-10,L+4))
    samples.update((L*r)//65 for r in range(1,65))
    tested=0
    minimum=10
    for new in (False,True):
        for j in range(m+2):
            for i in samples:
                x=coords(j,i,new)
                if j or (new and -1<=i<=L):
                    d=abs(frame(j,i,1,new)-x)
                    assert d>1,(u,new,j,i,d,"horizontal")
                    minimum=min(minimum,(d-1)/q**2)
                    tested+=1
                if j<m+1:
                    for s in (-1,0):
                        d=abs(frame(j+1,i,s,new)-x)
                        assert d>1,(u,new,j,i,s,d,"diagonal")
                        minimum=min(minimum,(d-1)/q)
                        tested+=1
    return tested,minimum


if __name__=="__main__":
    n=0
    lo=1000
    for k in (314159265359,3141592653591):
        for u,e in (([0,50,-50],0),([0,0,60,0],0),
                    ([0,0,0,0,0],100),([0,-12,-20,-33],90),
                    ([0,10,70,20,15,-20,40,-80,-110,5],0),
                    ([0,-40,80,10,0,5,4,20],140)):
            t,b=check(u,e,k)
            n+=t
            lo=min(lo,b)
    print(n,"sampled regular arc distances. Minimum normalized margin",lo)
