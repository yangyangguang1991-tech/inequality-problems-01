# SPDX-License-Identifier: MIT
"""Exact scalar tests for the odd compression and the rank-nine interval."""
from fractions import Fraction as F
from itertools import product

def pair():
    def cubic(a):
        return 3*a**3 - 9*a*a + a + 1
    lo, hi = F(4308702,10**7), F(4308703,10**7)
    assert cubic(lo) > 0 > cubic(hi)
    c = 1-(1-lo)**2/(2*lo)
    assert c > F(624122,10**6) and (7-c)/2 < F(3187939,10**6)
    # Test the rational parametrization of the two principal cosines.
    grid=[F(j,7) for j in range(8)]
    pairs=[((1-v*v)/(1+v*v),2*v/(1+v*v)) for v in grid]
    n=0
    for (x,xp),(y,yp),z,b in product(pairs,pairs,grid,grid[1:]):
        r,s=x*x,y*y
        if r<s:continue
        l,g,h=r+s-2*r*s,2*x*xp*y*yp,r-s
        assert l*l==h*h+g*g and l+g<=1
        for q in (F(1,5),F(1,4),F(1,2)):
            p=b*b
            A=1+q*(1-p)/p
            B=(1+p+q*(1-p))/b
            m=max(0,(B-A-1)/2)
            assert m==(1-b)**2*max(0,(1-q)*b-q)/(2*b*b)
            assert (A+z*z+m)**2>=(1-z*z)**2+max(0,B*z-m)**2
            assert (A+z*z)*l-(1-z*z)*h-B*z*g>=-m
            n+=1
    print("Cubic signs and scalar samples",n)

def gap():
    H=20
    small,large,y0=F(13,8),F(79,40),F(17,8)
    assert F(5,9)+F(1,81)==F(46,81)
    assert 1156*7<25*4*81 and 4+7*H==144
    assert (F(259,20)-1-F(27,4))**2>27
    assert F(259,20)*81/(81-F(9,4))<F(27,2)
    assert F(259,20)*9/(9-F(9,4))<18
    assert F(486,81*4*19)==F(3,38) and F(9,38)<F(15,60)
    assert F(14,15)*(F(3,2)-F(4,15))>1
    assert (F(200,101)-1)**2<1-F(1,60)
    assert 18*F(101,100)<15*F(59,60)*(F(3,2)-F(4,60))
    assert small*F(11,2)**2>49 and 5*small>7
    assert 25*25*8<98**2 and 25*50*F(49,48)**4<49**2
    assert F(7,5)*(2*large-1)<9 and large<F(9,4)
    assert F(7,5)*small*y0*F(17,16)<9
    assert H*y0/(y0+1)+3<H
    def L2(x,y):
        return (x*y+x+1)**2/F(x)
    assert H*H>17*L2(small,y0)
    cost=25*15*small*y0**2*F(256,3125*H**4)*L2(small,y0)**2*F(17,16)**4
    print("Third rank",cost)
    assert cost<1
    for j,x,left,right,tail in [(1,small,1,4,False),(1,large,4,F(35,2),True),
                              (2,F(4),1,12,True),(3,small,y0,4,False),
                              (3,large,4,F(35,2),True)]:
        d=F(15 if j!=3 else 9,2)
        a=4/(27*H*(H-d))
        b=256/(3125*H**3*(H-d))
        vals=[]
        for y,i in [(F(left),2),(F(right),2)]+([(F(right),1)] if tail else []):
            if j==1:factor=300*x*(1+1/y)/(x-1)**4
            elif j==2:factor=1800*x/(x-1)**4
            else:factor=625*x*(1+2/y)/(2*(1-1/y)**4)
            cost=factor*L2(x,y)**i*(a if i==1 else b)/y**2
            assert type(cost) is F and cost<1,(j,x,y,i,cost)
            vals.append(str(cost))
        print("Factor",j,"at",x,*vals)

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Assertions must be enabled")
    pair()
    gap()
