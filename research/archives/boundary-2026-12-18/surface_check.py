"""Check averaged clip counts and splices with exact rational row spacings."""

from fractions import Fraction as F
from math import gcd, isqrt


def test():
    n = 0
    # Heights in units of a, so an integral horizontal period l gives pitch 1/l.
    for i in range(1,95):
        for j in range(i+1):
            k = i*i+i*j+j*j
            l = isqrt(k)
            if l*l != k or gcd(i,j)!=1:
                continue
            for phase in range(19):
                u = F(phase,19)
                left = (1-u)/l
                # Integrate the count on [0,3] by partition into 3l row periods.
                # The full row contributes even at zero height.
                integral = sum(F(p,l*l) + left/l for p in range(3*l))
                assert integral/3-F(3,2) == (F(1,2)-u)/l
                for m in range(7):
                    assert (u+m*l)%1 == u
                n += 1
    for j in range(1,1500):
        eps=F(j,15000)
        theta=eps**3/1000
        assert (1-4*theta)**2+eps*eps>1
    return n


if __name__=="__main__":
    print(test(),"commensurate row counts, 1499 exact seam margins")
