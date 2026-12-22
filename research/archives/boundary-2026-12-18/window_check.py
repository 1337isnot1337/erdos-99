"""Finite audits of the localization and path changes in WINDOW.md."""
from itertools import product
from random import Random

def localized():
    tests = 0
    for H in (4, 9, 21):
        for g in range(2, H + 1):
            for l in range(1, 30):
                for u in range(l, 30):
                    for a, b in product(range(8), repeat=2):
                        expr = (u - l) * (b*b * max(0, g-u) - a*a * max(0, g-l))
                        assert expr <= H*H * (a-b)**2
                        if a == b:
                            assert expr == -(u-l) * max(0, min(u, g)-l)*a*a
                        tests += 1
    return tests

def check_path(steps, start, end):
    x = start
    cost = 0
    for sign, price, side in steps:
        if side:
            x += sign
            cost += price
    assert x == end
    return cost

def paths():
    rng = Random(123)
    tests = 0
    for j in range(1, 60):
        for t in range(40):
            n = rng.randint(5*j, 12*j)
            steps = [(1, rng.randint(4, 15), False) for k in range(5*j)]
            steps += [(rng.choice((-1,1)),rng.randrange(30),rng.choice((True,False)))
                      for k in range(n-5*j)]
            rng.shuffle(steps)
            y = rng.randint(j,4*j)
            end = y + sum(s*t for s,c,t in steps)
            cost = check_path(steps,y,end)
            left = y
            for k,(s,c,taken) in enumerate(steps):
                if left and not taken and s == 1 and c <= 15:
                    steps[k] = (s,c,True)
                    left -= 1
            assert not left
            assert check_path(steps,0,end) <= cost + 15*y
            tests += 1

            B = rng.randint(4,10)
            sign = rng.choice((-1,1))
            L = rng.randint(4*j,B*j)
            y = rng.randint(0,L)
            steps = [(sign, rng.randint(0,5), rng.choice((True,False))) for k in range(2*B*j)]
            steps += [(rng.choice((-1,1)),rng.randrange(30),rng.choice((True,False)))
                      for k in range(rng.randint(0,2*j))]
            end = y + sum(s*t for s,c,t in steps)
            cost = check_path(steps,y,end)
            change = sum(taken for s,c,taken in steps[:2*B*j]) >= B*j
            direction = -sign if change else sign
            x = 0 if direction == 1 else L
            left = abs(y-x)
            for k,(s,c,taken) in enumerate(steps[:2*B*j]):
                if left and taken == change:
                    steps[k] = (s,c,not taken)
                    left -= 1
            assert not left
            assert check_path(steps,x,end) <= cost + 5*B*j
            tests += 1
    return tests

if __name__ == '__main__':
    print('localized steps', localized())
    print('modified paths', paths())
