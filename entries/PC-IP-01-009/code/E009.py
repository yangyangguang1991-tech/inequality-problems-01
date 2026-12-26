"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Check the separation step on every simple graph on four labeled vertices. Every pair of distinct maximal independent sets needs an edge between the two differences.
V=set(range(4))
pairs=list(combinations(V,2))
for mask in range(1<<len(pairs)):
 E=[set(e) for j,e in enumerate(pairs) if mask>>j&1]
 I=[set(i for i in V if m>>i&1) for m in range(16)]
 I=[S for S in I if not any(e<=S for e in E)]
 M=[S for S in I if not any(S<T for T in I)]
 for S,T in combinations(M,2):
  require(any(e&(S-T) and e&(T-S) for e in E))
print("Verified finite example 009")
