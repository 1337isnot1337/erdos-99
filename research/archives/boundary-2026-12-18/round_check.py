"""Independent integer checks of the rounding rule and energy estimates."""

from itertools import combinations_with_replacement


def rounded(z,v,m,u):
    # Here v equals twice the accumulated variation.
    return max(z,m) if z+v >= u else 0


def diagonal_checks():
    count = 0
    for m in (7,12,17):
        for v0,v1 in combinations_with_replacement(range(m//2+1),2):
            for cost in {0,v1-v0}:
                for x in range(2*m+1):
                    # The smallest allowed y is worst by monotonicity.
                    y = max(0,x-cost)
                    for u in range(1,m+1):
                        assert rounded(y,v1,m,u)+cost >= rounded(x,v0,m,u)
                        count += 1
    return count


def mean_checks():
    count = 0
    for a in (5,9,16):
        for v in range(a//2+1):
            for low, high in combinations_with_replacement(range(3*a+1),2):
                d = high-low
                loss = 0
                for m in range(a,2*a):
                    weighted = sum((rounded(high,v,m,u)-rounded(low,v,m,u))**2
                                   for u in range(1,m+1))
                    assert weighted%m == 0
                    energy = weighted//m
                    if high+v <= m:
                        assert energy == m*d
                    if high <= m:
                        assert d*d-energy <= d*max(0,high-max(low,m-v))
                    elif low < m:
                        assert d*d-energy <= 2*v*d
                    else:
                        assert energy == d*d
                    loss += d*d-energy
                assert loss <= 3*v*d*max(0,min(2*a,high)-low)
                count += 1
    return count


if __name__ == '__main__':
    print('diagonal checks',diagonal_checks())
    print('integrated integer step checks',mean_checks())
