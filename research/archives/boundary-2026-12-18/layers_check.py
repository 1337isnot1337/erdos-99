"""Numerical diagnostics for the regular strip in LAYERS.md.
Check the finite binary identities exactly and curved local pairs with Decimal.
Each complete period has the same heights. Its offsets drift linearly.
"""
from decimal import Decimal as D, getcontext

getcontext().prec = 62
pi = D("3.14159265358979323846264338327950288419716939937510582097494459")
a = D(3).sqrt() / 2


def pattern(m):
    period = m*(m+3)//2
    rows = [[0]*period for _ in range(m+1)]
    start = 0
    for l in range(1, m+1):
        right = start + m-l
        for j in range(l, m+1):
            for p in range(right-(j-l), right+1):
                assert rows[j][p] == 0
                rows[j][p] = 1
        start = right + 2
    assert start == period
    for j in range(1, m+1):
        x, y = rows[j-1:j+1]
        assert sum((u-v)**2 for u, v in zip(y, y[1:]+y[:1])) == 2*j
        for i in range(period):
            assert y[i] >= max(x[i], x[(i+1) % period])
        assert sum(y) == j*(j+1)//2
        assert sum(y[i]*y[i-1] for i in range(period)) == sum(x)
    assert all(rows[m][i] + rows[m][i-1] >= 1 for i in range(period))
    return rows


def example(m, k):
    rows = pattern(m)
    period = len(rows[0])
    P, tail = divmod(k, period)
    delta = 2*pi/k
    q = delta.sqrt()
    s = q.sqrt()
    L = (a*period).sqrt() + s
    c = 1 - delta**2/2 + delta**4/24 - delta**6/720
    sn = delta - delta**3/6 + delta**5/120 - delta**7/5040
    offsets = []
    for j, y in enumerate(rows):
        xi = P*j*L**2/k - j*a
        if j:
            assert xi > 0
        v = [D(0)]
        for i in range(period):
            diff = y[(i+1) % period]-y[i]
            v.append(v[-1] + delta*(j*a - (L*diff)**2/2 + xi))
        assert abs(P*v[-1] + tail*delta*(j*a+xi)) < D('1e-54')
        offsets.append(v)

    def coord(j, index, shift):
        b, i = divmod(index % k, period)
        v = offsets[j]
        if b < P:
            t = b*v[-1] + v[i]
            bit = rows[j][i]
        else:
            t = P*v[-1] + i*delta*P*j*L**2/k
            # A last-low to first-high step moves to the far end of the tail.
            t += delta*(L*rows[j][0])**2/2
            bit = 0
        x, y = D(j)/2+t, j*a+q*(j*s + L*bit)
        if shift:
            return 1+c*x-sn*y, sn*x+c*y
        return x, y

    # The first two and last two periods include the wrap and any short tail.
    # This is a numerical sample at each k, not an interval certificate.
    best = [D(1000), D(1000)]
    for i in [*range(2*period), *range((P-2)*period, k)]:
        for j in range(1, m+1):
            x, y = coord(j, i, False)
            for r, shift in ((j, 1), (j-1, 0), (j-1, 1)):
                u, v = coord(r, i+shift, shift)
                g = (u-x)**2+(v-y)**2-1
                assert g > 0, (m, k, i, j, r, shift, g)
                d = int(j != r)
                best[d] = min(best[d], g/(s*(q if d else delta)))
    return tail, [round(float(v), 7) for v in best]


if __name__ == "__main__":
    for m in range(1, 49):
        pattern(m)
    print("binary identities passed for m=1 through 48")
    for m in (1, 2, 3, 6, 12):
        T = m*(m+3)//2
        for k in (T*10**16, T*10**16+T-1, 10**24+1):
            tail, low = example(m, k)
            print("m", m, "k", k, "tail", tail, "min sampled scaled squared excess", low)
