"""Integer tests of DEFICITS. Energies are doubled unless stated otherwise."""
import random
from fractions import Fraction


def energy(x):
    return sum((a-b)**2 for a, b in zip(x, x[1:]))


def check_row(y, H, p, C):
    N = len(y)-2
    d = [max(H-i*p-x, 0) for i, x in enumerate(y, -1)]
    e = [max(x+i*p-H, 0) for i, x in enumerate(y, -1)]
    base = [0]+[x+v for x, v in zip(y[1:], d[1:])]
    assert e[-1] <= C+p
    G = sum(d[i]*(d[i]-d[i-1]+e[i-1]+e[i+1]) for i in range(1,N+1))
    assert energy(y)-energy(base) == 2*G
    bound = sum(max(0, b*b-a*a+2*(C+p)*(b-a)) for a,b in zip(d,d[1:]))
    assert G <= bound
    return d, G


def trial(rng):
    p = rng.randrange(1, 10)
    H = rng.randrange(1,180)
    C = rng.randrange(0, 2*p+1)
    N = (H+p-1)//p
    rows = rng.randrange(1, 18)
    cost = [rng.randrange(9) for _ in range(rows)]
    U = max(Fraction(sum(cost[i:j]), j-i+1)
            for i in range(rows) for j in range(i+1, rows+1))
    a = [max(H-i*p,0) for i in range(N+1)]
    cap = [0]+[min(H,x+C) for x in a]
    y = [0]*(N+2)
    drows = []
    total = 0
    for w in cost:
        y = [0]+[rng.randint(max(y[i],y[i-1]-p),cap[i])
                 if rng.random() < .4 else max(y[i],y[i-1]-p)
                 for i in range(1,N+2)]
        d, G = check_row(y, H, p, C)
        drows.append(d)
        total += w*G
    assert total <= U*(sum(x*x for x in a)+2*(C+p)*sum(a))
    levels = set([rng.randrange(0,H) for _ in range(10)])
    for r in levels:
        t = {}
        for j,d in enumerate(drows):
            for i in range(1,N+1):
                if d[i-1] <= r < d[i]:
                    assert i not in t
                    t[i] = j
        assert all(i-1 not in t or t[i-1]+1 == j for i,j in t.items())
        assert sum(cost[j] for j in t.values()) <= U*sum(x>r for x in a)
    k = rng.randrange(1, 12)
    prev = [0]*(N+2)
    for j in range(k+1):
        row = [0]+[x if i%(k+1)<=j else 0 for i,x in enumerate(a)]
        assert all(row[i]>=max(prev[i],prev[i-1]-p) for i in range(1,N+2))
        if j<k:
            assert (energy(row)+4*H**2)*(k+1)>=2*sum(x*x for x in a)
        else:
            assert row == [0]+a
        prev = row
    return rows,len(levels),k+1


if __name__ == '__main__':
    rng = random.Random(991228)
    print('row identities, level counts, constructed rows',
          *map(sum,zip(*(trial(rng) for _ in range(4000)))))
