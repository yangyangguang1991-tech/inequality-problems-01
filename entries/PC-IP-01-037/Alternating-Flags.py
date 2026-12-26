# SPDX-License-Identifier: MIT
"""Diagonal overlap on paths. Compare a discrete search with the vertex-cover cost."""
from fractions import Fraction as F
from itertools import product
if not __debug__:raise RuntimeError("Assertions must be enabled")
cases=0
for m in range(2,9):
    r=[2+i*(i+1)//2 for i in range(m)]
    d=r[-1]+1
    for seed in range(3):
        s=[F((i+1+seed)%6,5)**2 for i in range(m)]
        drop=[F(i+1,3+i) for i in range(m)]
        def proj(i,rotated):
            a=[int(j<r[i]) for j in range(d)]
            if rotated:
                a[r[i-1] if i else r[0]-1]-=s[i]
                a[r[i]]+=s[i]
            return a
        loss={}
        for i in range(m):
            for j in range(i+1,m,2):
                for u,v in product([0,1],repeat=2):
                    loss[i,j,u,v]=r[i]-sum(x*y for x,y in zip(proj(i,u),proj(j,v)))
                    assert loss[i,j,u,v]==(s[i]*s[j]*u*v if i+1==j else 0)
        def cost(E):
            return max(sum(drop[i]**2*s[i]*E[i] for i in range(j,m,2)) for j in (0,1))
        choices=list(product([0,1],repeat=m))
        exact=min(cost(E) for E in choices if all(not loss[i,j,1-E[i],1-E[j]]
                  for i in range(m) for j in range(i+1,m,2)))
        cover=min(cost(E) for E in choices if all(a or b for a,b in zip(E,E[1:])))
        assert exact==cover
        cases+=1
print("Paths verified",cases)
print("All pair overlaps and discrete undo costs match")
