"""Finite diagnostics for PHASESTRIP.md. The compactness and measure arguments
are analytic and are not checked by these finite computations."""
from fractions import Fraction as Q
from random import Random
from math import cos, sin

gen = Random(419731)
# Common frequencies in three directions. Discrete symmetric means are
# positive and have exactly the central argument in the indicated range.
averages = integrations = 0
for n in [4, 8, 16, 32]:
    for t in range(-20, 21):
        def phase(x):
            return complex(cos(x), sin(x))
        alpha = t / 20
        a, b = phase(0.3), phase(-0.6)
        f = {k: a*phase(alpha*k/n) for k in range(-n, n+1)}
        g = {k: b*phase(alpha*k/n) for k in range(-n, n+1)}
        h = {k: a*b*phase(alpha*k/n) for k in range(-2*n, 2*n+1)}
        for field in [f, g]:
            for r in [n, n//2]:
                m = sum(field[k] for k in range(-r, r+1))/(2*r+1)
                assert abs(m) > .75
                assert abs(m/abs(m)-field[0]) < 1e-14
                averages += 1
        # Add perturbations to the product identity and check the error
        # in the discrete convolution derivative by summation by parts.
        for k in h:
            h[k] *= phase(gen.uniform(-0.025, 0.025))
        rho = {k: (1-k*k/(n*n))**2/n for k in range(-n,n+1)}
        for i in range(-n, n):
            dF = sum(rho[k]*(h[i+k+1]-h[i+k]) for k in range(-n,n+1))
            D = {k: rho.get(k-1,0)-rho[k] for k in rho}
            c = sum(D[k]*g[k] for k in rho)
            bound = sum(abs(D[k])*abs(f[i]*g[k]-h[i+k]) for k in rho)
            assert abs(dF-c*f[i]) <= bound + 1e-14
            integrations += 1

# A mass at an arbitrary point of a dyadic slab, averaged over all integer
# horizontal shifts. Count on projected intervals with both ends closed.
counts = 0
for j in range(1, 44):
    for trial in range(100):
        x, y = Q(gen.randrange(-100, 100), 17), (2**j)*Q(gen.randrange(1,64),8)
        s = Q(gen.randrange(-200,201),67)
        a = x-s*y
        W = Q(gen.randrange(0, 4*j+25), 3)
        total = 0
        for d in range(j+6):
            r = W+11*2**d
            n = (a+r).__floor__()-(a-r).__ceil__()+1
            assert 2*r-1 <= n <= 2*r+1
            total += Q(n,2**d)
            counts += 1
        assert total <= 2*(2*W+1)+22*(j+6)
print("mean checks", averages, "convolution checks",integrations,
      "projected counting tests",counts)
