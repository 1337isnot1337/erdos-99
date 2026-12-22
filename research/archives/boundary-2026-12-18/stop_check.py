"""Finite tests of the terminal patch of the arc argument."""
from collections import Counter
from decimal import Decimal as D, getcontext
from random import Random

getcontext().prec = 88
rng = Random(99017)
a, q = D(3).sqrt()/2, D('1e-30')
e, zero = D('0.000001'), D(0)
stats = Counter()


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def diff(x, y):
    return x[0]-y[0], x[1]-y[1]


def mul(t, x):
    return t*x[0], t*x[1]


def dot(x, y):
    return x[0]*y[0]+x[1]*y[1]


def rot(x):
    return -x[1], x[0]


def trial(t):
    b = 2+t%4
    n = b+rng.randrange(4, 14)
    l = 24
    ns = list(range(-n-5, l+n+4))
    p, f = {}, {}
    z, d = (zero, zero), (D(1), zero)
    for i in ns:
        p[i], f[i] = z, d
        z = add(z, d)
        x = q*q*rng.randrange(5, 16)/10
        d = mul(1/(1+x*x), add(mul(1-x*x, d), mul(2*x, rot(d))))

    def point(j, v, u, h):
        i = v-j
        return add(p[i], add(mul(D(j)/2 + 2*a*q*u, f[i]),
                              mul(j*a+q*h, rot(f[i]))))

    jumps = [zero]*b+[D(3)]+[D(rng.choice([0, 2, 5, 15, 800]))
                               for _ in range(n-b)]
    pi = [2*j if i>b else zero for i, j in enumerate(jumps)]
    olds, old = {}, {}
    for v in ns:
        old[0, v] = p[v]
        olds[0, v] = zero, zero
    for j in range(1, n+1):
        base = sum(jumps[:j+1])
        err = rng.randrange(-10, 5) * (q if j == 1 else q.sqrt())
        for v in ns[j:]:
            u = base + err + 4*j*v*q
            g = point(j, v, u, zero)
            h = zero
            for w in (v, v-1):
                dp = diff(g, old[j-1, w])
                x, y = dot(dp, f[v-j]), dot(dp, rot(f[v-j]))
                h = max(h, ((1-x*x).sqrt()-y)/q+q*q)
            if j>=b and rng.random()<.09:
                h += rng.randrange(1, 2500)
            if j==n and v>=b:
                h += 7500
            olds[j, v] = u, h
            old[j, v] = point(j, v, u, h)
            if (j,v-1) in old:
                dx = diff(old[j,v],old[j,v-1])
                assert dot(dx,dx)>1

    early = {i: D(rng.randrange(1200, 1700))
             for i in range(l, b+1, -b-3)}
    G = {(0, v): h for v,h in early.items()}
    for j in range(1, n+1):
        for v in range(l+j+1):
            prev = [G[j-1,v]] if (j-1,v) in G else []
            if (j-1,v-1) in G:
                prev.append(G[j-1,v-1]-pi[j])
            if prev:
                G[j,v] = max(prev)
                if j==n:
                    u,h=olds[j,v]
                    assert G[j,v]+1100<=h-u
                    stats['caps']+=1

    K, J = D(3300), D(4100)
    credits = {i:h*h/(16*a) for i,h in early.items()}
    target = sum(credits.values())-J*(l+b)-420
    assert target>0
    w = {1-b: K*q+q*target}
    for i in range(1-b,l+1):
        assert w[i]>K*q
        w[i+1]=w[i]+q*(J-credits.get(i,0))
    assert w[l+1]<=K*q
    new = {}
    end = {}
    for j in range(b):
        end[j]=l+j
        for v in range(l+j+1):
            i=v-j
            neg = max(zero,*[-olds[r,v][0] for r in range(j+1)])
            stats['large negative errors']+=int(neg>q*100000)
            u = w[i]-neg
            h = neg+w[i]+q*(-3000+200*j)+G.get((j,v),0)
            assert h>0
            new[j,v]=point(j,v,u,h)
    for j in range(b,n):
        def mark(v):
            return G.get((j,v),D('-Infinity'))+e*j/(32*n)
        v = end[j-1]+1
        u,h=olds[j,v]
        active = mark(v)>h-u+e/8
        stats['extend' if active else 'keep']+=1
        end[j]=end[j-1]+active
        for v in range(end[j]+1):
            u,h=olds[j,v]
            before=h-u-(n-j)*q/n
            val=max(before,mark(v))
            stats['old' if val==before else 'mark']+=1
            u-=3*e/4-120*q*(v-j)
            new[j,v]=point(j,v,u,val+u)
    for j in range(n+1):
        for v in range(l+j+2):
            for k,x in ((j,v+1),(j+1,v),(j+1,v+1)):
                if k>n or not ((j,v) in new or (k,x) in new):
                    continue
                dp = diff(new.get((k,x),old[k,x]),new.get((j,v),old[j,v]))
                assert dot(dp,dp)>1,(t,j,v,k,x,dot(dp,dp)-1)
                stats['horizontal' if k==j else 'straight' if x==v else 'turn']+=1


if __name__ == '__main__':
    for i in range(240):
        trial(i)
    print(dict(stats))
