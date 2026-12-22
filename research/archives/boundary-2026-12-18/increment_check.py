"""Sample the displacement choice, the end columns and the strip comparison."""

from math import atan, ceil, cos, pi, sin, sqrt
from random import Random


def test():
    rng = Random(99)
    n = skip = copies = 0
    for p in (0.009, 0.004, 0.001):
        # Find a small projection by the 1D version of pigeonholing
        # (the proof uses a larger 2D array).
        for trial in range(640):
            theta = (trial + (0.0 if trial == 0 else 0.5)) * pi / (3 * 640)
            e = complex(cos(theta), sin(theta))
            f = e * complex(.5, sqrt(.75))
            m = ceil(1/p)
            u = min((j*e - round(j*e.imag/f.imag)*f for j in range(1, m+1)),
                    key=lambda z:abs(z.imag))
            assert 0 < abs(u) < 5/p and abs(u.imag) <= p
            ratio = 0.01*p**2
            angle = rng.uniform(-ratio, ratio)
            if abs(u.imag) <= ratio*abs(u) and trial % 2 == 0:
                angle = -atan(u.imag/u.real)
            v = u * complex(cos(angle), sin(angle))
            assert abs(v.imag) <= 2*p
            if abs(v.imag) < p*ratio*abs(u):
                skip += 1
                continue
            for s in (.01, .865, 3.5, 10):
                w = round(-(s+5*p)/v.imag)*v
                assert -s-6*p <= w.imag <= -s-4*p
                assert abs(w) <= (s+1)/(p*ratio)
                t = w + 1j*p
                W = 2*(abs(w)+s+20)
                left, right = W+t.real-4, W-t.real-4
                assert min(left,right) >= 2
                assert abs(left+right-2*W+8) <= W*1e-12
                z = complex(cos(angle), sin(angle))
                if s > 20*p:
                    out = round((s-5*p)/v.imag)*v
                    assert s-6*p <= out.imag <= s-4*p
                    for j in range(6):
                        source = -(s-7*p)*j/5
                        y = source + out.imag
                        assert y >= p - 1e-12
                        assert abs(out) >= 1-1e-12
                        assert abs(out+1j*p) > 1
                        copies += 1
                # Take unit or longer near-lattice vectors after moving by w.
                for j in range(6):
                    c = e*z * complex(cos(pi*j/3), sin(pi*j/3))
                    c += complex(rng.uniform(-1,1), rng.uniform(-1,1))*p*p/5
                    if c.imag >= p:
                        assert abs(c+1j*p)>1
                        n += 1
    return n, skip, copies


if __name__ == "__main__":
    n, skip, copies = test()
    print(n, "sampled lower-strip comparisons,", skip, "excluded directions,", copies, "outward copies")
