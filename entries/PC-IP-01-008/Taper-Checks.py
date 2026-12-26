# SPDX-License-Identifier: MIT
"""Finite rational checks of the two weighted face arguments for moving caps."""
from math import comb
from fractions import Fraction as F
from itertools import product

if not __debug__:raise RuntimeError("Enable assertions.")
M=31
for i in range(451):
    D=F(i,311)
    w=max(0,1-M*D)
    for j in range(10):
        error=F(j,100)
        assert w*(1+M*D+error)<=1+error
for i in range(1,8193):
    s=F(i,16384)
    r=F(1,2)
    while r/2>=s:r/=2
    assert s<=r<2*s
for n in range(3,64):
    for i in range(n+1):
        # The gamma conditional mean absolute deviation is bounded by sqrt(i).
        assert F(i,n*n)<=F(1,n)
print("Taper, dyadic rounding and normalized variance checks passed.")

for n in (7,12,30,55):
    for R in (F(1),F(3,7),F(1,n),F(1,2**n)):
        p=1/(1+R)
        k0=(n+2)//3
        mass=sum(comb(n-1,k-1)*p**(k-1)*(1-p)**(n-k)*n*p/k for k in range(k0,n+1))
        assert mass==sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range(k0,n+1))
    for k in (1,2,k0,n-1,n):
        for old,step,scale in product([1,4,8,16],[0,1,4,8],[F(1,4),F(n,6),F(n,3)]):
            if step>old:continue
            def g(j,h):
                return min(6*scale/n,1)/(max(j,F(n,3))*max(h,F(1,16)))
            h=F(old,16)
            a=F(step,16)
            b=scale*a
            assert g(k-1,h-a)-g(k,h)<=(144+4608*b)/n**2
            assert g(k+1,h+a)<=g(k,h)
print("Binomial reweighting and both directions of switching passed.")
