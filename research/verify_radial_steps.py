"""Exact coefficient checks and an all-pairs example for absolute radial steps.

Run with python3 -I -B research/verify_radial_steps.py. No external input.
The geometric implications and degree bounds are in the accompanying note.
"""
from fractions import Fraction as Q
from itertools import combinations, product


def require(condition, label):
    if not condition:
        raise ValueError(label)


def triangular(k):
    return k * (k + 1) // 2


def radius_slack(x, y):
    length = x + 3
    return length * (length + 1) - 6 * (length - 1)


def separation(x, y):
    length = x + 1
    return Q(13, 5) * length * (length + 1) - Q(3, 2) * (2 * length + 1)


def path_radius(x, y):
    length = x + 1
    return Q(13, 10) * length * (length + 1) - Q(3, 2) * length - 1


def near_gain(x, y):
    rate, gap = Q(13, 5) + x, 1 + y
    return rate * gap**2 - Q(1, 16) * gap - Q(20, 21) * rate * gap**2


# Rows index ascending powers of x and columns ascending powers of y.
# Values at a full rectangular grid identify a polynomial of these degrees.
TABLES = (
    (radius_slack, ((0,), (1,), (1,))),
    (separation, ((Q(7, 10),), (Q(24, 5),), (Q(13, 5),))),
    (path_radius, ((Q(1, 10),), (Q(12, 5),), (Q(13, 10),))),
    (near_gain, ((Q(103, 1680), Q(311, 1680), Q(13, 105)),
                 (Q(1, 21), Q(2, 21), Q(1, 21)))),
)


def verify_table(form, rows):
    label = form.__name__
    m, n = (2, 3) if form is near_gain else (3, 1)
    require(len(rows) == m and all(len(row) == n for row in rows), label)
    for row in rows:
        for c in row:
            require(type(c) in (int, Q) and c >= 0, label)
    if form is not radius_slack:
        require(rows[0][0] > 0, label)
    for x, y in product(range(m), range(n)):
        value = sum(c * x**i * y**j for i, row in enumerate(rows)
                    for j, c in enumerate(row))
        require(value == form(x, y), label)


def check_tables():
    rejected = 0
    for form, rows in TABLES:
        verify_table(form, rows)
        for i, row in enumerate(rows):
            for j, c in enumerate(row):
                for delta in (Q(-1, 3), Q(1, 3)):
                    changed = [list(r) for r in rows]
                    changed[i][j] = c + delta
                    try:
                        verify_table(form, changed)
                    except ValueError as error:
                        require(str(error) == form.__name__, "unrelated failure")
                        rejected += 1
                    else:
                        raise ValueError("altered coefficient accepted")
    require(rejected == 30, "mutation count")
    return rejected


def check_identities():
    require([radius_slack(t - 3, 0) for t in (1, 2)] == [2, 0], "small lengths")
    # Bidegree at most (4,4) in the two depths.
    for i, j in product(range(5), repeat=2):
        gap = triangular(j) - triangular(i)
        defect = 4 * (gap**2 - triangular(j) - triangular(i))
        require(defect == ((j - i)**2 - 1) * ((i + j + 1)**2 - 1), "gap")
    # Old square (r-s)^2 + r*s*h, with h the squared unit-direction distance.
    # Degrees at most (3,3,2,2,1) after multiplying the identity by r*s.
    for r, s, u, v, h in product(range(1, 5), range(1, 5), range(3), range(3), range(2)):
        old = (r - s)**2 + r * s * h
        new = ((r - u) - (s - v))**2 + (r - u) * (s - v) * h
        residual = (r - s)**2 * (r * s - (r - u) * (s - v))
        residual += r * s * (2 * (r - s) * (v - u) + (v - u)**2)
        require(r * s * new == (r - u) * (s - v) * old + residual, "radial identity")
    require(Q(13, 10) - Q(1, 4) == Q(21, 20), "moved radius")
    require(3 * 15**2 > 25**2, "circle chord")


def dist2(x, y):
    return (x[0] - y[0])**2 + (x[1] - y[1])**2


def check_cover():
    """Two endpoint clusters, tied radii in either order, fixed central contact."""
    diameter, epsilon, rho, length = 39, Q(1, 2), Q(2, 5), 3
    rate = Q(13, 10) / rho
    require(rate * triangular(length) == diameter * epsilon, "budget equality")
    tip, half = Q(diameter, 2), Q(1, 2)
    x, r = Q(37, 2) - Q(1, 296), Q(37, 2) + Q(1, 296)
    points = [(tip, 0), (-tip, 0), (x, half), (x, -half),
              (-x, half), (-x, -half), (0, 1), (0, 0)]
    radii = [tip, tip, r, r, r, r, 1, 0]
    for point, radius in zip(points, radii):
        require(dist2(point, (0, 0)) == radius**2, "radius")
        require(radius <= (1 - rho) * diameter, "centre")
    pairs = list(combinations(range(len(points)), 2))
    old = {p: dist2(points[p[0]], points[p[1]]) for p in pairs}
    require(min(old.values()) == 1, "initial separation")
    require([p for p in pairs if old[p] >= diameter**2] == [(0, 1)]
            and old[0, 1] == diameter**2, "diameter cover")
    checked = 0
    for left, right in product(((2, 3), (3, 2)), ((4, 5), (5, 4))):
        order = (0, 1, *left, *right, 6, 7)
        depth = [1, 1, 0, 0, 0, 0, 0, 0]
        for a, b in combinations(order, 2):
            if depth[a] and dist2(points[a], points[b]) <= (1 + epsilon)**2:
                depth[b] = max(depth[b], depth[a] + 1)
        require([depth[i] for i in order] == [1, 1, 2, 3, 2, 3, 0, 0], "depths")
        moved = []
        for point, radius, k in zip(points, radii, depth):
            step = rate * triangular(k) / diameter
            factor = 1 - step / radius if k else 1
            moved.append(tuple(factor * a for a in point))
            require(dist2(point, moved[-1]) == step**2, "step")
        for i, j in pairs:
            new = dist2(moved[i], moved[j])
            if depth[i] or depth[j]:
                require(1 < new < diameter**2, "incident pair")
            else:
                require(new == old[i, j], "fixed pair")
            checked += 1
    require(checked == 112, "pair count")
    return checked


def main():
    check_identities()
    rejected = check_tables()
    count = check_cover()
    print(f"Exact identities passed. Rejected {rejected} coefficient mutations.")
    print(f"Checked {count} pair instances across four tie orders at equality.")


if __name__ == "__main__":
    main()
