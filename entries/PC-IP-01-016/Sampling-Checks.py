# SPDX-License-Identifier: MIT
"""Rational checks of the expanded spectral intervals."""
from fractions import Fraction as Q
from math import factorial


def lower_log(x):
    """Lower bound on -log(1-x) for 0<x<1."""
    return sum(x**i/i for i in range(1,21))


def upper_log(x):
    return lower_log(x)+x**21/(21*(1-x))


def exp_lower(x):
    return sum(x**i/factorial(i) for i in range(21))


if not __debug__:
    raise RuntimeError("Run without -O")
q = Q(27,250)
c = Q('1.164')
T = Q('.24')
assert 2*(q/(1-q)-lower_log(q))/q**2 < c
assert all(c*q*n*n < n-1 for n in range(2,7))
assert 2*(1+Q(2,21))/7-c*q*7/6 > Q('.16')
assert upper_log(Q(2,7))-Q(2,7) < Q('.051')
assert c*7/6*(Q('.051')-Q(2,147))/Q('.16') < Q('.32')
assert exp_lower(Q(2)) > 6 and Q(6,7)/2 > Q('.32')
assert upper_log(T)-T < Q('.03444') < Q('.08')-Q('.32')/8
assert Q('.16') > c*q*8/7
assert min(p*(T-c*p) for p in (q,Q('.1'))) > Q('.01234')
assert Q('.03444')/Q('.01234') < Q('2.8')
assert c*q*Q('2.8') < Q('.352')
assert exp_lower(Q('2.9')) > 18 and Q(7,8)/(1+Q('2.9')/2)>Q('.352')
assert Q('.82')*(T-c/10)/(1-T) < Q('.18')
assert min(Q('.72')*x*(1-Q('.504')*x) for x in (Q('.95'),Q(1)))>Q('.356')
print('Padded sampling endpoint 27/250 and both interpolation endpoints OK')
q = Q(3,8)
assert Q(200,199)**2*2*(q/(1-q)-lower_log(q))/q < Q('.701')
assert (Q('.701')*exp_lower(Q('.85')))**2*q > 1
assert Q('.701')*Q('1.425')<1
print('Rank-two endpoint 3/8 for orders at least 200 OK')
