# SPDX-License-Identifier: MIT
"""Exact rational comparisons for Sections 43 and 44."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


def square():
    # Real and imaginary parts separate in the completed square.
    for h, z, b in product(range(-5, 6), repeat=3):
        assert 8*(h-z)*(h+2*z+b) == (3*h+b)**2-(4*z-h+b)**2
    # Compare coefficients on [d, m, r, B, a].
    basis = [[F(i == j) for j in range(5)] for i in range(5)]
    for d, m, r, B, a in basis:
        err = 3*d-m-r
        rhs = (m-F(9,4)*(r+m-B/3)-r-(r+err)/4
               -(3*d+3*B-a)/25-25*err/4)
        assert rhs-d == F(21,4)*m+3*r+3*B/4-(3*B-a)/25-F(1031,50)*d
    linear = (F(21,4)/3+F(3,4)-F(8,75))/F(1031,50)
    quad = F(21,4)*F(2,9)/F(1031,50)
    assert linear == F(359,3093) > F(29,250)
    assert quad > F(1,18)
    print("Deficit coefficients", linear, quad)


def marked():
    alpha = F(279,500)
    assert 2*alpha-1 == F(29,250)
    gamma = F(57,100)-alpha
    assert 0 < gamma < F(1,81) and alpha > F(5,9)
    assert 36*gamma <= 1-alpha and 1156*F(7,4)*gamma < 25
    h = 1/(1-alpha)
    assert h < F(227,100) and 3*h < F(261,100)**2
    for b, target in [(81,F(27,2)), (9,18)]:
        assert F(361,100)**2*b/(b-h) < target
    assert 27*gamma < F(15,40)
    assert F(9,10)*(F(3,2)-F(4,10)) == F(99,100)
    assert F(1,40)*F(100,99) < F(1,39)
    assert (F(200,101)-1)**2 < 1-F(1,39)
    assert 18*F(101,100) < 15*F(38,39)*(F(3,2)-F(4,39))
    print("Direct weight", alpha, "increment", gamma, "total", alpha+gamma)


if __name__ == "__main__":
    square()
    marked()
