"""Test the projection and colour rule against finite unit contacts."""

import math
import random


def test():
    rng = random.Random(9917)
    n = 0
    for k in range(3, 302):
        levels = [1+i%2 for i in range(k)]
        if k%2:
            levels[-1] = 3
        for i in range(k):
            assert levels[i-1] != levels[i]
    for eps in (.02, .005, .001):
        # Projection onto a circular core, including points on both sides.
        def expand(z):
            return z*(1+eps*max(0., 1-17/abs(z))) if z else z

        for _ in range(3000):
            u, v = (complex(rng.uniform(-24,24), rng.uniform(-24,24))
                    for _ in range(2))
            assert abs(expand(u)-expand(v)) >= abs(u-v)-1e-12
            n += 1
        for e in (eps, eps/10):
            # For very small horizontal gaps compare the surplus itself.
            for j in range(7):
                for l in range(7):
                    for index in range(101):
                        h = index/100.
                        if h == 0 and j == l:
                            continue
                        if h > 0 and e >= h*h/2:
                            continue
                        gain = e*h + (j-l)*e*e/8
                        assert 2*h*gain + gain*gain > 0
                        n += 1
    return n


if __name__ == '__main__':
    print(test(), "projection and contact comparisons")
