"""Sample contact continuations, and check Kuperberg interfaces in exact Q(sqrt(3))."""
from cmath import rect
from math import pi
from fractions import Fraction as F


def vec(t):
    return rect(1, t*pi/180)


def extreme(t):
    return t % 180 <= 60 or t % 180 >= 120


def paths():
    right = middle = pairs = 0
    for t in range(61):
        A, B, C = vec(t), vec(t+60), vec(t+120)
        assert abs(A+C-B) < 1e-12
        for p, q in ((A, C), (C, A)):
            assert abs(B/2 - ((p+B)/2-p/2)) < 1e-12
            assert B.imag/2 > 0.432
            for j in range(1, 600):
                angle = t + j/10 + (60 if p == A else 0)
                d = vec(angle)
                assert d.imag > 0 and min(abs(d+p), abs(d-p)) > 1
                right += 1
        if t in (0, 60):
            continue
        for beta in range(61, 120):
            poss = [j for j in range(beta-119, beta-60) if j%60 == t]
            if beta == t+60:
                assert not poss
                continue
            assert len(poss) == 1
            k, = poss
            assert extreme(k) and (beta-t-60)*vec(k).imag > 0
            middle += 1
    choices = [0, *range(60, 121), 180, *range(240, 301)]
    for i in choices:
        for j in choices:
            if 60 <= (j-i)%360 < 120:
                assert all((d-i)%360 >= (j-i)%360 or d == i for d in (0, 180))
                pairs += 1
    return right, middle, pairs


def five(n):
    def region(i, j):
        if j >= n or i < 0 or i > 3*n-j:
            return 'O'
        if i < n-j:
            return 'A'
        if i <= n:
            return 'B'
        if i < 2*n-j:
            return 'C'
        if i <= 2*n:
            return 'D'
        return 'E'

    edges = set()
    num = 0
    for j in range(n+1):
        for i in range(-1, 3*n+2):
            s = region(i, j)
            for dx, dy in ((1, 0), (0, 1), (-1, 1)):
                r = region(i+dx, j+dy)
                if s != r:
                    edges.add((s, r, dx, dy))
                    num += 1
    for m in (20, 101, 1000, 10**10):
        d = F(1, m)
        t, f = d*d/10, d**4/1000
        # Horizontal translation in units of sqrt(3)/2.
        move = dict(A=(0, -d), B=(-t, -t/2), C=(0, f),
                    D=(t, -t/2), E=(0, -d), O=(0, 0))
        for s, r, dx, dy in edges:
            h = move[r][0] - move[s][0]
            k = move[r][1] - move[s][1]
            rat = F(3, 4)*h*h + k*k
            irr = (2*dx+dy)*h + 2*dy*k
            assert rat > 0 and (irr >= 0 or rat*rat > F(3, 4)*irr*irr)
    return num


print('extreme, middle, cyclic:', *paths())
print('tile interface edges per parameter:', sum(five(n) for n in range(3, 64)))
