"""Exact finite tests for the modified phases, delayed rows and interval charges."""
from random import Random


def phase_arcs():
    count = 0
    for d in range(1, 8):
        for r in range(4*d+1, 5*d+10):
            for p in (0, 2*r):
                for z in range(100):
                    for t in range(d+1):
                        x = max(0, z-p)
                        assert x+d-t >= max(z-2*d, 0) - max(0, p-2*d)
                        count += 1
    return count


def delayed():
    rng = Random(9887)
    count = 0
    for k in range(1, 23):
        size = 5*(k+1)
        for _ in range(8):
            moves = [(rng.choice((-1, 1)), rng.randrange(0, 9)) for j in range(k)]
            values = [rng.randrange(0, 15*k) for i in range(size)]
            current = values[:]
            for sign, price in moves:
                current = [max(x, current[(i-sign)%size]-price) + rng.randrange(0, 4)
                           for i, x in enumerate(current)]
            total = sum(p for _, p in moves)
            heights = [max(x-total, 0) for x in values]
            mass = [0]*k
            for start in range(k+1):
                row = [x if i%(k+1) == start else 0 for i, x in enumerate(heights)]
                for level, (sign, price) in enumerate(moves):
                    mass[level] += sum((x-row[i-1])**2 for i, x in enumerate(row))
                    nxt = [max(row[(i-sign)%size], x) for i, x in enumerate(row)]
                    if level == k-1:
                        nxt = current
                    for i, x in enumerate(row):
                        assert nxt[i] >= x and nxt[(i+sign)%size] >= x-price
                        count += 1
                    row = nxt
            assert mass == [2*sum(x*x for x in heights)]*k
    return count


def local_field():
    count = 0
    for H in range(2, 24):
        for low in range(H+5):
            for high in range(low, H+7):
                for x in range(8):
                    for y in range(8):
                        assert (high-low)*(y*y*max(0,H-high)-x*x*max(0,H-low)) <= H*H*(x-y)**2
                        count += 1
    return count


def covering():
    rng = Random(478970)
    count = 0
    for _ in range(150):
        flags = [(2**rng.randrange(7), rng.randrange(2000)) for _ in range(200)]
        chosen = []
        for t, x in sorted(flags, reverse=True):
            if all(abs(x-y) > t+s for s, y in chosen):
                chosen.append((t,x))
            assert any(s >= t and abs(x-y)+t <= 3*s for s,y in chosen)
            count += 1
    return count


if __name__ == "__main__":
    print('first jump', phase_arcs(), 'delayed sites', delayed(),
          'cutoff', local_field(), 'intervals', covering())
