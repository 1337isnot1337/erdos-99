"""Check scalar bounds in the missing-tip calculation using rationals."""

from fractions import Fraction as F


def test():
    n = 0
    for k in range(1, 1001):
        r = F(k, 1001)
        eps = r*(1-r)/10
        assert 0 < eps <= F(1,40)
        assert 1-r*(1-r)+F(415,100)*2*eps < 1
        s = eps*eps/20
        assert ((1+3*s)**2 + 1 - (1+2*eps)**2)/2 < F(1,2)-eps
        assert 2*(eps-8*s)/5 > 6*s
        assert (1-s)**2+(eps-s)**2 > 1
        # At u=-1/2+s/2 the comparison point z must satisfy
        # u+sqrt(1-u^2)/sqrt(3) < 2s/3.
        u = (s-1)/2
        assert 1-u*u < 3*(2*s/3-u)**2
        assert F(1,2)-2*eps > u
        n += 1
    return n


if __name__ == '__main__':
    print(test(), 'rational gap radii checked')
