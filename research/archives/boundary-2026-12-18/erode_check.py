"""Finite direction conflicts and rational endpoint-bounds checks for the strip motion."""
from fractions import Fraction as F
from itertools import product


def directions():
    count = 0
    for n in range(1, 8):
        for marks in product(range(5), repeat=n):
            # 0 free, 1 positive, 2 negative, 3 both, 4 not low.
            intervals = [(j, i) for j in range(n) for i in range(j+1)
                         if marks[i] in (1, 3) and marks[j] in (2, 3) and 4 not in marks[i:j+1]]
            end = -1
            deleted = set()
            for j, i in intervals:
                if end < i:
                    deleted.add(j)
                    end = j
            # Independent minimum cost DP. State is current sign, 0 for a break.
            costs = {0: 0}
            phase = -1
            for i, mark in enumerate(marks):
                nxt = {0: min(costs.values()) + int(mark != 4)}
                if mark in (0, 1):
                    nxt[1] = min(costs.values())
                if mark in (0, 2):
                    nxt[-1] = min(c for z, c in costs.items() if z != 1)
                costs = nxt
                if i in deleted or mark == 4:
                    phase = -1
                elif mark in (1, 3):
                    phase = 1
                if i not in deleted and mark in (2, 3):
                    assert phase == -1
            assert min(costs.values()) == len(deleted)
            count += 1
    return count


def motions():
    for i in range(1, 10001):
        s = F(i, 500000)
        h = s*s/4
        assert s*s+h*h-2*s*s/5-2*h*(1+2*s) > 0 and s*s+h*h < 4*s*s
        E = F(i, 1000000)
        s = E*E/8
        h = s*s/4
        assert ((1+2*s)**2+1-(1+2*E)**2)/2 <= F(1, 2)-E
        assert 4*s < 2*E and s*s-2*h*(1+2*s) > 0
        assert (1-s)**2+(E-h)**2 > 1
    return i


if __name__ == "__main__":
    print(directions(), "requirement words and", motions(), "pairs of motion scales passed")
