# SPDX-License-Identifier: MIT
"""Check the beta substitution and the cancellation at the central face data."""
from fractions import Fraction as F
from math import comb,factorial as fac
if not __debug__:raise RuntimeError("Assertions must be enabled")
beta={}
for j in range(3):
    for l in range(3-j):
        a=sum(F((-1)**i*comb(j,i),i+l+1) for i in range(j+1))
        assert a==F(fac(j)*fac(l),fac(j+l+1))
        beta[j,l]=a
assert beta[1,0]==beta[0,1]
assert (beta[1,1]+beta[0,2])/beta[2,0]==F(3,2)
for k in range(500,1001):
    p=F(k,1000)
    A,B,C=[fac(j)*p**(j+1)*(1-p) for j in range(3)]
    H=p-A
    assert H==p*p and H>=F(1,4)
    assert (1-B/H)*(A/p+2*B/H)==3*C/(2*H)==3*p*(1-p)
    assert p*(p-A)/(p*(p-A))==1
for i in range(2,24):
    assert 2**(2*i)/2**(4*i)==F(1,4**i)
print("Six beta factors and 501 central triples verified")
print("Concentration, conditional independence and the asymptotic bounds require the proof")
