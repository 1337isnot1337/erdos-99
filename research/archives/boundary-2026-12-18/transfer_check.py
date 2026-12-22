"""Test local frames of TRANSFER.md against a triangular top with one vacancy.
The ramp can be extremely long. Sample adjacent parameter values at each parity.
This exercises the signs of the displacements and the special seam steps.
"""
from decimal import Decimal as D, getcontext

getcontext().prec = 125
a = D(3).sqrt()/2


def trial(m, offset):
    u = D(offset)
    b = D('0.5')-u
    h = (1-u*u).sqrt()
    H = h-a
    gamma = H/10
    eps = (gamma/(40*m))**2
    end = b-eps

    def reserve(s):
        return h-(1-(D('0.5')-s)**2).sqrt()

    step = (reserve(end)/(1000*m))**2
    n = int(end/step)+1
    step = end/n
    left = -n-m-4

    def site(j, i):
        x, y = (D(i)-u-D(j-1)/2, h+(j-1)*a) if j else (D(i), D(0))
        if j > m or i > 0 or i < left+max(j-1, 0):
            return x, y, False
        if i == 0:
            if j:
                return x-b, y-H+gamma*j/m, True
            return x, gamma/(2*m), True
        s = max(D(0), end+(i+1)*step)
        R = reserve(s)
        if not j:
            return x+b-s, y+(1+i%2)*R/10, True
        beta = D('0.5')-D(2*j-i%2)/(10*m)
        return x-s, y-H+(1-beta)*R, True

    samples = [left, -1] + [-(n*p//12)-1 for p in range(13)]
    low = D(100)
    tests = 0
    for i in {k+z for k in samples for z in range(-2,m+4)}:
        for j in range(m+1):
            x, y, moved = site(j,i)
            if not moved:
                continue
            assert y > 0
            for jj in range(max(0,j-1),j+2):
                for ii in range(i-2,i+3):
                    if (i,j) == (ii,jj) or (ii,jj) == (0,m+1):
                        continue
                    X,Y,_ = site(jj,ii)
                    excess = (x-X)**2+(y-Y)**2-1
                    assert excess>0, (m,u,i,j,ii,jj,excess)
                    low = min(low,excess)
                    tests += 1
    print(m, u, 'steps', f'{n:.2e}', 'pairs', tests, 'min sampled excess', f'{low:.3e}')


if __name__ == '__main__':
    for m in [1,2,4,9]:
        for s in ['0','.08','.35','.49']:
            trial(m,s)


def tail_test(r, m, offset):
    """Test the final columns with r complete layers under the shifted row."""
    u = D(offset)
    h = (1-u*u).sqrt()
    H = h-a
    b = D('0.5')-u
    gamma = H/10
    c = 1/(2*a)
    dev = {(j,0): (D(0), gamma*(j if j else D('.5'))/m) for j in range(m+1)}
    rho = (gamma/(50*m*r))**2
    for i in range(-1,-r-1,-1):
        s = rho**3
        reserve = (2*u*s+s*s)/(h+(1-(u+s)**2).sqrt())
        for j in range(1,m+1):
            dev[j,i] = (s,reserve*j/(2*m))
        for j in range(i+1,1):
            dev[j,i] = ((1-j)*rho,c*(1-j)*rho)
        dev[i,i] = (D(0),s)
        rho = (s/(50*m*r))**2
    def val(j,i):
        if (j,i) in dev:
            return dev[j,i]
        if j == m+1 or (i>0 and j>0):
            return b,H
        return D(0),D(0)
    pairs = 0
    for (j,i),(t,v) in dev.items():
        for dj,di in [(0,1),(1,0),(1,1),(0,-1),(-1,0),(-1,-1)]:
            z = j+dj,i+di
            if z[0]<-r or z == (m+1,0):
                continue
            T,V = val(*z)
            x,y = D(di)-D(dj)/2,a*dj
            gain = 2*(x*(T-t)+y*(V-v))+(T-t)**2+(V-v)**2
            assert gain>0,(j,i,z,gain)
            pairs += 1
    print("end columns",r,m,offset,pairs,"nearest-neighbour comparisons")


def amplification(n, offset):
    u = D(offset)
    d = ((1-u*u).sqrt()-a)/20
    t = d**2/10
    f = t**2/10
    def shift(i,j):
        if j>=n or i<0 or i>3*n-j:
            return D(0),D(0)
        if i<n-j or i>2*n:
            return D(0),-d
        if i<=n:
            return -a*t,-t/2
        if i<2*n-j:
            return D(0),f
        return a*t,-t/2
    cnt=0
    for j in range(n):
        for i in range(3*n-j+1):
            x,y=shift(i,j)
            for di,dj in [(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]:
                if j+dj<0:
                    continue
                X,Y=shift(i+di,j+dj)
                if (X,Y)==(x,y):
                    continue
                dx,dy=D(di)+D(dj)/2,a*dj
                assert 2*(dx*(X-x)+dy*(Y-y))+(X-x)**2+(Y-y)**2>0
                cnt+=1
    return cnt


if __name__ == '__main__':
    total=0
    for off in ['0','.3','.49']:
        for n in range(3,19):
            total+=amplification(n,off)
    print("amplification interface checks",total)
    getcontext().prec=2000
    for r,m,u in [(1,1,'0'),(2,6,'.25'),(3,4,'.49'),(3,6,'0')]:
        tail_test(r,m,u)
