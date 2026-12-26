# SPDX-License-Identifier: MIT
"""Finite rational checks of the net size and normalization for moving caps."""
from math import comb
from fractions import Fraction as F
from itertools import product

if not __debug__:raise RuntimeError("Enable assertions.")
cases=0
for n in [3,4,8,16,32,128]:
    d=n-1
    for R in [F(1),F(3,7),F(1,n),F(1,2**n),F(1,10**52)]:
        B=R*(1+1/R)**d
        Z=sum(comb(n,k)*k/R**k for k in range(1,n+1))
        assert Z*R*R/n==B
        r=R*F(n-1,n)
        m=-(-n*n//r)
        p=((r-F(n,m))/(1+r))**d
        N=(n+1)*(m+1)**d
        assert F(n,m)<r and N*p<=(n+1)*(n*n+2)**d
        assert r/p<8*B
        cases+=1
print("Volume and net bounds for",cases,"caps and dimensions passed.")
for n in range(2,6):
    for m in range(1,9):
        total=sum(m<=sum(x)<=m+n for x in product(range(m+1),repeat=n))
        assert total<=(n+1)*(m+1)**(n-1)
print("Rounded grid count passed in 32 cases.")
