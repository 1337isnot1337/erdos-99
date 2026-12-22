"""Finite, high-precision diagnostics for the changes of height in ROW.md.
The tested configuration is a local curved patch, without any optimality claim.
"""
from decimal import Decimal as D, getcontext

getcontext().prec = 55
a = D(3).sqrt() / 2
p, r = (2*a).sqrt(), (4*a).sqrt()
L, R = 0, 220
patch = {1: range(1, R+1), 2: range(0, R+1)}


def base(j, i):
    if j == 0:
        return D(0)
    if j == 1:
        return p*(i % 2)
    if j == 2:
        return p + r*(i % 2)
    return p + r + (6*a).sqrt()*(i % 2)


def sign(i):
    return int(10 <= i < 110) - int(110 <= i < 210)


def choose():
    H, U = {}, {}
    for j, I in patch.items():
        for i in I:
            h = base(j, i)
            if h == p:
                h += D('0.5')*max(sign(i+k) for k in range(j))
            H[j, i] = D('0.999')*h + D('0.001')*(D('1.5') if j == 1 else D('2.15'))
        def b(i):
            return H.get((j, i), base(j, i))
        steps = range(I.start-1, I.stop)
        costs = [j*a-(b(i+1)-b(i))**2/2 for i in steps]
        gain = -sum(costs)
        print('row', j, 'gain', round(gain, 6))
        assert gain > 0
        t = D(0)
        for i, c in zip(steps, costs):
            t += c + gain/len(steps)
            if i+1 in I:
                U[j, i+1] = t
        assert abs(t) < D('1e-45')
    return H, U


def test(q, H, U):
    d = q*q
    # Angle step d. Truncating these series affects fewer digits than displayed.
    s = d - d**3/6 + d**5/120 - d**7/5040
    c = 1 - d*d/2 + d**4/24 - d**6/720 + d**8/40320
    def point(j, i):
        # The unchanged patch has small positive margins.
        h = H.get((j, i), base(j, i)*(1+20*q) + ((20*j-D('19.8'))*q if j else 0))
        return D(j)/2 + d*U.get((j, i), 0), j*a + q*h

    def gap(j, i, k, offset):
        x, y = point(j, i)
        u, v = point(k, i+offset)
        if offset:
            u, v = 1+c*u-s*v, s*u+c*v
        return (x-u)**2 + (y-v)**2 - 1

    lateral = min(gap(j, i, j, 1) for j, I in patch.items()
                  for i in range(I.start-1, I.stop))
    diagonal = min(gap(j, i, j-1, e) for j in range(1, 4)
                   for i in range(-1, R+1) for e in (0, 1)
                   if i in patch.get(j, ()) or i + e in patch.get(j-1, ()))
    # The reflected vertex at index i is (1-c,s) in frame i.
    i = 87
    x, y = point(1, i)
    u, v = point(1, i-1)
    reflected = min((x-1+c)**2+(y-s)**2-1, (u-c)**2+(v-s)**2-1)
    assert lateral > 0 and diagonal > 0
    assert (reflected > 0) == bool(H)
    return tuple(float('%.5g' % m) for m in (lateral/d, diagonal/d, reflected/d))


if __name__ == '__main__':
    H, U = choose()
    for power in (6, 8, 10):
        q = D(10)**(-power)
        print('q', q, 'old', test(q, {}, {}), 'new', test(q, H, U))
