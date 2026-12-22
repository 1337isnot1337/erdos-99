"""Rational checks for the two cut levels in the triple interval."""

from fractions import Fraction as Q


def test():
    def g2(t):
        return 1-t*t

    a2=Q(3,4)
    l,r=Q("1.4999"),Q("1.5001")
    b,B=Q(".1339"),Q(".134")
    h=Q(".72")
    assert Q(".866")**2<a2<Q(".86603")**2
    assert (b+Q(".86603"))**2<g2(Q(".0001"))
    assert Q(".693")**2 < g2(h)
    assert (r-Q(".693"))**2+(h-b)**2<1
    assert (l-Q(".689"))**2>g2(h-B)
    assert Q(".91")**2<g2(Q("1.134")-h)
    assert (2-2*Q(".91"))**2+(Q("1.134")-Q(".866"))**2<1
    assert 3-Q(".689")-Q(".5")<2*Q(".91")
    assert 3-2*Q(".689")<2*Q(".814")
    A,H=Q(".9"),Q("1.3")
    assert Q(".814")**2<g2(H-h)
    assert A*A<g2(Q(".187"))
    assert (2*Q(".187"))**2+(H-A)**2<1
    assert h-B>H-h
    for y,s,t,cut in ((A,".64272",".91651","-.059"),
                      (Q(1),".49987",".95393",".047")):
        assert Q(s)**2<g2(y-b)
        assert Q(t)**2<g2(H-y)
        assert r-Q(s)-Q(t)<Q(cut)
    assert (A+2*H)**2>16*a2


if __name__=="__main__":
    test()
    print("two-depth constants passed with rational arithmetic")
