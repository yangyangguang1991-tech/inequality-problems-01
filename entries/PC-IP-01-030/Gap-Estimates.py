# SPDX-License-Identifier: MIT
"""Exact comparisons for the rank-nine interval, using only fractions."""
from fractions import Fraction as F

def main():
    if not __debug__:raise RuntimeError("Enable assertions.")
    x0=F(15,8)
    H=F(156,7)
    m=F(45,2)
    assert 1156*F(7,4)/90<m and (1+F(7,4)*H)/90==F(4,9)
    assert F(7,4)*F(11,2)**2>50
    assert x0*F(11,2)**2>56
    assert m*25*16<112**2 and m*50*F(56,55)**4<56**2
    # (1 + sqrt(27/4))^2 < 259/20
    assert (F(259,20)-1-F(27,4))**2>27
    assert F(259,20)*90/(90-F(9,4))<F(27,2)
    assert F(259,20)*9/(9-F(9,4))<18
    for r,C,K,z,t in [(1,12,F(27,2),F(3,40),1),(3,25,F(18),F(7,50),F(21,20))]:
        a=z*(1-z)
        b=F(3,2)-4*a
        assert min(a*b,F(1,8))>F(r,C)
        assert K*t<C*(1-z)*b
    assert (2/F(21,20)-1)**2<1-F(7,50)
    assert F(969,1000)**2<F(47,50)
    assert 18*5/(2*F(47,50)*F(1969,1000))<25
    L=lambda x,y:(x*y+x+1)**2/x
    assert H**2>21*L(x0,2)
    assert F(7,5)*2*x0*F(21,20)<10
    assert F(7,5)*(2*x0-1)<10
    assert H*6/7+3<=H
    for d in [F(0),F(9,2),F(15,2)]:
        a=4/(27*H*(H-d))
        b=256/(3125*H**3*(H-d))
        if d==0:
            ratios=[m*25*4*x0*b*L(x0,2)**2*F(21,20)**4]
        elif d==F(9,2):
            ratios=[m*F(25,2)*x0*(1+2/y)/(1-1/y)**4*L(x0,y)**h*(a if h==1 else b)/y**2
                    for y,h in [(F(2),2),(F(17),2),(F(17),1)]]
        else:
            ratios=[m*x*(12*(1+1/y) if x==x0 else 72)/(x-1)**4*L(x,y)**h*(a if h==1 else b)/y**2
                    for x in [x0,F(4)]for y,h in [(F(1),2),(F(17),2),(F(17),1)]]
        assert max(ratios)<1
        print("Overhead",d,"ceilings in thousandths",[-((-r*1000)//1)for r in ratios])
    print("Alignment, transfer and endpoint comparisons verified.")
if __name__=="__main__":main()
