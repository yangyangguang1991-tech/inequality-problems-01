# SPDX-License-Identifier: MIT
"""Slice volumes by inclusion and exclusion. Check the clipping law exactly."""
from fractions import Fraction as F
from math import factorial, comb
from itertools import combinations

def masses(a):
    n=len(a)
    r=sum(a)-1
    assert 0<r<=1
    total=F(0)
    edges=F(0)
    for k in range(1,n+1):
        for I in combinations(range(n),k):
            inside=[a[i] for i in I]
            h=sum(inside)-1
            if h<=0:
                continue
            # Integrate the positive orthant simplex of residual sum h
            # and translate each violated upper constraint.
            volume=F(0)
            for j in range(k+1):
                for B in combinations(inside,j):
                    u=h-sum(B)
                    if u>0:
                        volume+=F((-1)**j*u**(k-1), factorial(k-1))
            assert volume>=0
            p=h*factorial(k-1)*volume/r**k
            assert k*r**k*p/h==factorial(k)*volume
            total+=p
            if k>=2:
                edges+=p
    assert total==1 and 0<=edges<=1

def check():
    count=0
    for n in range(2,9):
        for R in (F(1,9),F(2,3),F(1)):
            p=1/(1+R)
            Z=n/R*(1+1/R)**(n-1)
            for k in range(1,n+1):
                assert comb(n,k)*k/R**k/Z==comb(n-1,k-1)*p**(k-1)*(1-p)**(n-k)
            for b in ([1]*n,[2**i for i in range(n)],[0]+[1]*(n-1),[n+3]+[1]*(n-1)):
                masses([(1+R)*x/sum(b) for x in b])
                count+=1
    print("Normalized face laws",count,"including zero coordinates and vertices")
    print("Binomial face-size weights checked through dimension 7")

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    check()
