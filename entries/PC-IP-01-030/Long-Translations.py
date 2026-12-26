# SPDX-License-Identifier: MIT
"""Integer checks for the longer-translation argument."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
if not __debug__:raise RuntimeError("Enable assertions.")
count=0
for H in [1,2,4,8]:
    for sizes in product(range(1,2*H+1),repeat=3):
        c=Counter({0:1})
        for a in sizes:
            d=Counter()
            for i in range(a):
                for x,w in c.items():d[i^x]+=w
            c=d
        h=1
        while h<=2*H:
            assert sum(t for x,t in c.items() if x<h)*2*H>=h*sum(c.values())
            h*=2
        count+=1
print("Dyadic probability checks passed:",count)
for m in range(4,26,2):
    for C in range(1,85):
        vals=[F(C-v,C)**(m-1)/2 if 2*v<C else F(C-v,C)**m/4 for v in range(C)]
        assert all(a>=b for a,b in zip(vals,vals[1:]))
        assert sum(vals)/C>=(1-F(1,2)**m)/(2*m)+F(1,2)**(m+1)/(4*(m+1))
print("Full left sums passed:",11*84)
