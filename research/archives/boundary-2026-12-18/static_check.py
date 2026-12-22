"""Integer tests of edge truncation and maximization on short static runs."""
from itertools import product


def edge_tests():
    count = 0
    for m in range(5, 20):
        for h in range(1, m):
            for l in range(0, 2*m+1):
                for u in range(l, 2*m+2):
                    for p, q in product([0, h//2, h], repeat=2):
                        a = max(l-m, min(p,l))
                        b = max(u-m, min(q,u))
                        assert u-l-abs(a-b) <= min(u,m+h)-min(l,m+h)
                        count += 1
    return count


def static_tests(n, price):
    count = accepting = 0
    for mid in product(range(8), repeat=n):
        x = (0,)+mid+(0,)
        b = [p-q+price for p, q in zip(x[1:], x)]
        if min(b) < 0:
            continue
        last = -1
        maximum = 0
        ok = True
        for j, y in enumerate(b):
            if y == 0:
                continue
            if last >= 0 and x[j]:
                d = min(b[last], x[j])
                v = list(x)
                v[last+1:j+1] = [z-d for z in v[last+1:j+1]]
                u = [p-q+price for p,q in zip(v[1:],v)]
                assert min(u) >= 0 and min(v) >= 0
                diff = sum(t*t for t in u)-sum(t*t for t in b)
                assert diff == 2*d*(d+y-b[last])
                count += 1
                if diff > 0:
                    ok = False
                    break
                assert b[last] >= price+x[j+1]
                assert x[j+1] <= x[last+1]-x[last]
            else:
                maximum = x[j+1]
            last = j
            assert x[j+1] <= maximum
        if ok:
            accepting += 1
    return count, accepting


if __name__ == "__main__":
    print('edge cases', edge_tests(), 'runs', [static_tests(5,p) for p in range(1,5)])
