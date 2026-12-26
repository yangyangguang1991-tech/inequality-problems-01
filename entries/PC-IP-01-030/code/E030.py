"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

def cross(x, y, k):
    # Real amplitudes suffice for these tests. Ignoring the Pauli phase preserves absolute values.
    d = len(x)
    require(d == len(y) and d & (d - 1) == 0)
    return Q(sum(abs(sum((-1 if (z & i).bit_count() % 2 else 1) * x[i] * y[i ^ a]
                         for i in range(d))) ** (2 * k)
                 for a, z in product(range(d), repeat=2)), d)

def moment(x, k=2):
    return cross(x, x, k)

def cubes(x):
    return sum(x[i] * x[j] * x[l] * x[i ^ j ^ l] *
               x[i ^ a] * x[j ^ a] * x[l ^ a] * x[i ^ j ^ l ^ a]
               for a, i, j, l in product(range(len(x)), repeat=4))

# Test the code leakage bound at orders two through five. The projection removes a full syndrome and the zero-leakage case is included. Enumerate the three-bit syndrome cubes and test the sharp order-two estimate, including equality and the compression margin.
# Enumerate affine cubes on three syndrome bits, grouped by their images.
from collections import Counter
images = Counter()
for z0, a0, b0, c0 in product(range(8), repeat=4):
    span = frozenset(z0 ^ (i * a0) ^ (j * b0) ^ (h * c0)
                     for i, j, h in product(range(2), repeat=3))
    if 0 in span:
        images[span] += 1
require(Counter((len(S), n) for S, n in images.items()) ==
        Counter({(1, 1): 1, (2, 14): 7, (4, 168): 7, (8, 1344): 1}))
# Independent direct Pauli sums on unnormalized integer states.
for sample in ([5, 2, -1, 1, 3, 0, 1, -1], [4, 0, 0, 0, 0, 0, 0, 4],
               [5, 0, 0, -2, 0, 0, 0, 0], [7, 1, 1, 1, 1, 1, 1, 1]):
    central = sample[0]**2
    wts = [a0*a0 for a0 in sample[1:]]
    leak = sum(wts)
    pairs = leak**2 - sum(v0*v0 for v0 in wts)
    require(central >= leak)
    rhs = 14*central**2*leak**2 + leak**4 - Q(14, 3)*central**2*pairs
    loss = moment(sample) - central**4
    require(moment(sample) == cubes(sample))
    require(loss <= rhs)
    if not pairs:
        require(loss == rhs)
# Endpoint for the compression margin.
eps = Q(63, 1000)
require(eps*(14*(1-eps)**2+eps**2) == Q(774618705, 10**9))
require(Q(9, 10)-eps*(14*(1-eps)**2+eps**2) >= Q(1, 8))


for a in range(4):
 x=[1,2,3,-2,a,-a,a,0]
 y=x[:4]+[0]*4
 w=sum(t*t for t in x)
 d=Q(3*a*a,w)
 for k in range(2,6):
  b=sum(comb(2*k,j)*(1-d)**(2*k-j)*d**j for j in range(2,2*k+1))+(4*d)**(k-1)*(2*d-d*d)
  require((moment(x,k)-moment(y,k))/w**(2*k)<=b)

# A separate Walsh evaluator on Gaussian integers. The sum for a Pauli
# is real or purely imaginary before multiplication by its phase.
def abs_sum(v, s):
 d=len(v)
 total=0
 for h,t in product(range(d),repeat=2):
  re=im=0
  for j,(a,b) in enumerate(v):
   c,e=v[j^h]
   sign=(-1)**((j&t).bit_count())
   re+=sign*(a*c+b*e)
   im+=sign*(a*e-b*c)
  require(re*im==0)
  total+=(abs(re)+abs(im))**s
 return Q(total,d)
for q in range(38):
 z=[(7,3),(2,-1)]+[((3*i+q*q+i*q)%5-2,(i*i+q+i*q*q)%5-2) for i in range(2,8)]
 if q==0:z=[(1,0),(0,0),(1,0)]+[(0,0)]*5
 if q==1:z=[(2,0),(0,0),(0,1)]+[(0,0)]*5
 if q==2:z=[(4,0),(0,0),(0,0),(0,0),(0,0),(0,0),(0,0),(0,0)]
 x=z[:2]+[(0,0)]*6
 w=[sum(a*a+b*b for a,b in z[j:j+2]) for j in range(0,8,2)]
 A=w[0]
 B=sum(w[1:])
 N=A+B
 require(A>=B)
 D=B**2-sum(t*t for t in w[1:])
 for s in (4,5,6,7,8,12):
  gap=2*(abs_sum(z,s)-abs_sum(x,s))-N**s-(A-B)**s+2*A**s
  gap+=2*(Q(2,3)-Q(B,N)**2)*D*N**(s-2)
  require(gap<=0 or gap**2 <= (4*A*B)**s)
  if q<3:require(gap>=0 and gap**2==(4*A*B)**s)
print("Verified finite example 030")
