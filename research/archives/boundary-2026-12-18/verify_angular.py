"""Integer verification of the angular estimate. Standard library only."""
from math import isqrt
from pathlib import Path

B = 10**22
D = 10**15
W = 10**13
J = 270
CUT = 1024
EPS = 10**7


def ceildiv(a, b):
    return -(-a // b)


def cheb(num, den, end):
    """T_n(num/den) times B, with error at most n(n+1)/2 in these units."""
    assert abs(num) <= den
    v = [B, B*num//den]
    for i in range(2, end+1):
        v.append((2*num*v[-1])//den - v[-2])
    return v


def modes(p, q):
    return [6*j+s for j in range(p, q) for s in (-1, 1)]


def low_test():
    freq = [n for n in modes(1, J//3+1) if n < 2*J]
    data = Path(__file__).with_name("angular-coefficients.txt").read_text().splitlines()
    totals = dict.fromkeys(freq, 0)
    weight = cost = 0
    for line in data:
        c, v, w = map(int, line.split())
        assert 81*D <= 100*c < 100*D and abs(v) <= D
        a = D//2 - c
        cs = cheb(c, D, 2*J)
        xs = cheb(a, D, 2*J)
        ts = cheb(v, D, 2*J)
        weight += abs(w)
        # Upper bound on 4 D^2 times the pentagon area excess.
        area = (4*(D//2+c)*(isqrt(D*D-a*a)+1) + 4*c*(isqrt(D*D-c*c)+1)
                - 3*D*isqrt(3*D*D))
        assert area > 0
        cost += abs(w)*area
        for n in freq:
            totals[n] += w*(B-2*cs[n]-2*xs[n])*ts[n]
    for n in freq:
        err = weight*10*(n+1)**2*B
        assert EPS*(abs(totals[n]-W*B*B)+err) <= W*B*B
    return ceildiv(cost*10**7, 4*D*D*W)


def high_test():
    # Window is the normalized autocorrelation of the triangular sequence.
    window = [J-abs(j) for j in range(-J, J+1)]
    sq = sum(x*x for x in window)
    corr = [sum(x*y for x, y in zip(window, window[i:])) for i in range(2*J)]
    cost, p = 0, 1
    while p < CUT:
        den = 18*p*p
        cs = cheb(den-1, den, 12*p)
        xs = cheb(1-den//2, den, 12*p)
        s = 0
        for n in modes(p, 2*p):
            lo = B-2*cs[n]-2*xs[n]-2*n*(n+1)
            assert lo > 0
            # Upper bound for squared coefficient in units of 10^(-20).
            r = sq - (corr[n] if n < 2*J else 0)
            s += ceildiv(10**20 * ((r*EPS+sq)*B)**2, (sq*EPS*lo)**2)
        cost += ceildiv(17*(isqrt(2*s)+1), 50*p*1000)
        p *= 2
    assert p == CUT == 32**2
    # Sum geometric series. Bound 2+sqrt(2) by 3.415.
    tail = ceildiv(17*3415*10**7, 50*32*1000)
    return cost, tail


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    low = low_test()
    high, tail = high_test()
    print("Bounds with denominator 10000000")
    print("low", low, "finite residual", high, "tail", tail, "sum", low+high+tail)
    assert (low+high+tail)*3 < 10**7
