"""Finite integer checks for the two complete-array constructions."""
from itertools import product
from random import Random

rng = Random(129900)


def variation():
    cuts = ends = 0
    for word in product((-1, 1), repeat=9):
        u = [0, 0]
        for s in word:
            u.append(u[-1]+s*rng.randint(5, 23))
        m = len(u)-1
        valley = [0]*(m+1)
        peak = [0]*(m+1)
        for j in range(2, m-1):
            valley[j] = int(u[j-1] > u[j] < u[j+1])
            peak[j] = int(u[j-1] < u[j] > u[j+1])
        for x in range(11):
            f = [10*v+10-2*x+(10-x)*valley[j]-x*peak[j] for j, v in enumerate(u)]
            f[m] = 10*u[m]
            W = V = 0
            for j in range(m):
                if x == 0:
                    assert W-f[j] <= V-10*u[j]-10-20*sum(valley[:j])
                    ends += 1
                if x == 10:
                    assert W+f[j] <= V+10*u[j]-10-20*sum(peak[:j])
                    ends += 1
                W += abs(f[j+1]-f[j])
                V += 10*abs(u[j+1]-u[j])
            assert W <= V+10-2*((10-x)*sum(valley)+x*sum(peak))
            cuts += 1
    return cuts, ends


def energy(row):
    return sum((x-row[i-1])**2 for i, x in enumerate(row))


def propagate(row, s, p):
    return [max(x, row[(i-s) % len(row)]-p) for i, x in enumerate(row)]


def marks_and_clips():
    cases = layers = turns = 0
    for _ in range(150):
        width = rng.randint(15, 52)
        m = rng.randint(3, 24)
        pi = [0, 0]+[rng.randint(6, 19) for j in range(2, m+1)]
        sig = [rng.choice((-1, 1)) for j in range(m+1)]
        S = [sum(pi[:j+1]) for j in range(m+1)]
        z = [[0]*width]
        for j in range(1, m+1):
            z.append([x+rng.choice((0, 0, 0, 3, 11, 90))
                      for x in propagate(z[-1], sig[j], pi[j])])
        trunc = [[min(S[m], x) for x in row] for row in z]
        h = [[max(0, x-S[m]+S[j]) for x in row] for j, row in enumerate(z)]
        assert sum(map(energy, trunc)) <= 4*S[m]*sum(trunc[-1])
        for j in range(1, m+1):
            assert all(x >= y for x, y in zip(h[j], propagate(h[j-1], sig[j], 0)))
            for den in (2, 5, 11, 50):
                assert den*energy(h[j]) >= ((den-1)*energy(z[j]) -
                                             den**2*energy(trunc[j]))
                layers += 1

        # Reduce the price of the second jump, compute all capacities downwards.
        pp = pi[:]
        pp[2] -= 4
        cap = [None]*m+[z[-1]]
        for j in reversed(range(m)):
            cap[j] = [min(x, cap[j+1][(i+sig[j+1]) % width]+pp[j+1])
                      for i, x in enumerate(cap[j+1])]
        for s in [0, 1]:
            M = 44
            row = [min(x, M)*rng.randrange(2) for x in cap[s]]
            for j in range(s+1, m+1):
                lower = propagate(row, sig[j], pp[j])
                row = [max(x, y) for x, y in zip(lower, z[j] if j >= 2 else [0]*width)]
                assert all(x <= y for x, y in zip(row, cap[j]))
                turns += width
                if j < 2:
                    continue
                # Compare the price paid for a mark to the expansion on this step.
                H = S[m]+M
                exp = [H*x+min(H, S[j]+x) for x in z[j]]
                for i, x in enumerate(row):
                    lo, hi = sorted((z[j][i], z[j][i-1]))
                    B = (hi-lo)*(min(hi, M)-min(lo, M))
                    assert (hi-lo)**2-(x-row[i-1])**2 <= 2*B
                    assert (exp[i]-exp[i-1])**2-H**2*(hi-lo)**2 >= 2*H*B
                    cases += 1
            assert row == z[m]
    return cases, layers, turns


def correction():
    count = 0
    for _ in range(1000):
        length = rng.randint(3, 150)
        bound = rng.randrange(1, 300)
        g = [rng.randint(-bound, bound) for i in range(length)]
        g[rng.randrange(length)] += 10**9
        v = 0
        due = sum(max(0, 1-x) for x in g)
        for x in g:
            change = max(1-x, -due)
            v += change
            due += min(0, change)
            assert x+change >= 1
            assert abs(v) <= (1+bound)*length
            count += 1
        assert v == due == 0
    return count


if __name__ == "__main__":
    print("phase profiles and boundary comparisons", variation())
    print("mark costs, clipping layers, propagated entries", marks_and_clips())
    print("balanced increments", correction())
