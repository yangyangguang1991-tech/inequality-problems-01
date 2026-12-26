# SPDX-License-Identifier: MIT
"""Finite checks of the losses in the one-corner problem."""
from fractions import Fraction as F
from itertools import combinations,product
from math import comb
if not __debug__:raise RuntimeError("Enable assertions.")
def functions(n):
    a=[F(1)]
    b=[F(0)]
    for j in range(1,n+1):
        a.append(1+sum(comb(j,k)*a[j-k]/(n-j+k)for k in range(1,j+1)))
        b.append(2*j+sum(comb(j,k)*b[j-k]/(n-j+k)for k in range(1,j+1)))
    return list(zip(a,b))
a,b=functions(4)[-1]
assert a>0 and b/a==F(272,95)
assert F(1,2)+1/(2*(11-b/a))==F(434,773)
print("Dimension six lower bound",F(434,773))
for n in range(4,41):
    c=functions(n)
    assert all(a>0 for a,b in c)
    assert c[2][1]/c[2][0]==n-F(n*(n-1)**2,(n+1)**2)
print("Affine recurrence verified through n = 40.")
for m in range(1,7):
    for v in product(range(3),repeat=m):
        for k in range(1,m+1):
            # The product counts simultaneous failures on independent binary trials.
            def term(t):
                x=1
                for y in t:x*=y
                return x
            assert m**k*sum(map(term,combinations(v,k)))<=comb(m,k)*sum(v)**k
print("Symmetric mean inequality passed on the ternary grids.")
for n in [10**4,10**6]:
    j={10**4:300,10**6:3700}[n]
    q={10**4:215,10**6:3000}[n]
    assert q<j-2*((1+F(q,2*(n-j+1)))**j-1)
    print("Random marking excludes q at or below",q,"for n =",n)
