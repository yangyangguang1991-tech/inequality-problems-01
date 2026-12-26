# SPDX-License-Identifier: MIT
"""Check the spectral drop bound by the exact entries of rational plane rotations."""
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement
if not __debug__:raise RuntimeError("Enable assertions.")
count=0
for d in (2,4,8):
    for eig in combinations_with_replacement(range(4),d):
        for a,b in combinations(range(d),2):
            s,c=F(20,101),F(99,101)
            assert s*s+c*c==1
            def diff(x,y):
                return (x-c*c*x-s*s*y)**2+(y-s*s*x-c*c*y)**2+2*(s*c*(x-y))**2
            for k in range(1,d):
                drop=eig[k]-eig[k-1]
                if not drop:continue
                assert diff(eig[a],eig[b])>=drop**2*diff(int(a>=k),int(b>=k))
                if a==k-1 and b==k: assert diff(eig[a],eig[b])==2*s*s*drop**2
                count+=1
print("Spectral drop comparisons passed:",count)

for i in range(1,16):
    for j in range(i,16):
        delta,b=F(i,16),F(j,16)
        for n in range(4,65):
            t=F(1,n)
            assert 2*(2*delta*t)**2 <= delta**2
            if 2*(b+delta)**2*t*t<=delta**2:
                # Square both sides after moving the irrational cross term.
                a=delta**2*(1+2*t*t)-2*b*b*t*t
                assert a>=0 and a*a>=8*delta**4*t*t
print("Small rotation comparisons passed.")
