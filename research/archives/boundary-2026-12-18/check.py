"""Numerical checks of the curvature examples in the research note.
Use only the Python standard library. These checks do not certify optimality.
"""
from math import cos, hypot, pi, sin, sqrt

A = sqrt(3) / 2


def sharpness(k, b):
    # Large examples consist of repetitions of one of two possible gap lengths.
    # Working in side frames avoids the subtraction of coordinates of order k.
    h = 2 * pi / k
    m0 = (4 * b * b / A / h) ** (1 / 3)
    nmarks = round(k / m0)
    m, nlong = divmod(k, nmarks)
    rho = h ** .2
    c, s = cos(h / 2), sin(h / 2)
    height = (1 + rho) * sqrt(A * h * (m + (nlong > 0)))
    gain = 0
    row_min = float("inf")
    closest_block = float("inf")
    tolerance = 0
    for m1, mult in ((m, nmarks - nlong), (m + 1, nlong)):
        if not mult:
            continue
        row = [(0, height)]
        for j in range(1, m1):
            t = (A + rho) * h * (j - m1 / 2)
            d = sqrt((1 + h**2)**2 - (.5 - abs(t))**2) - A
            row.append((t, d))
        row.append((0, height))
        for (t0, d0), (t, d) in zip(row, row[1:]):
            u = c * (1 + t - t0) - s * (2*A + d0 + d)
            v = c * (d - d0) + s * (t0 + t)
            g = hypot(u, v) - 1
            row_min = min(row_min, g)
            gain += mult * g
            # Before reflecting the common vertex, the adjoining side
            # frames make opposite half angles with its tangent.
            ll = hypot(c * (t0 - .5) + s * (A + d0),
                       c * (A + d0) - s * (t0 - .5) - 2*s)
            rr = hypot(c * (t + .5) - s * (A + d),
                       c * (A + d) + s * (t + .5) - 2*s)
            closest_block = min(closest_block, 1 - min(ll, rr))
            assert min(ll, rr) < 1
            assert g > 0
            if b == A:
                tolerance += mult * (hypot(.5 + abs(t), A + d) - 1) / A
            else:
                tolerance += mult * d
    sharp = (27 * A * A / (16*b)) ** (1 / 3)
    return (m, height**2 * nmarks / (2*pi*A + gain),
            tolerance/(k * h**(2/3)*sharp), row_min, closest_block)


def flat_model():
    points = [(j*4+x, y) for j in (-1, 0, 1)
              for x, y in [(-.5, A), (1, 1), (2, 1), (.15, 1.65), (2.85, 1.65)]]
    points += [(j, 0) for j in range(-7, 10)]
    assert all(hypot(x-X, y-Y) >= 1 - 1e-14
               for i, (x, y) in enumerate(points) for X, Y in points[:i])
    assert 1.65 < 2*A


if __name__ == '__main__':
    flat_model()
    print("cost k short-gap balance-ratio sharp-ratio min-gap min-blocking-depth")
    for b in (2*A, A):
        for k in (1001, 10001, 100001, 1000001, 10000001):
            out = sharpness(k, b)
            print('H' if b == 2*A else 'F/a', k, out[0],
                  *(f'{x:.7g}' for x in out[1:]))
