"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Enumerate small rational Bernoulli laws and compare central maximization using the exact ratio with its common exponential removed.
for ps in product((Q(1,5),Q(2,5),Q(4,5),Q(1)),repeat=4):
 v=[1]
 for p in ps:
  v=[a*(1-p)+b*p for a,b in zip(v+[0],[0]+v)]
 m=sum(ps)
 scores=[x*factorial(i)/m**i for i,x in enumerate(v)]
 require(max(scores)==max(scores[int(m)],scores[ceil(m)]))

# The unrestricted identities use both Poisson-free and deterministic cases.
def distribution(ps):
 v=[Q(1)]
 for p in ps:
  v=[a*(1-p)+b*p for a,b in zip(v+[0],[0]+v)]
 return v
def cell(l,j):
 return l[j] if 0<=j<len(l) else Q(0)
for ps in product((Q(1,7),Q(2,5),Q(3,5),Q(1)),repeat=3):
 mass=distribution(ps)
 for j in range(4):
  values=[distribution(ps[:i]+ps[i+1:]) for i in range(3)]
  require(sum(p*cell(b,j-1) for p,b in zip(ps,values))==j*mass[j])
  require(sum((1-p)*cell(b,j) for p,b in zip(ps,values))==(3-j)*mass[j])
  R=distribution(ps[2:])
  d2=cell(R,j-2)-2*cell(R,j-1)+cell(R,j)
  d3=cell(R,j-3)-3*cell(R,j-2)+3*cell(R,j-1)-cell(R,j)
  dx,dy=[cell(b,j-1)-cell(b,j) for b in values[:2]]
  require(dx-dy==(ps[1]-ps[0])*d2)
  require(cell(mass,j-1)-mass[j]==dx+ps[0]*d2+ps[0]*ps[1]*d3)
def budget(s):
 return Q(1,12)+(s+s*s)/(2*(1-s/50))
require(Q(57,28)*Q(11,495)<Q(46,1000))
require(Q(68,72)*Q(976,1980)<Q(467,1000))
require(budget(Q(46,1000))<Q(108,1000))
require(budget(Q(467,50000))<Q(89,1000))
require(Q(494,1000)**2*Q(68,100)**2*Q(82,100)>Q(89,1000))
print("Verified finite example 017")
