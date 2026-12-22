"""Endpoint identities, terminal height and early price removal for ARC.md."""
from random import Random

rng = Random(991223)
profiles = boundaries = prices = 0
for _ in range(5000):
    n = rng.randrange(6, 48)
    a, b = rng.sample(range(2, n), 2)
    d = 12
    small = rng.randint(1, 5)
    steps = [0, 0]+[rng.randint(-30, 30) for _ in range(2, n+1)]
    steps[a] = 70
    steps[b] = -60
    u = [sum(steps[:j+1]) for j in range(n+1)]
    V = [sum(abs(x) for x in steps[:j+1]) for j in range(n+1)]
    B = max(a, b)
    for k in (0, 10, rng.randint(1, 9)):
        f = [10*u[j]+(10-k)*d*(j < a)-k*d*(j < b)+small*(5-k)
             for j in range(n)]+[10*u[n]]
        W = 0
        for j in range(n):
            if k == 0:
                assert W-f[j] == 10*(V[j]-u[j]-d)-5*small
                boundaries += 1
            if k == 10:
                assert W+f[j] == 10*(V[j]+u[j]-d)-5*small
                boundaries += 1
            if j >= B:
                assert W == 10*(V[j]-d)
            h = f[j+1]-f[j]
            if B <= j < n-1:
                assert h == 10*steps[j+1]
                prices += 1
            W += abs(h)
        assert W <= 10*V[n]-10*d+5*small
        profiles += 1
print("profiles, boundaries and unchanged late prices", profiles, boundaries, prices)
