"""Exact finite controls for RESONANCE.md. No geometry of a packing is assumed."""

from fractions import Fraction as Q
from math import gcd, isqrt


def rational_sqrt(z):
    """Return the nonnegative rational square root, or None."""
    a, b = isqrt(z.numerator), isqrt(z.denominator)
    return Q(a, b) if a * a == z.numerator and b * b == z.denominator else None


def integral_in_extension(c, r, square):
    """Decide if c + r * sqrt(square) is an integer, with rational input."""
    if not r:
        return c.denominator == 1
    root = rational_sqrt(square)
    return root is not None and (c + r * root).denominator == 1


def dot(row, column, square):
    """Use pairs (c, r) for c + r * s where s squared is square."""
    real, radical = 0, 0
    for (u, v), (w, t) in zip(row, column, strict=True):
        real += u * w + v * t * square
        radical += u * t + v * w
    return real, radical


def check(x):
    square = (1 - x * x) / 3
    # M with the second row divided by sqrt(3).
    matrix = (((x, 0), (x / 2, Q(-3, 2))), ((0, 1), (x / 2, Q(1, 2))))
    alpha = ((x, 1), (0, -2))
    assert dot(matrix[0], alpha, square) == (1, 0)
    assert dot(matrix[1], alpha, square) == (0, 0)
    if rational_sqrt(square) is not None:
        root = rational_sqrt(square)
        period = (x + root).denominator * (2 * root).denominator
        assert (period * (x + root)).denominator == 1
        assert (period * (-2 * root)).denominator == 1
        return None
    step = x.denominator // gcd(2, x.denominator)
    for b in range(1, step + 1):
        assert integral_in_extension(2 * b * x, 0, square) == (b == step)
    for a in range(-12, 13):
        for b in range(-8, 9):
            observed = integral_in_extension(*dot(((a, 0), (b, 0)), alpha, square), square)
            assert observed == (a == 2 * b and b % step == 0), (x, a, b)
    return step


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    cases = {Q(p, q) for q in range(1, 41) for p in range(-q, q + 1) if 2 * abs(p) <= q}
    results = {x: check(x) for x in sorted(cases)}
    assert results[Q(1, 3)] == 3 and results[Q(-1, 3)] == 3
    assert results[Q(1, 4)] == 2 and results[Q(0)] == 1
    assert results[Q(1, 2)] is None and results[Q(-1, 2)] is None
    periodic = sum(m is None for m in results.values())
    print(f"{len(cases)} directions, {periodic} periodic, "
          f"{(len(cases) - periodic) * 25 * 17} character tests")


if __name__ == "__main__":
    main()
