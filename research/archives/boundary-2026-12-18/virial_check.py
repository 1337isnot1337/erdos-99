"""Arithmetic diagnostics for VIRIAL.md. No test substitutes for compactness or Korn."""
from itertools import product
from random import Random


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def dot(a, b):
    # Coordinates represent (sqrt(3)*x, y) with one common denominator.
    return 3 * a[0] * b[0] + a[1] * b[1]


def norm(a):
    return dot(a, a)


def pos(x):
    return max(0, x)


def cones():
    count = 0
    for a, c in product(range(-23, 24), repeat=2):
        for crossing, weights in product(((0,), (1,), (0, 1)), product(range(4), repeat=3)):
            if not all(weights[i] or weights[2] for i in crossing):
                continue
            z = a, c, a + c
            p = sum(pos(z[i]) for i in crossing)
            paid = sum(weights[i] * pos(z[i]) for i in (*crossing, 2))
            assert p <= 2 * paid + pos(-a) + pos(-c)
            count += 1
    return count


def rays(rng):
    # A finite periodic strip with random horizontal shifts by layer.
    count = 0
    for _ in range(300):
        height = rng.randrange(7, 110)
        l = 10000
        ideal = [(l, l), (-l, l), (0, 2 * l)]
        # Displacement to the ideal site. Top two layers and beyond are exact.
        f = [(0, 0)] * (height + 2)
        for i in range(height - 1, -1, -1):
            t = rng.randrange(-45, 46)
            f[i] = f[i+1][0] + t, f[i+1][1] + 3 * abs(t) + rng.randrange(37)
        for d, step in zip(ideal, [1, 1, 2]):
            for j in range(step):
                initial = dot(d, f[j])
                excess = g = 0
                for i in range(j, height, step):
                    dv = sub(f[i+step], f[i])
                    actual = sub(d, dv)
                    assert norm(actual) >= 4 * l**2
                    assert pos(dot(d, f[i])) <= pos(initial) + g // 2
                    excess += norm(actual) - 4 * l**2
                    g += norm(dv)
                    count += 1
                assert excess == 2 * initial + g
                assert 2 * pos(-initial) <= g
    return count


def stress(rng):
    # Rhombi with dilated short diagonal and both sides exactly unit.
    # Use distinct constant tractions on each line of edges of a type.
    count = 0
    cuts = 0
    for k in range(90, 241):
        den = 2 * (k * k + 3)
        ideal = (den//2, den//2), (-den//2, den//2)
        a, b = k*k-3-2*k, k*k-3+6*k
        actual = (a, b), (-a, b)
        assert 2*b > den and 12*a*a > den**2
        delta = [sub(x, y) for x, y in zip(ideal, actual)]
        offset = (rng.randrange(-20000, 20001), rng.randrange(-20000, 20001))

        def value(p):
            return tuple(offset[i] + sum(p[t] * delta[t][i] for t in (0, 1)) for i in (0, 1))

        box = {(i, j) for i in range(22) for j in range(17)
               if 5 <= i+j <= 31 and (i < 16 or j > 5)}
        weights = [[rng.randrange(1, 8) for _ in range(25)] for _ in (0, 1)]
        outgoing = incoming = dissipation = 0
        for p in box:
            for t in (0, 1):
                e = actual[t]
                lam = weights[t][p[1-t]]
                q = (p[0] + (t == 0), p[1] + (t == 1))
                r = (p[0] - (t == 0), p[1] - (t == 1))
                if q in box:
                    dv = sub(value(q), value(p))
                    assert norm(e) == den**2 and -2 * dot(e, dv) == norm(dv)
                    dissipation += lam * norm(dv)
                    count += 1
                else:
                    outgoing += lam * dot(e, value(p))
                if r not in box:
                    incoming += lam * dot(e, value(p))
        # Test the upper/end correction as well as the inward sign.
        assert 2 * (incoming - outgoing) == dissipation > 0
        cuts += 1
    return count, cuts


if __name__ == "__main__":
    rng = Random(20261219)
    print("crossing comparisons", cones())
    print("ray edges", rays(rng))
    print("weighted contact edges and cuts", stress(rng))
