"""Integer verification of the two-dimensional phase bound in PHASE.md."""
from collections import Counter
from pathlib import Path

N = 15
DEN = 1008855


def index(i, j):
    # Subtract multiples of (2N,N) and (3N,0).
    return (i - 2 * N * (j // N)) % (3 * N), j % N


def row(k):
    if k == 0:
        return [(0, 0), (0, 1), (1, 1), (-1, 0)], 1
    assert 0 < k < 2 * N
    i = k - N
    j = N
    while 3 * i * i + (2 * j - i) ** 2 < 12 * N * N:
        j += 1
    return [(0, 1), (i, j), (0, 0), (i, j + 1)], 2 * j - i - 3 * N


def verify():
    assert __debug__, 'run without optimization'
    terms = Counter()
    rhs = 0
    data = Path(__file__).with_name('phase-weights.txt').read_text().splitlines()
    for line in data:
        r, k, x, y, num = map(int, line.split())
        assert r in (0, 1, 2) and num > 0
        loc, twice_cost = row(k)
        assert twice_cost >= 0
        for sign, (i, j) in zip((1, 1, -1, -1), loc, strict=True):
            for _ in range(r):
                i, j = i - j, i
            terms[index(x + i, y + j)] += sign * num
        rhs += num * twice_cost
    assert {key: val for key, val in terms.items() if val} == {(0, 0): -DEN, (0, 1): DEN}
    assert rhs == 15 * DEN
    print(f'{len(data)} inequalities combined exactly. Bound = 8 / (15 sqrt(3)).')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without optimization.')
    verify()
