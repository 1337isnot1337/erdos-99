"""Degree-six strip identities and first-level interface checks for SIX.md."""
from random import Random


def sub(x, y):
    return x[0] - y[0], x[1] - y[1]


def area(p, q, r):
    x, y = sub(q, p)
    z, t = sub(r, p)
    return x*t - y*z


def strips(rng):
    # Physical coordinate units 1/(2Q) horizontally, a/Q vertically.
    tries = faces = counts = 0
    q = 5000
    for _ in range(230):
        n = rng.randint(2, 26)
        m = rng.randint(3, 35)
        level = shift = extra = 0
        x, y = [0], [[0] * n]
        for j in range(1, m+1):
            dx = rng.randint(-6, 6)
            shift += dx
            level += extra + abs(dx) + rng.randrange(3)
            extra = rng.randint(0, 8) if j < m else 0
            x.append(shift)
            y.append([level + rng.randint(0, extra) for _ in range(n)])

        def p(i, j):
            return (2*i+j)*q + x[j], j*q + y[j][i % n]

        excess = 0
        for j in range(m):
            for i in range(n):
                a, b, c, d = p(i, j), p(i+1, j), p(i, j+1), p(i+1, j+1)
                for u, v in ((a, b), (a, c), (b, c), (b, d), (c, d)):
                    z, w = sub(v, u)
                    assert z*z + 3*w*w >= 4*q*q
                for tri in ((a, b, c), (b, d, c)):
                    det = area(*tri)
                    assert det >= 2*q*q
                    excess += det - 2*q*q
                    faces += 1
        # 2 * area excess over the developed strip.
        assert excess == 2 * (2*n*q) * level
        tries += 1

        # Test overcounting at half-integer cuts, including large errors.
        for _ in range(70):
            j = rng.randrange(3*m)
            beta = rng.randrange(20*q)
            residual = rng.randrange(-min(j*q + beta, 7*q), 7*q)
            height = j*q + beta + residual
            hits = sum(height < beta + k*q - q//2 and k <= j for k in range(m, 2*m+1))
            assert hits*q <= 2*abs(residual)
            counts += 1
    return tries, faces, counts


def interfaces():
    # Horizontal motion is a multiple of sqrt(3). Vertical motion is rational.
    # Compare exact squared-length differences A+B*sqrt(3) in common units.
    total = 0
    for den in (100, 501, 10**5, 10**12):
        # d=1/den, t=d^2/10, f=t^2/10, common denominator Q
        q = 1000 * den**4
        d, t = q//den, q//(10*den*den)
        f = 1
        for n in (3, 5, 8, 21, 40):
            def shift(i, j):
                if j >= n or i < 0 or i > 3*n-j:
                    return 0, 0
                if i < n-j or i > 2*n:
                    return 0, -d
                if i <= n:
                    return -t//2, -t//2
                if i < 2*n-j:
                    return 0, f
                return t//2, -t//2

            for j in range(n):
                for i in range(3*n-j+1):
                    for l, k in ((1, 0), (-1, 0), (0, 1), (-1, 1), (0, -1), (1, -1)):
                        if j + k < 0:
                            continue
                        x, y = sub(shift(i+l, j+k), shift(i, j))
                        if x or y:
                            A, B = 3*x*x + y*y, q*((2*l+k)*x + k*y)
                            assert B >= 0 or A*A > 3*B*B
                            total += 1
    return total


if __name__ == "__main__":
    print("strips, triangles, counts", strips(Random(99)))
    print("exact interfaces", interfaces())
