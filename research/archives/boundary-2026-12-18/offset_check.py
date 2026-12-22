"""Integer checks of the phase corrections and the two irregular cuts."""

from random import Random


def responses(v, z, m):
    # Multiply all outputs by 8m. v stands for twice cumulative variation.
    g = min(m, max(2*m-z, 0))
    f = max(0, min(z, m-z))
    a = 8*m*z
    return (a-2*min(2,z)*min(2*m, max(0, 3*m-z-v)),
            a+2*(v*g+m*f), a+2*(v*g-m*f))


def scalar_checks():
    cases = 0
    for m in (12, 17, 30, 45):
        for v in range(0, m//2):
            out = [responses(v, z, m) for z in range(4*m)]
            assert all(min(x) >= 0 for x in out)
            for parent, later in zip(out, out[1:]):
                assert all(x <= y for x,y in zip(parent, later))
            for b in range(m//2-v):
                for d in {0,b}:
                    for z, parent in enumerate(out):
                        child = responses(v+b, max(0,z-d), m)
                        assert all(x <= y+8*m*d for x,y in zip(parent,child))
                        cases += 1
    return cases


def cuts():
    rng = Random(953)
    total = 0
    for trial in range(200):
        n, m, sep = 96, rng.randrange(2,14), 8
        z = [[0]*n]
        costs = [()]
        for j in range(1,m+2):
            c = rng.randrange(0,9)*2
            d = (c,0) if rng.randrange(2) else (0,c)
            costs.append(d)
            z.append([max(0,z[-1][i]-d[0],z[-1][(i+1)%n]-d[1])
                      + 2*(rng.randrange(3) == 0) for i in range(n)])
        z[-1] = [max(sep+2,v) for v in z[-1]]
        # Threshold lies strictly between sep and sep+2.
        moved = [set(),set(range(19,77))]
        for j in range(2,m+1):
            s,t = min(moved[-1]),max(moved[-1])
            new = set(range(s,t))
            for i in [s-1,t]:
                if z[j][i] <= sep:
                    new.add(i)
            moved.append(new)
        moved.append(set())

        def ref(j,i):
            if i in moved[j]:
                return sep*(m+1)+j
            return z[j][i]*(m+1)

        for j in range(1,m+2):
            for i in range(1,n-1):
                for h in range(2):
                    if i in moved[j] or i+h in moved[j-1]:
                        assert ref(j,i)+costs[j][h]*(m+1) > ref(j-1,i+h)
                        total += 1
    return total


if __name__ == '__main__':
    print('offset scalar tests', scalar_checks())
    print('cut diagonals', cuts())
