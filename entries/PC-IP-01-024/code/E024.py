"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Build the full 24-edge orthogonality graph, then delete an edge and test the 23-edge witness. Eight star centers give 31 promises. This checks a witness and leaves global minimality to the classification.
rays=[x for x in product((-1,0,1),repeat=3) if any(x) and next(v for v in x if v)>0]
edges={(i,j) for i,j in combinations(range(len(rays)),2) if sum(a*b for a,b in zip(rays[i],rays[j]))==0}
def extend(c,k):
 i=len(c)
 if i==len(rays):return True
 return any(extend(c+[a],k) for a in range(k) if all(c[j]!=a for j in range(i) if (j,i) in edges))
require(len(rays)==13 and len(edges)==24)
require(not extend([],3) and extend([],4))
edges.remove((1,3))
require(len(edges)==23 and not extend([],3) and extend([],4))
def cover(S):
 return all(i in S or j in S for i,j in edges)
require(not any(cover(S) for S in combinations(range(13),7)))
centers=next(S for S in combinations(range(13),8) if cover(S))
stars={i:set() for i in centers}
for i,j in edges:
 if i in centers:stars[i].add(j)
 else:stars[j].add(i)
require(all(stars.values()))
require(sum(1+len(t) for t in stars.values())==31)
print("Verified finite example 024")
