"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Enumerate six semicircle centers on an eight-point cyclic grid, allowing repetitions. Constant triple multiplicity on open cells forces antipodal matching.
from itertools import combinations_with_replacement
count=0
for C in combinations_with_replacement(range(8),6):
 if all(sum((j-i)%8<4 for i in C)==3 for j in range(8)):
  require(all(C.count(i)==C.count(i+4) for i in range(4)))
  count+=1
require(count==20)
print("Verified finite example 010")
