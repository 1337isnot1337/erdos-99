"""Integer checks for the fixed phase comparison and the two cut arguments."""
from itertools import product
from random import Random

rng = Random(99112)


def cut_changes():
    laws = edges = 0
    for length in range(2, 9):
        for _ in range(32):
            width = 6
            d = rng.randint(1, 5)
            z = [[rng.randint(0, 20) for _ in range(width)]]
            prices = []
            for _ in range(length - 1):
                s, p = rng.choice((-1, 1)), rng.randint(1, 12)
                prices.append((s, p))
                row = z[-1]
                z.append([max(x, row[i-s]-p if 0 <= i-s < width else 0)
                          + rng.choice((0, 0, 0, 1, 5)) for i, x in enumerate(row)])
            free = []
            for i in range(width-1):
                free.append(all(z[j+1][i+(s == 1)] - z[j][i+(s == -1)] + p >= d
                                for j, (s, p) in enumerate(prices)))
            gains = [[0]*(width-1) for _ in z]
            for bits in product((0, d), repeat=width):
                h = [bits[0]]
                for flag, bit in zip(free, bits[1:]):
                    h.append(d-h[-1] if flag and bit else h[-1])
                y = [[a+b for a, b in zip(row, h)] for row in z]
                for j, (s, p) in enumerate(prices):
                    for i in range(width):
                        assert y[j+1][i] >= y[j][i]
                        if 0 <= i+s < width:
                            assert y[j+1][i+s] + p >= y[j][i]
                            edges += 1
                for j, row in enumerate(y):
                    for i in range(width-1):
                        gains[j][i] += ((row[i+1]-row[i])**2 -
                                        (z[j][i+1]-z[j][i])**2)
            assert all(row == [int(flag)*d*d*2**(width-1) for flag in free]
                       for row in gains)
            laws += 1
    return laws, edges


def blocks():
    count = 0
    for k in range(1, 10):
        for a in product((-1, 0, 1), repeat=k):
            if sum(a):
                continue
            sums = [sum(a[i:i+b]+a[:max(0, i+b-k)]) for i in range(k)
                    for b in range(1, k+1)]
            if max(sums) > 1:
                continue
            assert min(sums) >= -1
            v = [max(sum((a+a)[i+k-r:i+k]) for r in range(k+1))
                 for i in range(k)]
            assert all(v[(i+1) % k] == v[i]+a[i] for i in range(k))
            count += len(sums)
    return count


def cover():
    count = 0
    for _ in range(140):
        marks = [(rng.randrange(50000), 2**rng.randrange(6)) for _ in range(160)]
        keep = []
        for i, t in sorted(marks, key=lambda pair: (-pair[1], pair[0])):
            if all(abs(j-i) > 70*(s+t) for j, s in keep):
                keep.append((i, t))
        for i, t in marks:
            assert any(t <= s and abs(i-j) <= 140*s for j, s in keep)
            count += 1
        assert sum(max(t for j, t in marks if j == i)**2 for i in {i for i, _ in marks}
                   ) <= 281*sum(t**3 for _, t in keep)
    return count


if __name__ == "__main__":
    print("block laws and turning inequalities", cut_changes())
    print("interval sums", blocks())
    print("covered candidate centres", cover())
