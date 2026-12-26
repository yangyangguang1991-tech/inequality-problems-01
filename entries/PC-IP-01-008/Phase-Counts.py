# SPDX-License-Identifier: MIT
"""Exact finite checks at both sides of every empirical threshold."""
from bisect import insort
from math import isqrt
from functools import total_ordering
if not __debug__:raise RuntimeError("Enable assertions.")
@total_ordering
class Phase:
    # Unique nonnegative root of x^2 + b*x - j.
    def __init__(self,n):
        k=(isqrt(4*n-3)-1)//2
        self.b=2*k+1
        self.j=n-1-k*(k+1)
        assert 0<=self.j<=self.b
    def compare(self,m,q):
        assert q>0
        if m<0:return 1
        t=self.j*q*q-m*m-self.b*m*q
        return (t>0)-(t<0)
    def sign(self,z):
        h=z.b-self.b
        a=z.j-self.j
        if h==0:return (a<0)-(a>0)
        return self.compare(a,h) if h>0 else -self.compare(-a,-h)
    def __eq__(self,z):return self.sign(z)==0
    def __lt__(self,z):return self.sign(z)<0

order=[]
tests=0
for N in range(1,2049):
    insort(order,Phase(N))
    B=(isqrt(4*N-3)+1)//2
    assert order[B-1].j==0
    if B<N:assert order[B].j>0
    for i,z in enumerate(order):
        # The value at a phase counts entries before it. Its right
        # limit also counts the phase. Tied copies give weaker tests.
        assert z.compare(i+B,N)<0
        assert z.compare(i+1-B,N)>=0
        if z.j:assert z.compare(i+1-B,N)>0
        tests+=1
print("Sample sizes",N,"threshold pairs",tests)
print("Both sides verified using integer arithmetic.")
