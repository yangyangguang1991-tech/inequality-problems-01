# SPDX-License-Identifier: MIT
"""Check the scalar comparisons in Spectral-Proof-016.md using rational bounds."""
from fractions import Fraction as Q
from math import factorial


def lower_log(x):
    """Lower bound on -log(1-x) for 0<x<1."""
    return sum(x**i/i for i in range(1,11))


def upper_log(x):
    return lower_log(x)+x**11/(11*(1-x))


def exp_lower(x):
    return sum(x**i/factorial(i) for i in range(13))


if not __debug__:
    raise RuntimeError("Run without -O")
q = Q(1,10)
L = sum((1-Q(1,i))*q**i for i in range(2,6))+q**6/(1-q)
c = Q('1.151')
assert 2*L/q**2 < c
assert all(c*n*n < 10*(n-1) for n in range(2,8))
assert upper_log(Q(1,4))-Q(1,4) < Q('0.0377')
assert 1/(8*Q('0.625')**2) == Q('0.32') < Q(1,3)
assert Q(1,6) > Q('0.1151')*8/7
assert Q(1,12)-Q('0.32')/8 > Q('0.0377')
assert Q('0.0377')/Q('0.1349') < Q('0.28')
assert c*Q('0.28') < Q('0.323')
assert exp_lower(Q('3.7')) > 38
assert Q(38,39)/(1+Q('3.7')/2) > Q('0.34')
print("Grid interpolation and orders through 39 OK")

y = Q('0.28')
assert Q(1,2)-y/3+y**2/4-y**3/5 > Q('0.421')
assert c*40/39 < Q('1.181')
assert Q('1.181')**2/Q('0.421') < Q('3.32')
assert 10*(upper_log(Q('.18'))-Q('.18')) < Q('.185')
assert 4*Q(39,40)*Q('1.8')*Q('.483') > Q('3.32')
print("Frobenius bound and cut at orders 40 and above OK")

q = Q(7,20)
assert Q(21,20)**2*2*(q/(1-q)-lower_log(q))/q < Q('.68')
assert Q('.68')**2*q > Q('.4')**2
assert exp_lower(Q('.92')) > Q(5,2)
assert Q('.68')*Q('1.46') < 1
print("Rank-two spectral endpoint 7/20 OK")
