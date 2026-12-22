"""Exact tests of the clipping, telescoping and parity steps of CLIP.md."""
from random import Random


def edges(row):
    return zip(row, row[1:] + row[:1])


def energy(row):
    return sum((a - b) ** 2 for a, b in edges(row))  # twice the sum


def check():
    cases = equal = 0
    for p in range(10):
        for t in range(14):
            for v in range(26):
                l = max(0, v - p - t)
                bound = v * v - l * l - p * (v + l)
                for x in range(v, v + 8):
                    for y in range(max(0, v - p), max(0, v - p) + 8):
                        f = x * y - max(x - t, 0) * max(y - t, 0)
                        assert f >= bound
                        cases += 1
                        equal += f == bound

    rng = Random(20261218)
    rows = parity = 0
    for _ in range(700):
        n = 2 * rng.randint(1, 18)
        m = rng.randint(2, 24)
        r = [0, 0] + [rng.randrange(1, 16) for _ in range(m - 1)]
        M = rem = sum(r)
        z = [0] * n
        hh = [[0] * n]
        loss = budget = 0
        for j in range(1, m + 1):
            p = 2 * r[j]
            budget += 2 * p * (sum(z) + sum(hh[-1]))
            rem -= r[j]
            s = rng.randrange(2)
            new = []
            for a, b in edges(z):
                if s:
                    a, b = b, a
                new.append(max(a, b - p, rng.randrange(1000) * (rng.randrange(24) == 0))
                           + rng.randrange(8) * (rng.randrange(3) == 0))
            h = [max(0, v - 2 * rem) for v in new]
            assert all(c >= max(a, b) for c, (a, b) in zip(h, edges(hh[-1])))
            diff = energy(new) - energy(h)
            assert diff >= 0
            loss += diff
            hh.append(h)
            z = new
            rows += 1
        assert hh[-1] == z and loss <= budget
        for start in range(m):
            score = [0] * (m + 1)
            for phase in [0, 1]:
                for j, h in enumerate(hh):
                    a = [v + M * (j > start or (j == start and (i + phase) % 2))
                         for i, v in enumerate(h)]
                    if j:
                        assert all(v >= max(x, y) for v, (x, y) in zip(a, edges(prev)))
                    score[j] += energy(a)
                    prev = a
                assert prev == [v + M for v in z]
            for j, h in enumerate(hh):
                assert score[j] == 2 * (energy(h) + n * M**2 * (j == start))
                parity += 1
    print("scalar cases", cases, "equalities", equal, "rows", rows, "parity tests", parity)


if __name__ == "__main__":
    check()
