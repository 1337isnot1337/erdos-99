"""Finite diagnostics for the disk and holomorphic estimates in SCALES.md."""
from fractions import Fraction as F
from math import cos, sin, pi
from random import Random


def disks():
    # Place the shared quarter disk on the vertical line of centres.
    r = F(1)
    for _ in range(120):
        s = F(5, 4) * r
        center = 2 * r + r / 4
        for radius in (r, s):
            assert abs(center - 2*radius) + r/4 <= radius/2
        r = s
    assert F(2) + F(1, 2) <= F(6) / 2


def symbols():
    # Wirtinger symbols have common factor i/2.
    cnt = 0
    for a in range(-55, 56):
        for b in range(-55, 56):
            if a or b:
                x, y, den = a*a - b*b, -2*a*b, a*a + b*b
                assert x*x + y*y == den*den
                assert a*x - b*y == a*den and a*y + b*x == -b*den
                cnt += 1
    return cnt


def imaginary():
    # Angular trapezoidal rule on degrees below the Nyquist frequency.
    rng = Random(20261218)
    cnt = 0
    for degree in range(1, 29):
        m = 2 * degree + 1
        z = [complex(cos(2*pi*i/m), sin(2*pi*i/m)) for i in range(m)]
        for _ in range(36):
            coeff = [rng.randint(-8, 8)] + [complex(rng.randint(-8, 8), rng.randint(-8, 8))
                                            for k in range(degree)]
            t = rng.random() / 2
            values = [sum(c*(t*x)**j for j, c in enumerate(coeff)) for x in z]
            err = sum(v.real**2 - v.imag**2 for v in values) - m * coeff[0]**2
            assert abs(err) < 1.e-9
            cnt += 1
    return cnt


if __name__ == "__main__":
    disks()
    print("scale overlaps", 120, "symbols", symbols(), "angular norm tests", imaginary())
