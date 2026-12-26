# SPDX-License-Identifier: MIT
"""Independent examples for the claims on skew overlaps and the external cubic reduction.
Only the scalar cubics and finite examples are checked here.
"""
from fractions import Fraction as F
from itertools import combinations
from math import comb

def cubics():
    # Reconstruct the coefficients before using the tabulated evaluation points.
    assert F(144**2,4*168)/F(122,21)==F(324,61)<F(16,3)
    assert F(144**2,4*168)/F(195,128)==F(9216,455)<F(61,3)
    assert F(61,3)*F(4,81)<F(7,6)
    rows=[(2,1,None,F(1,3),F(31,162),F(65,108)),
          (1,1,3,F(9,4),F(3343,384),F(1345,192)),
          (2,1,F(7,2),F(7,2),F(145,48),F(1595,144)),
          (2,F(4,3),3,F(11,5),F(1333,6750),F(694,675))]
    for v,a,b,r,p,g in rows:
        parts=[(F(16*v,3),F(a,v))]
        if b:parts.append((F(61,3*v),b))
        # Constant first. Multiply the difference by z squared.
        co=[F(0),F(0),F(2+v),F(7,6)]
        for w,t in parts:
            for i in range(3):co[i]-=w*comb(2,i)*(-t)**(2-i)
        D,C,B,A=co
        assert sum(y*r**i for i,y in enumerate(co))==p>0
        assert 4*A*(C+B*r+A*r*r)-(B+A*r)**2==g>0
        assert r<=(b or F(1,2)) and A>0
    print("Four cubic rows from Saturnboots, Section 16, verified.")

def overlaps():
    # For coordinate supports compute the skew-label sum in two ways.
    # The displacement x contributes D/2 skew labels when x is nonzero.
    for D in [8,16]:
        n=0
        for r in range(8,D+1):
            for I in combinations(range(D),r):
                L=set(I)
                scores=[sum((j^x) in L for j in L) for x in range(D)]
                assert sum(scores)==r*r and sum(scores[1:])==r*(r-1)
                deficit=sum(s*(r-s) for s in scores[1:])
                # The set must be an affine subspace if the deficit vanishes.
                translates={x for x,s in enumerate(scores) if s==r}
                affine={i^I[0] for i in I}==translates
                assert (deficit==0)==affine
                if affine:
                    assert r&(r-1)==0
                    assert all((x^y) in translates for x in translates for y in translates)
                else:assert 32768*deficit>=r*r
                n+=1
        print("Coordinate supports in dimension",D,"tested",n)
    for D in [8,16,32]:
        for a in range(D):
            for b in range(D):
                val=sum(1-2*((((x&z)^(x&b)^(z&a)).bit_count())%2)
                        for x in range(D) for z in range(D))
                assert val==D*(1-2*((a&b).bit_count()%2))
    print("Binary sign transform checked in dimensions 8, 16 and 32.")

def examples():
    assert F(1,2)+F(1,2)/(6+F(1,16))==F(113,194)
    assert F(7,12)-F(113,194)==F(1,1164)
    assert F(1,2)+F(1,2)/(6+F(1,10))==F(71,122)
    # The geometric inequalities for all r >= 8 reduce to the smallest r.
    assert 3*(F(7,2)-F(1,128))>8/(1-F(64,512))
    assert (F(9)-2-F(1,64))/9>F(3,4)
    assert F(3,4)*(1-F(36,512))>F(1,2)
    assert F(7,2)*36*64==8064 and F(3,2)*36*64==3456
    print("Covering fractions and uniform support constants verified.")
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Use Python with assertions enabled.")
    cubics()
    overlaps()
    examples()
